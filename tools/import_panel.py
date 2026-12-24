"""Import match data pulled from the tournament admin panel (admin-al.dawri-madaris.gg).

Usage:
  python3 tools/import_panel.py PANEL.json LIVE_EXPORT.xlsx OUT_LIVE.xlsx OUT_RESULTS.xlsx

PANEL.json is the export written from the panel in the browser:
  {"exported": "...", "matches": {matchId: [startMs, status, goalsA, goalsB, resultStatus, zeroCase,
                                             leadTeamId, teamA, teamB, fieldId, fieldName, lat, lon,
                                             rescheduled, isResultAdded, leagueId, groupId]},
   "dates": {groupId: [["YYYY-MM-DD", count], ...]}}

Writes
  OUT_LIVE.xlsx    – the LIVE export with date / time / venue / status updated from the panel
  OUT_RESULTS.xlsx – a results sheet (same columns as the daily sheet) holding only results the
                     panel marks «Approved»; feed it to build_results.py.
Pending results are left out, so whatever the site already shows for them stays as it is.
Also adds venue coordinates the panel knows to tools/field_locations.json when a venue has none.
"""
import collections, datetime as dt, json, os, sys
from openpyxl import Workbook, load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_from_live import clean  # noqa: E402

KSA = dt.timezone(dt.timedelta(hours=3))
DAYS = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
LOCS_JSON = os.path.join(HERE, 'field_locations.json')


def code_of(m):
    """Panel match → (status text for the results sheet, goals A, goals B) or None."""
    start, status, ga, gb, rs, zc, lead, ta, tb = m[:9]
    if status != 'Completed' or rs != 'Approved':
        return None
    if zc == 'WithdrawBoth':
        return ('انسحاب الفريقين', None, None)
    if zc == 'Withdraw':
        if lead == ta:
            return ('انسحاب الفريق الثاني', ga, gb)
        if lead == tb:
            return ('انسحاب الفريق الأول', ga, gb)
        return None
    return ('لُعبت', ga, gb)


def main(panel_path, live_path, out_live, out_res):
    P = json.load(open(panel_path, encoding='utf-8'))
    M = P['matches']
    wb = load_workbook(live_path)
    seen, changed = set(), collections.Counter()
    live_info = {}
    for ws in wb.worksheets:
        if ws.title == 'Summary':
            continue
        hdr = [clean(c.value) for c in ws[1]]
        c = {h: i for i, h in enumerate(hdr)}
        for row in ws.iter_rows(min_row=2):
            mid = clean(row[c['Match ID']].value)
            if not mid:
                continue
            dept = clean(row[c['Sub Education Admin']].value)
            live_info[mid] = (dept, clean(row[c['Game Date']].value)[:10], row)
            m = M.get(mid)
            if not m:
                continue
            seen.add(mid)
            t = dt.datetime.fromtimestamp(m[0] / 1000, KSA)
            date, time = t.strftime('%Y-%m-%d'), t.strftime('%H:%M')
            if str(row[c['Game Date']].value)[:10] != date:
                changed['date'] += 1
                row[c['Game Date']].value = date
                row[c['Day']].value = DAYS[t.weekday()]
            if clean(row[c['Game Time (KSA)']].value)[:5] != time:
                changed['time'] += 1
                row[c['Game Time (KSA)']].value = time
            if m[9] and clean(row[c['Field ID']].value) != m[9]:
                changed['venue'] += 1
                row[c['Field ID']].value = m[9]
                row[c['Field Name']].value = m[10]
            if m[1] and clean(row[c['Status']].value) != m[1]:
                changed['status'] += 1
                row[c['Status']].value = m[1]
    wb.save(out_live)

    # results sheet
    rb = Workbook()
    ws = rb.active
    ws.append(['رقم المباراة (Match ID)', 'أهداف الفريق الأول', 'أهداف الفريق الثاني', 'حالة المباراة'])
    kinds = collections.Counter()
    for mid in sorted(seen):
        r = code_of(M[mid])
        if r:
            ws.append([mid, r[1], r[2], r[0]])
            kinds[r[0]] += 1
        elif M[mid][1] == 'Completed':
            kinds['بانتظار الاعتماد'] += 1
    rb.save(out_res)

    # venue coordinates the panel knows
    locs = json.load(open(LOCS_JSON, encoding='utf-8')) if os.path.exists(LOCS_JSON) else {}
    added = 0
    for mid in seen:
        m = M[mid]
        try:
            lat, lon = float(m[11]), float(m[12])
        except (TypeError, ValueError):
            continue
        if not (16 <= lat <= 33 and 34 <= lon <= 56):
            continue
        key = live_info[mid][0] + '|' + clean(m[10]).strip("'’` ")
        if key not in locs:
            locs[key] = [round(lat, 6), round(lon, 6)]
            added += 1
    json.dump(locs, open(LOCS_JSON, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # past matches in LIVE that the panel no longer has on their date
    today = P.get('today') or dt.date.today().isoformat()
    missing = [mid for mid, (d, day, _) in live_info.items() if day <= today and mid not in seen]
    print(f'panel matches: {len(M):,} · matched to LIVE: {len(seen):,} · not in LIVE: {len(set(M) - set(live_info)):,}')
    print('schedule changes:', dict(changed))
    print('results:', dict(kinds))
    print(f'venue coordinates added: {added}')
    print(f'LIVE matches dated ≤ {today} not returned by the panel: {len(missing):,}')
    json.dump(missing, open(os.path.join(os.path.dirname(out_res), 'panel_missing.json'), 'w'))


if __name__ == '__main__':
    main(*sys.argv[1:5])
