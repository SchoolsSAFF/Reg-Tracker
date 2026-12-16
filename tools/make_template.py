"""Create the Arabic Excel template for the Schools League match schedule.

Usage: python3 tools/make_template.py OUTPUT.xlsx
"""
import json, os, sys
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

HERE = os.path.dirname(os.path.abspath(__file__))
DEPTS = json.load(open(os.path.join(HERE, 'departments.json'), encoding='utf-8'))
GENDERS = ['بنين', 'بنات']
AGES = ['U9', 'U12', 'U13', 'U15']
STATUSES = ['مجدولة', 'أقيمت', 'مؤجلة', 'ملغاة']
TYPES = ['ملعب عشبي', 'صالة']
MAX_MATCHES, MAX_STADS = 20000, 2000

NAVY, BLUE, MINT, PANEL, LINE = '211364', '2517FF', '56FFCC', 'E9EBF3', 'D4D8E6'
head_font = Font(name='Tajawal', bold=True, color='FFFFFF', size=11)
head_fill = PatternFill('solid', fgColor=BLUE)
req_fill = PatternFill('solid', fgColor=NAVY)
ex_font = Font(name='Tajawal', italic=True, color='8E93C4')
body_font = Font(name='Tajawal', size=11)
thin = Side(style='thin', color=LINE)
border = Border(left=thin, right=thin, top=thin, bottom=thin)
center = Alignment(horizontal='center', vertical='center', wrap_text=True, readingOrder=2)
right = Alignment(horizontal='right', vertical='center', wrap_text=True, readingOrder=2)


def header(ws, cols, required):
    ws.sheet_view.rightToLeft = True
    for i, (name, width) in enumerate(cols, 1):
        c = ws.cell(row=1, column=i, value=name)
        c.font = head_font
        c.fill = req_fill if name in required else head_fill
        c.alignment = center
        c.border = border
        ws.column_dimensions[c.column_letter].width = width
    ws.row_dimensions[1].height = 34
    ws.freeze_panes = 'A2'


def main(out):
    wb = Workbook()

    # --- instructions
    ins = wb.active
    ins.title = 'تعليمات'
    ins.sheet_view.rightToLeft = True
    ins.column_dimensions['A'].width = 110
    lines = [
        ('قالب جدول مباريات دوري المدارس لكرة القدم 2026–2027', Font(name='Tajawal', bold=True, size=16, color=NAVY)),
        ('يُستخدم هذا الملف لتحديث صفحة «لوحة التحكم» في موقع متابعة التسجيل.', body_font),
        ('', body_font),
        ('1) ورقة «الملاعب»: سجّلي كل ملعب مرة واحدة مع إدارة التعليم التابع لها وموقعه.', Font(name='Tajawal', bold=True, size=12)),
        ('   • يكفي إدخال خط العرض وخط الطول، أو لصق رابط الموقع من خرائط Google (يحتوي على الإحداثيات) في عمود الرابط.', body_font),
        ('   • يجب ألا يتكرر اسم الملعب داخل الإدارة الواحدة.', body_font),
        ('2) ورقة «المباريات»: صف واحد لكل مباراة.', Font(name='Tajawal', bold=True, size=12)),
        ('   • اختاري إدارة التعليم والجنس والفئة العمرية والحالة من القوائم المنسدلة.', body_font),
        ('   • اسم الملعب يجب أن يطابق اسمه في ورقة «الملاعب» للإدارة نفسها حتى يظهر على الخريطة.', body_font),
        ('   • التاريخ بصيغة تاريخ Excel (مثال: 2026/12/16)، والوقت بصيغة 24 ساعة (مثال: 09:30).', body_font),
        ('   • الأعمدة ذات الرأس الداكن إلزامية؛ عمود الحالة اختياري ويُعتبر «مجدولة» إذا تُرك فارغاً.', body_font),
        ('3) الصف الأول في كل ورقة مثال توضيحي (ملاحظته تبدأ بكلمة «مثال») ويتجاهله التحديث تلقائياً، ويمكن حذفه.', body_font),
        ('4) أرسلي الملف بعد تعبئته، وسيُحدَّث الموقع ويُرفق تقرير بأي صفوف تحتاج تصحيحاً.', body_font),
    ]
    for i, (txt, f) in enumerate(lines, 1):
        c = ins.cell(row=i, column=1, value=txt)
        c.font = f
        c.alignment = right
        ins.row_dimensions[i].height = 30 if i == 1 else 22

    # --- lists
    li = wb.create_sheet('القوائم')
    li.sheet_view.rightToLeft = True
    for col, (title, values, w) in enumerate([
        ('إدارة التعليم', [d['name'] for d in DEPTS], 34), ('المنطقة', [d['region'] for d in DEPTS], 26),
        ('الجنس', GENDERS, 10), ('الفئة العمرية', AGES, 14), ('الحالة', STATUSES, 12), ('نوع الملعب', TYPES, 14)], 1):
        c = li.cell(row=1, column=col, value=title)
        c.font, c.fill, c.alignment = head_font, head_fill, center
        li.column_dimensions[c.column_letter].width = w
        for r, v in enumerate(values, 2):
            li.cell(row=r, column=col, value=v).font = body_font
    n = len(DEPTS) + 1
    ref = {'dept': f"'القوائم'!$A$2:$A${n}", 'gender': "'القوائم'!$C$2:$C$3", 'age': "'القوائم'!$D$2:$D$5",
           'status': "'القوائم'!$E$2:$E$5", 'type': "'القوائم'!$F$2:$F$3"}

    # --- stadiums
    st = wb.create_sheet('الملاعب', 1)
    scols = [('اسم الملعب', 34), ('إدارة التعليم', 32), ('نوع الملعب', 14), ('خط العرض', 13), ('خط الطول', 13), ('رابط الموقع (خرائط Google)', 44), ('ملاحظات', 26)]
    header(st, scols, {'اسم الملعب', 'إدارة التعليم'})
    ex = ['ملعب مدرسة (مثال)', 'محافظة جدة', 'ملعب عشبي', 21.5433, 39.1728, '', 'مثال — احذفي هذا الصف']
    for i, v in enumerate(ex, 1):
        c = st.cell(row=2, column=i, value=v); c.font = ex_font; c.alignment = right
    for col, key in ((2, 'dept'), (3, 'type')):
        dv = DataValidation(type='list', formula1=ref[key], allow_blank=True, showErrorMessage=True,
                            errorTitle='قيمة غير صحيحة', error='اختاري قيمة من القائمة.')
        st.add_data_validation(dv)
        L = st.cell(row=2, column=col).column_letter
        dv.add(f'{L}2:{L}{MAX_STADS}')
    for L in ('D', 'E'):
        dv = DataValidation(type='decimal', operator='between', formula1='10', formula2='40', allow_blank=True,
                            showErrorMessage=True, errorTitle='إحداثيات غير صحيحة', error='أدخلي رقماً عشرياً، مثل 24.7136 أو 46.6753.')
        if L == 'E':
            dv.formula1, dv.formula2 = '30', '60'
        st.add_data_validation(dv)
        dv.add(f'{L}2:{L}{MAX_STADS}')

    # --- matches
    ma = wb.create_sheet('المباريات', 1)
    mcols = [('التاريخ', 14), ('الوقت', 10), ('إدارة التعليم', 32), ('الجنس', 10), ('الفئة العمرية', 13), ('الفريق الأول', 30), ('الفريق الثاني', 30), ('اسم الملعب', 32), ('الحالة', 12), ('ملاحظات', 26)]
    header(ma, mcols, {'التاريخ', 'إدارة التعليم', 'الجنس', 'الفئة العمرية', 'الفريق الأول', 'الفريق الثاني', 'اسم الملعب'})
    import datetime as dt
    ex = [dt.date(2026, 12, 16), dt.time(9, 30), 'محافظة جدة', 'بنين', 'U15', 'مدرسة (أ)', 'مدرسة (ب)', 'ملعب مدرسة (مثال)', 'مجدولة', 'مثال — احذفي هذا الصف']
    for i, v in enumerate(ex, 1):
        c = ma.cell(row=2, column=i, value=v); c.font = ex_font; c.alignment = right
    ma.cell(row=2, column=1).number_format = 'yyyy/mm/dd'
    ma.cell(row=2, column=2).number_format = 'hh:mm'
    for r in range(3, 400):
        ma.cell(row=r, column=1).number_format = 'yyyy/mm/dd'
        ma.cell(row=r, column=2).number_format = 'hh:mm'
    for col, key in ((3, 'dept'), (4, 'gender'), (5, 'age'), (9, 'status')):
        dv = DataValidation(type='list', formula1=ref[key], allow_blank=True, showErrorMessage=True,
                            errorTitle='قيمة غير صحيحة', error='اختاري قيمة من القائمة.')
        ma.add_data_validation(dv)
        L = ma.cell(row=2, column=col).column_letter
        dv.add(f'{L}2:{L}{MAX_MATCHES}')
    dv = DataValidation(type='date', operator='between', formula1='DATE(2026,9,1)', formula2='DATE(2027,8,31)', allow_blank=True,
                        showErrorMessage=True, errorTitle='تاريخ غير صحيح', error='أدخلي تاريخاً ضمن موسم 2026–2027، مثل 2026/12/16.')
    ma.add_data_validation(dv); dv.add(f'A2:A{MAX_MATCHES}')
    wb.move_sheet('المباريات', offset=-(wb.sheetnames.index('المباريات') - 1))
    wb.save(out)
    print('saved', out, wb.sheetnames)


if __name__ == '__main__':
    main(sys.argv[1])
