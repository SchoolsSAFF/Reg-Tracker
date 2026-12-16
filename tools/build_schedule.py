"""Build control/data.js (the control panel's data) from the filled match-schedule Excel template.

Usage: python3 tools/build_schedule.py SCHEDULE.xlsx [control/data.js]
Prints a report of rows that were skipped or need fixing.
"""
import datetime as dt, json, os, re, sys
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
DEPTS = json.load(open(os.path.join(HERE, 'departments.json'), encoding='utf-8'))
DIDX = {d['name']: i for i, d in enumerate(DEPTS)}
GENDERS, AGES = ['بنين', 'بنات'], ['U9', 'U12', 'U13', 'U15']
STATUSES = ['مجدولة', 'أقيمت', 'مؤجلة', 'ملغاة']
AR_DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')


def clean(v):
    return re.sub(r'\s+', ' ', str(v)).strip() if v is not None else ''


def is_example(row, notes_col):
    return clean(row[notes_col] if notes_col < len(row) else '').startswith('مثال')


def to_date(v):
    if isinstance(v, dt.datetime): return v.date()
    if isinstance(v, dt.date): return v
    if isinstance(v, (int, float)): return (dt.datetime(1899, 12, 30) + dt.timedelta(days=float(v))).date()
    s = clean(v).translate(AR_DIGITS)
    m = re.match(r'^(\d{4})[/-](\d{1,2})[/-](\d{1,2})$', s)
    if m: return dt.date(int(m[1]), int(m[2]), int(m[3]))
    m = re.match(r'^(\d{1,2})[/-](\d{1,2})[/-](\d{4})$', s)
    if m: return dt.date(int(m[3]), int(m[2]), int(m[1]))
    raise ValueError(s)


def to_time(v):
    if v is None or clean(v) == '': return ''
    if isinstance(v, dt.datetime): v = v.time()
    if isinstance(v, dt.time): return f'{v.hour:02d}:{v.minute:02d}'
    if isinstance(v, (int, float)):
        mins = round(float(v) % 1 * 1440); return f'{mins // 60:02d}:{mins % 60:02d}'
    s = clean(v).translate(AR_DIGITS).replace('م', 'PM').replace('ص', 'AM')
    m = re.match(r'^(\d{1,2})[:.](\d{2})\s*(AM|PM)?', s, re.I)
    if not m: raise ValueError(s)
    h = int(m[1]) % 12 + (12 if (m[3] or '').upper() == 'PM' else 0) if m[3] else int(m[1])
    return f'{h:02d}:{int(m[2]):02d}'


def coords_from_link(s):
    s = clean(s)
    for pat in (r'@(-?\d+\.\d+),(-?\d+\.\d+)', r'!3d(-?\d+\.\d+)!4d(-?\d+\.\d+)', r'[?&](?:q|query|ll|destination)=(-?\d+\.\d+),\s*(-?\d+\.\d+)', r'^(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)$'):
        m = re.search(pat, s)
        if m: return float(m[1]), float(m[2])
    return None


def rows(ws):
    for r in ws.iter_rows(min_row=2, values_only=True):
        if any(clean(c) for c in r): yield r


def main(src, out):
    wb = load_workbook(src, data_only=True)
    issues = []
    st_ws, ma_ws = wb['الملاعب'], wb['المباريات']
    stads, skey = [], {}
    for n, r in enumerate(rows(st_ws), 2):
        if is_example(r, 6): continue
        name, dept = clean(r[0]), clean(r[1])
        if not name or dept not in DIDX:
            issues.append(f'الملاعب صف {n}: ' + ('اسم الملعب فارغ' if not name else f'إدارة غير معروفة «{dept}»')); continue
        lat, lon = r[3], r[4]
        try:
            lat, lon = (float(lat), float(lon)) if clean(lat) and clean(lon) else (coords_from_link(r[5]) or (None, None))
        except ValueError:
            lat, lon = coords_from_link(r[5]) or (None, None)
        if lat is None: issues.append(f'الملاعب صف {n}: لا توجد إحداثيات لـ«{name}» — لن يظهر على الخريطة')
        elif not (15 <= lat <= 33 and 34 <= lon <= 56): issues.append(f'الملاعب صف {n}: إحداثيات «{name}» خارج المملكة ({lat}, {lon})')
        k = (DIDX[dept], name)
        if k in skey: issues.append(f'الملاعب صف {n}: الملعب «{name}» مكرر في {dept}'); continue
        skey[k] = len(stads)
        stads.append({'name': name, 'dept': DIDX[dept], 'type': clean(r[2]), 'lat': lat, 'lon': lon})
    matches = []
    for n, r in enumerate(rows(ma_ws), 2):
        if is_example(r, 9): continue
        try:
            d = to_date(r[0]); t = to_time(r[1])
        except Exception:
            issues.append(f'المباريات صف {n}: تاريخ أو وقت غير صحيح'); continue
        dept, g, a, h, v, sn, st = (clean(x) for x in r[2:9])
        if dept not in DIDX: issues.append(f'المباريات صف {n}: إدارة غير معروفة «{dept}»'); continue
        if g not in GENDERS or a.upper() not in AGES: issues.append(f'المباريات صف {n}: الجنس أو الفئة العمرية غير صحيح'); continue
        if not h or not v: issues.append(f'المباريات صف {n}: اسم أحد الفريقين فارغ'); continue
        k = (DIDX[dept], sn)
        if k not in skey:
            issues.append(f'المباريات صف {n}: الملعب «{sn}» غير مسجل في ورقة الملاعب لـ{dept} — أُضيف دون موقع')
            skey[k] = len(stads); stads.append({'name': sn or '—', 'dept': DIDX[dept], 'type': '', 'lat': None, 'lon': None})
        matches.append([d.isoformat(), t, DIDX[dept], skey[k], GENDERS.index(g), AGES.index(a.upper()), h, v, STATUSES.index(st) if st in STATUSES else 0])
    matches.sort(key=lambda m: (m[0], m[1], m[2]))
    today = dt.datetime.now(dt.timezone(dt.timedelta(hours=3))).date().isoformat()
    dates = [m[0] for m in matches]
    data = {'sample': False, 'updated': today, 'season_start': min(dates) if dates else today, 'season_end': max(dates) if dates else today,
            'genders': GENDERS, 'ages': AGES, 'statuses': STATUSES, 'departments': DEPTS, 'stadiums': stads,
            'match_fields': ['date', 'time', 'dept', 'stadium', 'gender', 'age', 'home', 'away', 'status'], 'matches': matches}
    js = '/* بيانات جدول المباريات — يُولَّد هذا الملف تلقائياً من قالب Excel بواسطة tools/build_schedule.py */\nwindow.CP_DATA = ' + json.dumps(data, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(out, 'w', encoding='utf-8').write(js)
    print(f'{len(matches)} مباراة، {len(stads)} ملعب، {len({m[2] for m in matches})} إدارة → {out}')
    print(f'{len(issues)} ملاحظة' + (':' if issues else ''))
    for i in issues[:300]: print(' -', i)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, '..', 'control', 'data.js'))
