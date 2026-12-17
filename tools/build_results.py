"""Build the «نتائج المباريات» page data from the LIVE schedule export and the daily results sheet.

Usage:
  python3 tools/build_results.py LIVE_EXPORT.xlsx RESULTS.xlsx [RESULTS2.xlsx ...]
  python3 tools/build_results.py LIVE_EXPORT.xlsx --sample      # sample results for the preview only

Results sheet: one row per match, keyed by «رقم المباراة (Match ID)», with goals for each team and
«حالة المباراة» = لُعبت / انسحاب الفريق الأول / انسحاب الفريق الثاني / انسحاب الفريقين / مؤجلة / ملغاة.
Later sheets override earlier ones for the same Match ID.

Withdrawal (اللائحة الفنية 26-27، المادة 4 والمادة 11):
  - one team: the other wins 5–0 (futsal: U9, U12, U13, U15 girls) or 3–0 (grass: U15 boys),
    unless the score entered is a bigger win for the other team (withdrawal during the match).
  - both teams: loss for both, no points and no goals.
Writes results/data.js and results/data/dNN.json.
"""
import collections, datetime as dt, json, os, random, re, sys
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_from_live import DEPTS, DIDX, AGES, GENDER, clean, team, round_label  # noqa: E402
from en_translate import team_en  # noqa: E402

ROOT = os.path.join(HERE, '..', 'results')
OUT_PLAYED, OUT_WD1, OUT_WD2, OUT_NONE, OUT_POSTPONED, OUT_CANCELLED = 0, 1, 2, 3, 4, 5
STATUS_AR = {'لعبت': OUT_PLAYED, 'لُعبت': OUT_PLAYED, 'انتهت': OUT_PLAYED, 'انسحاب الفريق الاول': 'H', 'انسحاب الفريق الأول': 'H',
             'انسحاب الفريق الثاني': 'A', 'انسحاب الفريقين': OUT_WD2, 'مؤجلة': OUT_POSTPONED, 'ملغاة': OUT_CANCELLED}


def forfeit_goals(gender, age):
    return 3 if (gender == 0 and age == 'U15') else 5  # grass only for U15 boys


def load_results(paths):
    res, issues = {}, []
    for path in paths:
        ws = load_workbook(path, data_only=True).worksheets[0]
        hdr = [clean(h) for h in next(ws.iter_rows(max_row=1, values_only=True))]
        c = {h: i for i, h in enumerate(hdr)}
        need = ['رقم المباراة (Match ID)', 'أهداف الفريق الأول', 'أهداف الفريق الثاني', 'حالة المباراة']
        miss = [h for h in need if h not in c]
        if miss:
            sys.exit(f'{os.path.basename(path)}: أعمدة ناقصة: {miss}')
        for n, r in enumerate(ws.iter_rows(min_row=2, values_only=True), 2):
            mid = clean(r[c[need[0]]])
            st = clean(r[c['حالة المباراة']])
            if not mid or not st:
                continue
            code = STATUS_AR.get(st.replace('إ', 'ا').replace('أ', 'ا') if st not in STATUS_AR else st)
            if code is None:
                issues.append(f'صف {n}: حالة غير معروفة «{st}»'); continue
            def num(v):
                if v is None or str(v).strip() == '':
                    return None
                return int(float(str(v).strip()))
            try:
                sh, sa = num(r[c[need[1]]]), num(r[c[need[2]]])
            except ValueError:
                issues.append(f'صف {n}: أهداف غير رقمية'); continue
            if code == OUT_PLAYED and (sh is None or sa is None):
                issues.append(f'صف {n}: مباراة ملعوبة بلا نتيجة'); continue
            res[mid] = (code, sh, sa)
    return res, issues


def main(args):
    src = args[0]
    sample = '--sample' in args
    store_path = os.path.join(HERE, 'results_store.json')
    if sample:
        res, issues = {}, []
    else:
        res = {k: tuple(v) for k, v in json.load(open(store_path, encoding='utf-8')).items()} if os.path.exists(store_path) else {}
        new, issues = load_results([a for a in args[1:] if not a.startswith('--')])
        res.update(new)  # later files override earlier results for the same Match ID
        json.dump(res, open(store_path, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    rnd = random.Random(2026)
    wb = load_workbook(src, read_only=True, data_only=True)
    m = re.search(r'(\d{4}-\d{2}-\d{2})', os.path.basename(src))
    updated = m[1] if m else dt.date.today().isoformat()
    rows, seen = [], set()
    for ws in wb.worksheets:
        if ws.title == 'Summary':
            continue
        it = ws.iter_rows(values_only=True)
        c = {clean(h): i for i, h in enumerate(next(it))}
        for r in it:
            if r[0] is None:
                continue
            dept = clean(r[c['Sub Education Admin']])
            if dept not in DIDX:
                continue
            g = GENDER[clean(r[c['Gender']])]
            age = clean(r[c['Age Group']]).upper()
            stage = clean(r[c['Stage']])
            mid = clean(r[c['Match ID']])
            live_status = clean(r[c['Status']])
            out, sh, sa, wd = OUT_NONE, None, None, 0
            if sample and stage == 'Grouping' and live_status == 'Completed':
                x = rnd.random()
                if x < 0.035: res_ = ('H' if rnd.random() < .5 else 'A', None, None)
                elif x < 0.042: res_ = (OUT_WD2, None, None)
                else: res_ = (OUT_PLAYED, min(rnd.choice([0, 0, 1, 1, 1, 2, 2, 3, 4, 5, 6]), 9), min(rnd.choice([0, 0, 1, 1, 2, 2, 3, 4]), 9))
            else:
                res_ = res.get(mid) if mid else None
            if mid:
                seen.add(mid)
            if res_:
                code, sh, sa = res_
                fg = forfeit_goals(g, age)
                if code == 'H':  # home team withdrew → away wins
                    out, wd = OUT_WD1, 1
                    sh, sa = (sh, sa) if (sh is not None and sa is not None and sa - sh > fg) else (0, fg)
                elif code == 'A':
                    out, wd = OUT_WD1, 2
                    sh, sa = (sh, sa) if (sh is not None and sa is not None and sh - sa > fg) else (fg, 0)
                elif code == OUT_WD2:
                    out, wd, sh, sa = OUT_WD2, 3, 0, 0
                else:
                    out = code
                    if code != OUT_PLAYED:
                        sh = sa = None
            rows.append({'date': str(r[c['Game Date']])[:10], 'time': clean(r[c['Game Time (KSA)']])[:5], 'dept': DIDX[dept], 'g': g,
                         'a': AGES.index(age), 'stage': stage, 'group': clean(r[c['Group']]), 'round': round_label(stage, clean(r[c['Group']]), r[c['Round']]),
                         'home': team(r[c['Team A']]), 'away': team(r[c['Team B']]), 'out': out, 'wd': wd, 'sh': sh, 'sa': sa, 'mid': mid})
    unknown = [k for k in res if k not in seen]
    if unknown:
        issues.append(f'{len(unknown)} رقم مباراة في ملف النتائج غير موجود في جدول LIVE (أول 5: {unknown[:5]})')
    dates = sorted({x['date'] for x in rows})
    dix = {d: i for i, d in enumerate(dates)}
    cube = collections.Counter((dix[x['date']], x['dept'], x['g'], x['a'], x['out']) for x in rows)
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    for fn in os.listdir(os.path.join(ROOT, 'data')):
        if re.fullmatch(r'd\d+\.json', fn):
            os.remove(os.path.join(ROOT, 'data', fn))
    by = collections.defaultdict(list)
    for x in rows:
        by[x['dept']].append(x)
    for di, lst in by.items():
        lst.sort(key=lambda x: (x['date'], x['time'], x['group']))
        teams, tk, rounds, rk = [], {}, [], {}
        def tid(s):
            if s not in tk: tk[s] = len(teams); teams.append(s)
            return tk[s]
        def rid(rl):
            if rl not in rk: rk[rl] = len(rounds); rounds.append(list(rl))
            return rk[rl]
        matches = [[dix[x['date']], x['time'], x['g'], x['a'], x['group'] if x['stage'] == 'Grouping' else '', rid(x['round']), tid(x['home']), tid(x['away']),
                    x['out'], x['wd'], x['sh'], x['sa']] for x in lst]
        detail = {'dept': di, 'teams': teams, 'teams_en': [team_en(t) for t in teams], 'rounds': rounds,
                  'match_fields': ['date', 'time', 'gender', 'age', 'group', 'round', 'home', 'away', 'outcome', 'withdrew', 'goals_home', 'goals_away'],
                  'matches': matches}
        json.dump(detail, open(os.path.join(ROOT, 'data', f'd{di}.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    summary = {'sample': sample, 'updated': updated, 'results_updated': dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date().isoformat(),
               'ages': AGES, 'departments': DEPTS, 'dates': dates,
               'cube_fields': ['date', 'dept', 'gender', 'age', 'outcome', 'count'],
               'outcomes': ['لُعبت', 'انسحاب فريق', 'انسحاب الفريقين', 'بلا نتيجة', 'مؤجلة', 'ملغاة'],
               'cube': [list(k) + [v] for k, v in sorted(cube.items())]}
    open(os.path.join(ROOT, 'data.js'), 'w', encoding='utf-8').write(
        '/* ملخص نتائج المباريات — يُولَّد تلقائياً بواسطة tools/build_results.py */\nwindow.RS_DATA = ' + json.dumps(summary, ensure_ascii=False, separators=(',', ':')) + ';\n')
    cnt = collections.Counter(x['out'] for x in rows)
    print(f"{len(rows):,} مباراة · لُعبت {cnt[0]:,} · انسحاب فريق {cnt[1]:,} · انسحاب الفريقين {cnt[2]:,} · بلا نتيجة {cnt[3]:,} · مؤجلة {cnt[4]:,} · ملغاة {cnt[5]:,}" + (' (تجريبية)' if sample else ''))
    for i in issues[:50]:
        print(' -', i)


if __name__ == '__main__':
    main(sys.argv[1:])
