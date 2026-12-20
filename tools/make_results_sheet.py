"""Results request sheet: the group-stage matches of a date range, ready for the team to fill.

Usage: python3 tools/make_results_sheet.py LIVE_EXPORT.xlsx FROM_DATE TO_DATE OUTPUT.xlsx [--missing]
       (dates as YYYY-MM-DD; FROM = TO for one day)
       --missing: only matches with no result yet in tools/results_store.json (everything still due).
The team fills only the three yellow columns; the sheet goes back to build_results.py as is.
"""
import os, sys
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_from_live import DIDX, DEPTS, clean, team, round_label  # noqa: E402

COLS = [('رقم المباراة (Match ID)', 27), ('التاريخ', 12), ('اليوم', 9), ('الوقت', 8), ('المنطقة', 20), ('إدارة التعليم', 26), ('الجنس', 8), ('الفئة', 7),
        ('المجموعة', 9), ('الجولة', 22), ('الفريق الأول', 40), ('الفريق الثاني', 40), ('الملعب', 30),
        ('أهداف الفريق الأول', 11), ('أهداف الفريق الثاني', 11), ('حالة المباراة', 20), ('ملاحظات', 26)]
FILL_FROM = 14  # first column the team fills (1-based)
STATUSES = ['لُعبت', 'انسحاب الفريق الأول', 'انسحاب الفريق الثاني', 'انسحاب الفريقين', 'مؤجلة', 'ملغاة']
DAYS = {'Sun': 'الأحد', 'Mon': 'الاثنين', 'Tue': 'الثلاثاء', 'Wed': 'الأربعاء', 'Thu': 'الخميس', 'Fri': 'الجمعة', 'Sat': 'السبت'}


def main(src, d1, d2, out, missing=False):
    import json
    store = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results_store.json'), encoding='utf-8')) if missing else {}
    rows = []
    wb = load_workbook(src, read_only=True, data_only=True)
    for ws in wb.worksheets:
        if ws.title == 'Summary':
            continue
        it = ws.iter_rows(values_only=True)
        c = {clean(h): i for i, h in enumerate(next(it))}
        for r in it:
            if r[0] is None or clean(r[c['Stage']]) != 'Grouping':
                continue
            date = str(r[c['Game Date']])[:10]
            dept = clean(r[c['Sub Education Admin']])
            if not (d1 <= date <= d2) or dept not in DIDX or clean(r[c['Match ID']]) in store:
                continue
            rows.append([clean(r[c['Match ID']]), date, DAYS.get(clean(r[c['Day']]), clean(r[c['Day']])), clean(r[c['Game Time (KSA)']])[:5],
                         DEPTS[DIDX[dept]]['region'], dept, 'بنين' if clean(r[c['Gender']]) == 'Male' else 'بنات', clean(r[c['Age Group']]),
                         clean(r[c['Group']]), round_label('Grouping', clean(r[c['Group']]), r[c['Round']])[0], team(r[c['Team A']]), team(r[c['Team B']]),
                         clean(r[c['Field Name']])])
    rows.sort(key=lambda x: (x[4], x[5], x[1], x[3], x[6], x[7], x[8]))
    o = Workbook()
    ws = o.active
    ws.title = 'النتائج'
    ws.sheet_view.rightToLeft = True
    ws.append([h for h, _ in COLS])
    thin = Side(style='thin', color='D4D8E6')
    for i, (h, w) in enumerate(COLS, 1):
        cell = ws.cell(1, i)
        cell.font = Font(name='Tajawal', bold=True, color='211364' if i >= FILL_FROM else 'FFFFFF')
        cell.fill = PatternFill('solid', fgColor='FFE066' if i >= FILL_FROM else '2517FF')
        cell.alignment = Alignment(horizontal='center', vertical='center', wrap_text=True)
        ws.column_dimensions[cell.column_letter].width = w
    ws.row_dimensions[1].height = 36
    ws.freeze_panes = 'B2'
    ws.auto_filter.ref = f'A1:{ws.cell(1, len(COLS)).column_letter}{len(rows) + 1}'
    yellow = PatternFill('solid', fgColor='FFF7C2')
    for r in rows:
        ws.append(r + [None, None, None, None])
    for row in ws.iter_rows(min_row=2, min_col=FILL_FROM, max_col=FILL_FROM + 2):
        for cell in row:
            cell.fill = yellow
            cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
    n = len(rows) + 1
    L = lambda k: ws.cell(1, k).column_letter
    dv = DataValidation(type='list', formula1='"' + ','.join(STATUSES) + '"', allow_blank=True, showErrorMessage=True, errorTitle='قيمة غير صحيحة', error='اختر الحالة من القائمة.')
    ws.add_data_validation(dv); dv.add(f'{L(FILL_FROM + 2)}2:{L(FILL_FROM + 2)}{n}')
    gv = DataValidation(type='whole', operator='between', formula1='0', formula2='60', allow_blank=True, showErrorMessage=True, errorTitle='رقم غير صحيح', error='أدخل عدد الأهداف رقماً صحيحاً.')
    ws.add_data_validation(gv); gv.add(f'{L(FILL_FROM)}2:{L(FILL_FROM + 1)}{n}')
    ins = o.create_sheet('طريقة التعبئة')
    ins.sheet_view.rightToLeft = True
    ins.column_dimensions['A'].width = 120
    lines = [
        ('طريقة تعبئة نتائج دوري المدارس لكرة القدم', True),
        ('تُعبّأ الأعمدة الصفراء الثلاثة فقط لكل مباراة، ولا يُعدّل أي عمود آخر أو ترتيب الأعمدة أو رقم المباراة.', False),
        ('', False),
        ('حالة المباراة (من القائمة):', True),
        ('• لُعبت: تُكتب أهداف الفريقين كما انتهت المباراة.', False),
        ('• انسحاب الفريق الأول / الثاني: يُترك عدد الأهداف فارغاً، فتُحتسب النتيجة تلقائياً 5–0 للصالات و3–0 للعشب (U15 بنين).', False),
        ('  إذا انسحب الفريق أثناء المباراة وكان الفارق أكبر، تُكتب النتيجة لحظة الانسحاب وتُعتمد (المادة 4).', False),
        ('• انسحاب الفريقين: يُترك عدد الأهداف فارغاً (خسارة للطرفين دون نقاط أو أهداف).', False),
        ('• مؤجلة أو ملغاة: يُترك عدد الأهداف فارغاً، ويُكتب الموعد الجديد أو السبب في الملاحظات.', False),
        ('', False),
        ('الانسحاب يشمل (المادة 4): التأخر أكثر من 20 دقيقة، أو الامتناع، أو مغادرة الملعب قبل النهاية، أو تقديم قائمة أقل من الحد الأدنى.', False),
        ('الصف الفارغ في «حالة المباراة» يعني أن النتيجة لم تُرصد بعد، ويبقى ظاهراً في الموقع ضمن «نتائج لم تُرصد».', False),
    ]
    for i, (t, b) in enumerate(lines, 1):
        cell = ins.cell(i, 1, t)
        cell.font = Font(name='Tajawal', bold=b, size=14 if i == 1 else 11, color='211364' if b else '1A1555')
        cell.alignment = Alignment(horizontal='right', vertical='center', wrap_text=True, readingOrder=2)
    o.save(out)
    print(f'{len(rows):,} مباراة ({d1} → {d2}) → {out}')


if __name__ == '__main__':
    main(*sys.argv[1:5], missing='--missing' in sys.argv[5:])
