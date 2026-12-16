"""List every venue in the LIVE export as an Excel sheet for adding locations.

Usage: python3 tools/make_fields_sheet.py LIVE_EXPORT.xlsx OUTPUT.xlsx [EXISTING_LOCATIONS.xlsx]
Fill «خط العرض» و«خط الطول» or paste a Google Maps link, save it as tools/field_locations.xlsx,
then run build_from_live.py again.
"""
import collections, json, os, re, sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

HERE = os.path.dirname(os.path.abspath(__file__))
REGION = {d['name']: d['region'] for d in json.load(open(os.path.join(HERE, 'departments.json'), encoding='utf-8'))}
BIDI = re.compile('[‎‏‪-‮⁦-⁩]')
clean = lambda v: re.sub(r'\s+', ' ', BIDI.sub('', str(v or ''))).strip()
HDR = ['رقم الملعب (Field ID)', 'اسم الملعب', 'إدارة التعليم', 'المنطقة', 'عدد المباريات', 'خط العرض', 'خط الطول', 'رابط الموقع (خرائط Google)']


def main(src, out, existing=None):
    keep = {}
    if existing and os.path.exists(existing):
        ws = load_workbook(existing, data_only=True).worksheets[0]
        for r in ws.iter_rows(min_row=2, values_only=True):
            if r and r[0]:
                keep[clean(r[0])] = (r[5], r[6], r[7])
    info, cnt = {}, collections.Counter()
    wb = load_workbook(src, read_only=True, data_only=True)
    for ws in wb.worksheets:
        if ws.title == 'Summary':
            continue
        it = ws.iter_rows(values_only=True)
        c = {clean(h): i for i, h in enumerate(next(it))}
        for r in it:
            if r[0] is None:
                continue
            fid = clean(r[c['Field ID']])
            info[fid] = (clean(r[c['Field Name']]), clean(r[c['Sub Education Admin']]))
            cnt[fid] += 1
    out_wb = Workbook(); ws = out_wb.active; ws.title = 'مواقع الملاعب'; ws.sheet_view.rightToLeft = True
    ws.append(HDR)
    for i, w in enumerate([28, 42, 30, 24, 14, 13, 13, 46], 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = w
        cell = ws.cell(1, i)
        cell.font = Font(name='Tajawal', bold=True, color='FFFFFF')
        cell.fill = PatternFill('solid', fgColor='211364' if i >= 6 else '2517FF')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
    ws.row_dimensions[1].height = 32
    ws.freeze_panes = 'C2'
    for fid in sorted(info, key=lambda k: (REGION.get(info[k][1], ''), info[k][1], -cnt[k])):
        name, dept = info[fid]
        ws.append([fid, name, dept, REGION.get(dept, ''), cnt[fid]] + list(keep.get(fid, (None, None, None))))
    out_wb.save(out)
    print(len(info), 'venues →', out, f'({sum(1 for k in info if keep.get(k, (None,))[0])} with saved locations)')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else os.path.join(HERE, 'field_locations.xlsx'))
