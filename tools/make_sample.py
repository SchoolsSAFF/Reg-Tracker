"""Generate SAMPLE schedule data for the control panel (clearly flagged sample=true)."""
import json, random, math, datetime as dt, sys
SITE = sys.argv[1]; OUT = sys.argv[2]
random.seed(2026)
s = open(SITE, encoding='utf-8').read()
i = s.find('var DATA = {'); j = s.find('targets:', i)
rows = json.loads(s[s.find('[', i):j].rstrip().rstrip(','))
last = max(r['date'] for r in rows)
snap = [r for r in rows if r['date'] == last]
COORD = {
 'المنطقة الشرقية':(26.42,50.09,'W'),'محافظة الأحساء':(25.38,49.59,None),'محافظة حفر الباطن':(28.43,45.97,None),
 'منطقة الباحة':(20.01,41.47,None),'محافظة المخواة':(19.78,41.43,None),'منطقة الجوف':(29.97,40.20,None),'محافظة القريات':(31.33,37.34,None),
 'منطقة الحدود الشمالية':(30.98,41.04,None),'منطقة الرياض':(24.71,46.68,None),'محافظة الأفلاج':(22.28,46.73,None),'محافظة الخرج':(24.15,47.31,None),
 'محافظة الدوادمي':(24.51,44.39,None),'محافظة الزلفي':(26.30,44.80,None),'محافظة الغاط':(26.03,44.96,None),'محافظة القويعية':(24.07,45.28,None),
 'محافظة المجمعة':(25.90,45.35,None),'محافظة شقراء':(25.25,45.25,None),'محافظة عفيف':(23.91,42.92,None),'محافظة وادي الدواسر':(20.46,44.78,None),
 'محافظتي حوطة بني تميم والحريق':(23.52,46.75,None),'منطقة القصيم':(26.33,43.97,None),'محافظة البكيرية':(26.14,43.66,None),'محافظة الرس':(25.87,43.50,None),
 'محافظة المذنب':(25.86,44.22,None),'محافظة عنيزة':(26.08,43.99,None),'منطقة المدينة المنورة':(24.47,39.61,None),'محافظة العلا':(26.61,37.92,None),
 'محافظة المهد':(23.50,40.86,None),'محافظة ينبع':(24.09,38.06,'E'),'منطقة تبوك':(28.38,36.57,None),'منطقة جازان':(16.89,42.55,'E'),'محافظة صبيا':(17.15,42.63,'E'),
 'منطقة حائل':(27.52,41.69,None),'منطقة عسير':(18.22,42.50,None),'محافظة النماص':(19.12,42.13,None),'محافظة بيشة':(20.00,42.60,None),
 'محافظة رجال ألمع':(18.21,42.26,None),'محافظة سراة عبيدة':(18.09,43.10,None),'محافظة ظهران الجنوب':(17.66,43.51,None),'محافظة محايل عسير':(18.55,42.05,None),
 'منطقة مكة المكرمة':(21.42,39.83,None),'محافظة الطائف':(21.27,40.42,None),'محافظة القنفذة':(19.13,41.08,'E'),'محافظة الليث':(20.15,40.27,'E'),
 'محافظة جدة':(21.54,39.17,'E'),'منطقة نجران':(17.49,44.13,None),'محافظة شرورة':(17.47,47.11,None)}
depts = sorted({(r['region'], r['department']) for r in snap}, key=lambda x: (x[0], x[1]))
assert len(depts) == 47 and all(d in COORD for _, d in depts), [d for _, d in depts if d not in COORD]
AGES = ['U9', 'U12', 'U13', 'U15']; AGEMAP = {'9U': 'U9', '12U': 'U12', '13U': 'U13', '15U': 'U15'}
GRASS = {'U13', 'U15'}
start = dt.date(2026, 12, 6); end = dt.date(2027, 1, 28)
days = [start + dt.timedelta(n) for n in range((end - start).days + 1)]
days = [d for d in days if d.weekday() in (6, 0, 1, 2, 3)]  # Sun..Thu
TIMES = ['08:30', '09:30', '10:30', '11:30', '12:30']
TODAY = dt.date(2026, 12, 16)
dept_out, stad_out, matches = [], [], []
for di, (region, dept) in enumerate(depts):
    lat, lon, coast = COORD[dept]
    dept_out.append({'name': dept, 'region': region, 'lat': lat, 'lon': lon})
    groups = []
    for r in snap:
        if r['department'] != dept: continue
        n = int(r['teams']); age = AGEMAP[r['age_group']]
        if n >= 2: groups.append((r['gender'], age, n))
    need = {True: 0, False: 0}
    for g, a, n in groups: need[a in GRASS] += round(n * 0.2)
    sids = {True: [], False: []}
    for grass in (True, False):
        k = max(1, min(6, math.ceil(need[grass] / 30))) if need[grass] else 0
        for x in range(k):
            dlat = random.uniform(-0.045, 0.045); dlon = random.uniform(-0.045, 0.045)
            if coast == 'E': dlon = abs(dlon) + 0.02
            if coast == 'W': dlon = -abs(dlon) - 0.02
            sids[grass].append(len(stad_out))
            stad_out.append({'name': f"{'ملعب' if grass else 'صالة'} تجريبي {x + 1}", 'dept': di,
                             'type': 'ملعب عشبي' if grass else 'صالة', 'lat': round(lat + dlat, 5), 'lon': round(lon + dlon, 5)})
    # weight days so counts vary (more mid-week, ramp-up in first week)
    wts = [(0.55 if d < start + dt.timedelta(5) else 1.0) * (1.25 if d.weekday() in (0, 1, 2) else 0.85) * random.uniform(0.7, 1.3) for d in days]
    for g, a, n in groups:
        m = round(n * 0.2)
        pairs = []
        teams = list(range(1, n + 1)); random.shuffle(teams)
        while len(pairs) < m:
            random.shuffle(teams)
            for x in range(0, len(teams) - 1, 2):
                pairs.append((teams[x], teams[x + 1]))
                if len(pairs) >= m: break
        for h, v in pairs:
            d = random.choices(days, wts)[0]
            st = 0 if d >= TODAY else (2 if random.random() < 0.04 else 1)
            matches.append([d.isoformat(), random.choice(TIMES), di, random.choice(sids[a in GRASS]),
                            0 if g == 'بنين' else 1, AGES.index(a), f'المدرسة {h}', f'المدرسة {v}', st])
matches.sort(key=lambda r: (r[0], r[1], r[2]))
data = {'sample': True, 'updated': TODAY.isoformat(), 'season_start': start.isoformat(), 'season_end': end.isoformat(),
        'genders': ['بنين', 'بنات'], 'ages': AGES, 'statuses': ['مجدولة', 'أقيمت', 'مؤجلة', 'ملغاة'],
        'departments': dept_out, 'stadiums': stad_out,
        'match_fields': ['date', 'time', 'dept', 'stadium', 'gender', 'age', 'home', 'away', 'status'], 'matches': matches}
js = '/* بيانات جدول المباريات — يُولَّد هذا الملف تلقائياً. sample=true يعني بيانات تجريبية للعرض فقط. */\nwindow.CP_DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
open(OUT, 'w', encoding='utf-8').write(js)
print(len(dept_out), 'depts', len(stad_out), 'stadiums', len(matches), 'matches', len(js.encode()) // 1024, 'KB', len(days), 'days')
