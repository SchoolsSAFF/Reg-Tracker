"""Import approved venue locations (Excel from the tournament admin panel) into tools/field_locations.json.

Usage: python3 tools/import_field_locations.py "مواقع_الملاعب_المعتمدة.xlsx"
Matches venues to the schedule by education department + venue name. Rows without coordinates, or flagged
as outside the department («خارج نطاق الإدارة»), are left out and listed.
"""
import json, os, sys
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_from_live import clean  # noqa: E402


def key(dept, name):
    return clean(dept) + '|' + clean(name).strip("'’` ")


def main(src):
    ws = load_workbook(src, data_only=True)['مواقع الملاعب']
    it = ws.iter_rows(values_only=True)
    c = {clean(h): i for i, h in enumerate(next(it))}
    out, skipped = {}, []
    for r in it:
        if not r or r[c['اسم الملعب']] is None:
            continue
        name, dept, note = clean(r[c['اسم الملعب']]), clean(r[c['إدارة التعليم']]), clean(r[c['ملاحظات']])
        lat, lon = r[c['خط العرض']], r[c['خط الطول']]
        if lat in (None, '') or lon in (None, ''):
            skipped.append(f'{dept} — {name}: لا توجد إحداثيات'); continue
        if 'خارج نطاق' in note:
            skipped.append(f'{dept} — {name}: الإحداثيات خارج نطاق الإدارة'); continue
        lat, lon = float(lat), float(lon)
        if not (15 <= lat <= 33 and 34 <= lon <= 56):
            skipped.append(f'{dept} — {name}: إحداثيات خارج المملكة'); continue
        out.setdefault(key(dept, name), [round(lat, 6), round(lon, 6)])
    json.dump(out, open(os.path.join(HERE, 'field_locations.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'{len(out)} موقع ملعب محفوظ · {len(skipped)} مستبعد')
    for s in dict.fromkeys(skipped):
        print(' -', s)


if __name__ == '__main__':
    main(sys.argv[1])
