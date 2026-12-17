"""Build the control panel's data from the LIVE export (Football_All_Games_Details_LIVE_YYYY-MM-DD.xlsx).

Usage:
  python3 tools/build_from_live.py LIVE_EXPORT.xlsx [FIELD_LOCATIONS.xlsx]

Writes:
  control/data.js        summary loaded by the page (counts per day/department/gender/age/status, venues)
  control/data/dNN.json  one file per education department, loaded when it is opened (its full schedule)
Coach names are not copied: the site is public.
"""
import collections, datetime as dt, json, os, re, sys
from openpyxl import load_workbook

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from en_translate import team_en, field_en, STATS  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', 'control')
DEPTS = json.load(open(os.path.join(HERE, 'departments.json'), encoding='utf-8'))
DIDX = {d['name']: i for i, d in enumerate(DEPTS)}
AGES = ['U9', 'U12', 'U13', 'U15']
GENDER = {'Male': 0, 'Female': 1}
# Match status on the site comes from the approved results (tools/results_store.json), not from LIVE:
# 0 no result yet (the page shows «لم تُرصد» once the date has passed), 1 played, 3 knockout not created yet,
# 4 withdrawal (one or both teams), 5 postponed, 6 cancelled.
STORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results_store.json')
LOCS_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'field_locations.json')


def status_from_result(code):
    return {0: 1, 'H': 4, 'A': 4, 2: 4, 4: 5, 5: 6}.get(code, 0)
BIDI = re.compile('[‎‏‪-‮⁦-⁩]')


def clean(v):
    return re.sub(r'\s+', ' ', BIDI.sub('', str(v or ''))).strip()


def team(v):
    s = clean(v)
    if s.startswith('TBD'):
        return ''
    p = [x.strip() for x in s.split('_')]
    while len(p) > 1 and (re.fullmatch(r'U\d+', p[-1]) or re.fullmatch(r'\d+', p[-1])):
        p.pop()
    school, rest = p[0], ' '.join(x for x in p[1:] if x)
    return f'{school} ({rest})' if rest and rest != school else school


KO = [(r'^Round of (\d+)\s*(\d*)$', 'دور الـ{0}', 'Round of {0}'), (r'^Quarter-final\s*(\d*)$', 'ربع النهائي', 'Quarter-final'),
      (r'^Semi-final\s*(\d*)$', 'نصف النهائي', 'Semi-final'), (r'^Final$', 'النهائي', 'Final')]


def round_label(stage, group, rnd):
    rnd = clean(rnd)
    if stage == 'Grouping':
        m = re.match(r'Leg (\d+) · Round (\d+)', rnd)
        leg, r = (m[1], m[2]) if m else ('1', '?')
        return (f"مجموعة {group} · الجولة {r} ({'ذهاب' if leg == '1' else 'إياب'})",
                f"Group {group} · Round {r} ({'1st' if leg == '1' else '2nd'} leg)")
    for pat, ar, en in KO:
        m = re.match(pat, rnd)
        if m:
            g = m.groups()
            num = g[-1] if g and g[-1] and not (pat.startswith('^Round of') and len(g) == 1) else ''
            a, e = ar.format(*g), en.format(*g)
            return (a + (f' · م{num}' if num else ''), e + (f' · #{num}' if num else ''))
    return (rnd, rnd)


def coords_from_link(s):
    s = clean(s)
    for pat in (r'@(-?\d+\.\d+),(-?\d+\.\d+)', r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)', r'[?&](?:q|query|ll|destination)=(-?\d+\.\d+),\s*(-?\d+\.\d+)', r'^(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)$'):
        m = re.search(pat, s)
        if m:
            return float(m[1]), float(m[2])
    return None


def load_locations(path):
    out, issues = {}, []
    if not path or not os.path.exists(path):
        return out, issues
    ws = load_workbook(path, data_only=True).worksheets[0]
    hdr = [clean(c) for c in next(ws.iter_rows(max_row=1, values_only=True))]
    col = {h: i for i, h in enumerate(hdr)}
    for n, r in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
        fid = clean(r[col['رقم الملعب (Field ID)']])
        if not fid:
            continue
        lat, lon = r[col['خط العرض']], r[col['خط الطول']]
        try:
            ll = (float(lat), float(lon)) if clean(lat) and clean(lon) else coords_from_link(r[col['رابط الموقع (خرائط Google)']])
        except ValueError:
            ll = coords_from_link(r[col['رابط الموقع (خرائط Google)']])
        if not ll:
            continue
        if not (15 <= ll[0] <= 33 and 34 <= ll[1] <= 56):
            issues.append(f'مواقع الملاعب صف {n}: إحداثيات خارج المملكة {ll}')
            continue
        out[fid] = [round(ll[0], 6), round(ll[1], 6)]
    return out, issues


def main(src, locs_path=None):
    wb = load_workbook(src, read_only=True, data_only=True)
    m = re.search(r'(\d{4}-\d{2}-\d{2})', os.path.basename(src))
    updated = m[1] if m else dt.date.today().isoformat()
    locs, issues = load_locations(locs_path)
    locs_by_name = json.load(open(LOCS_JSON, encoding='utf-8')) if os.path.exists(LOCS_JSON) else {}
    store = json.load(open(STORE, encoding='utf-8')) if os.path.exists(STORE) else {}
    fields, fkey = [], {}
    rows = []
    unknown = collections.Counter()
    for ws in wb.worksheets:
        if ws.title == 'Summary':
            continue
        it = ws.iter_rows(values_only=True)
        hdr = [clean(h) for h in next(it)]
        c = {h: i for i, h in enumerate(hdr)}
        for r in it:
            if r[0] is None:
                continue
            dept = clean(r[c['Sub Education Admin']])
            if dept not in DIDX:
                unknown[dept] += 1
                continue
            di = DIDX[dept]
            fid = clean(r[c['Field ID']]) or ('name:' + clean(r[c['Field Name']]))
            if fid not in fkey:
                fkey[fid] = len(fields)
                fields.append({'id': fid, 'name': clean(r[c['Field Name']]) or '—', 'dept': di, 'mask': 0, 'n': 0,
                               'll': locs.get(fid) or locs_by_name.get(dept + '|' + clean(r[c['Field Name']]).strip("'’` "))})
            f = fields[fkey[fid]]
            g = GENDER[clean(r[c['Gender']])]
            a = AGES.index(clean(r[c['Age Group']]).upper())
            f['mask'] |= 1 << (g * 4 + a)
            f['n'] += 1
            mid = clean(r[c['Match ID']])
            if clean(r[c['Stage']]) != 'Grouping' and not mid:
                st = 3
            else:
                st = status_from_result(store[mid][0]) if mid in store else 0
            rows.append((str(r[c['Game Date']])[:10], clean(r[c['Game Time (KSA)']])[:5], di, fkey[fid], g, a,
                         team(r[c['Team A']]), team(r[c['Team B']]), st,
                         round_label(clean(r[c['Stage']]), clean(r[c['Group']]), r[c['Round']])))
    dates = sorted({x[0] for x in rows})
    dix = {d: i for i, d in enumerate(dates)}
    cube = collections.Counter((dix[x[0]], x[2], x[4], x[5], x[8]) for x in rows)
    summary = {
        'sample': False, 'updated': updated, 'source': os.path.basename(src),
        'ages': AGES, 'statuses': ['مجدولة', 'أقيمت', 'جارية', 'مخطط لها'],
        'departments': DEPTS, 'dates': dates,
        'fields': [[f['name'], f['dept'], f['mask'], f['n']] + (f['ll'] or []) for f in fields],
        'fields_en': [field_en(f['name']) for f in fields],
        'cube_fields': ['date', 'dept', 'gender', 'age', 'status', 'count'],
        'cube': [list(k) + [v] for k, v in sorted(cube.items())],
    }
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    for fn in os.listdir(os.path.join(ROOT, 'data')):
        if re.fullmatch(r'd\d+\.json', fn):
            os.remove(os.path.join(ROOT, 'data', fn))
    by = collections.defaultdict(list)
    for x in rows:
        by[x[2]].append(x)
    for di, lst in by.items():
        lst.sort(key=lambda x: (x[0], x[1], x[3]))
        teams, tk, rounds, rk = [], {}, [], {}

        def tid(s):
            if s not in tk:
                tk[s] = len(teams); teams.append(s)
            return tk[s]

        def rid(rl):
            if rl not in rk:
                rk[rl] = len(rounds); rounds.append(list(rl))
            return rk[rl]
        detail = {'dept': di, 'teams': teams, 'rounds': rounds,
                  'match_fields': ['date', 'time', 'field', 'gender', 'age', 'home', 'away', 'status', 'round'],
                  'matches': [[dix[x[0]], x[1], x[3], x[4], x[5], tid(x[6]), tid(x[7]), x[8], rid(x[9])] for x in lst]}
        detail['teams_en'] = [team_en(t) for t in teams]  # after the matches have filled `teams`
        json.dump(detail, open(os.path.join(ROOT, 'data', f'd{di}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    js = ('/* ملخص جدول المباريات — يُولَّد تلقائياً بواسطة tools/build_from_live.py من تصدير LIVE. */\n'
          'window.CP_DATA = ' + json.dumps(summary, ensure_ascii=False, separators=(',', ':')) + ';\n')
    open(os.path.join(ROOT, 'data.js'), 'w', encoding='utf-8').write(js)
    with_ll = sum(1 for f in fields if f['ll'])
    print(f'{len(rows):,} مباراة · {len(dates)} يوم ({dates[0]} → {dates[-1]}) · {len(by)} إدارة · {len(fields)} ملعب ({with_ll} بموقع)')
    missing = [d['name'] for i, d in enumerate(DEPTS) if i not in by]
    if missing:
        print('إدارات بلا مباريات في الملف:', '، '.join(missing))
    for k, v in unknown.items():
        print(f'إدارة غير معروفة «{k}»: {v} مباراة لم تُضمَّن')
    for i in issues:
        print(' -', i)
    print(f"الأسماء الإنجليزية: {STATS['dict']:,} كلمة من القاموس، {STATS['translit']:,} بالنقل الصوتي")
    print('data.js', os.path.getsize(os.path.join(ROOT, 'data.js')) // 1024, 'KB')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'field_locations.xlsx'))
