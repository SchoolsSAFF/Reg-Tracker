# -*- coding: utf-8 -*-
"""English rendering of Arabic school, team and venue names for the Schools League site.

school_en("ابتدائية عمرو بن الجموح") -> "Amr bin Al-Jamouh Primary School"
team_en("الابتدائية الثالثة والعشرون بالدمام (صقور التحدي)") -> "23rd Primary School, Dammam (Challenge Falcons)"

Order of lookup for each word: en_overrides.json (whole names) → phrases → ordinals → en_dictionary.py → transliteration.
"""
import json, os, re

from en_dictionary import ALL, PLACES, NAMES, WORDS, GENERIC, TRANSLIT

SCHOOL_ORDER = (GENERIC, TRANSLIT, NAMES, PLACES)
NICK_ORDER = (WORDS, GENERIC, TRANSLIT, NAMES, PLACES)
MODE = {'order': SCHOOL_ORDER}

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    OVERRIDES = json.load(open(os.path.join(HERE, 'en_overrides.json'), encoding='utf-8'))
except FileNotFoundError:
    OVERRIDES = {}

DIAC = re.compile('[ً-ٰٟـ]')
BIDI = re.compile('[‎‏‪-‮⁦-⁩]')
AR = re.compile('[؀-ۿ]')
DIGITS = str.maketrans('٠١٢٣٤٥٦٧٨٩', '0123456789')
STATS = {'dict': 0, 'translit': 0}


def norm(w):
    return re.sub('[أإآٱ]', 'ا', DIAC.sub('', w))


def variants(w):
    out = [w]
    if w.endswith('ه') and not w.endswith('الله') and len(w) > 3: out.append(w[:-1] + 'ة')
    if w.endswith('ة'): out.append(w[:-1] + 'ه')
    if w.endswith('ى'): out.append(w[:-1] + 'ي')
    if w.endswith('ي'): out.append(w[:-1] + 'ى')
    return out


def lookup(w):
    for d in MODE['order']:
        for v in variants(w):
            if v in d: return d[v]
    return None


# ---- generic school words
TYPE = {}
for k in ('ابتدائية', 'الابتدائية', 'ابتدائي', 'الابتدائي'): TYPE[k] = 'Primary School'
for k in ('متوسطة', 'المتوسطة', 'متوسط', 'المتوسط'): TYPE[k] = 'Intermediate School'
for k in ('ثانوية', 'الثانوية', 'ثانوي', 'الثانوي'): TYPE[k] = 'Secondary School'
for k in ('مدرسة', 'المدرسة'): TYPE[k] = 'School'
for k in ('مدارس', 'المدارس'): TYPE[k] = 'Schools'
for k in ('مجمع', 'المجمع'): TYPE[k] = 'Complex'
for k in ('اكاديمية', 'الاكاديمية', 'اكاديمي'): TYPE[k] = 'Academy'
for k in ('معهد', 'المعهد'): TYPE[k] = 'Institute'
for k in ('مركز', 'المركز'): TYPE[k] = 'Centre'
VENUE = {'ملعب': 'Pitch', 'الملعب': 'Pitch', 'ملاعب': 'Pitches', 'الملاعب': 'Pitches', 'صالة': 'Hall', 'الصالة': 'Hall', 'صالات': 'Halls'}
MOD = {}
for k in ('الاهلية', 'اهلية', 'الاهلي', 'اهلي', 'الخاصة'): MOD[k] = 'Private'
for k in ('العالمية', 'عالمية', 'العالمي', 'عالمي', 'الدولية', 'دولية', 'الدولي'): MOD[k] = 'International'
for k in ('النموذجية', 'نموذجية'): MOD[k] = 'Model'
for k in ('الحكومية',): MOD[k] = 'Public'
PHRASES = [  # (normalised words, english, role)
    ('تحفيظ القران الكريم', 'Quran Memorization', 'mod'), ('لتحفيظ القران الكريم', 'Quran Memorization', 'mod'), ('التحفيظ القران الكريم', 'Quran Memorization', 'mod'),
    ('تحفيظ القران', 'Quran Memorization', 'mod'), ('لتحفيظ القران', 'Quran Memorization', 'mod'), ('لتحفيظ', 'Quran Memorization', 'mod'), ('تحفيظ', 'Quran Memorization', 'mod'), ('التحفيظ', 'Quran Memorization', 'mod'),
    ('للطفولة المبكرة', 'Early Childhood', 'mod'), ('الطفولة المبكرة', 'Early Childhood', 'mod'), ('طفولة مبكرة', 'Early Childhood', 'mod'), ('والطفولة المبكرة', 'Early Childhood', 'mod'),
    ('الطفولة', 'Early Childhood', 'mod'), ('طفولة', 'Early Childhood', 'mod'), ('ورياض الاطفال', 'Kindergarten', 'mod'), ('رياض الاطفال', 'Kindergarten', 'type'), ('روضة', 'Kindergarten', 'type'),
    ('القسم المتوسط', 'Intermediate Section', 'tail'), ('القسم الابتدائي', 'Primary Section', 'tail'), ('القسم العربي', 'Arabic Section', 'tail'), ('القسم الدولي', 'International Section', 'tail'),
    ('مجمع النشاط الطلابي', 'Student Activity Complex', 'type'), ('النشاط الطلابي', 'Student Activity', 'mod'),
    ('خادم الحرمين الشريفين', 'Custodian of the Two Holy Mosques', 'word'), ('ام المؤمنين', 'Mother of the Believers', 'word'), ('رضي الله عنها', '', 'word'), ('رضي الله عنه', '', 'word'),
    ('الملك عبدالعزيز', 'King Abdulaziz', 'word'), ('الملك عبد العزيز', 'King Abdulaziz', 'word'), ('عبد الله', 'Abdullah', 'word'), ('عبد العزيز', 'Abdulaziz', 'word'), ('عبد الرحمن', 'Abdulrahman', 'word'),
    ('ذو النورين', 'Dhu Al-Nurayn', 'word'), ('ذو القرنين', 'Dhul-Qarnayn', 'word'), ('ابو بكر', 'Abu Bakr', 'word'), ('ابي بكر', 'Abi Bakr', 'word'), ('ابن تيمية', 'Ibn Taymiyyah', 'word'),
    ('دار الحديث', 'Dar Al-Hadith', 'word'), ('دار العلوم', 'Dar Al-Uloom', 'word'), ('دار الهجرة', 'Dar Al-Hijrah', 'word'), ('اول متوسط', '1st Intermediate', 'word'), ('ثاني متوسط', '2nd Intermediate', 'word'), ('ثالث متوسط', '3rd Intermediate', 'word'),
    ('مرحلة', 'Stage', 'word'),
]
PHRASES = sorted(((p.split(), e, r) for p, e, r in PHRASES), key=lambda x: -len(x[0]))

UNITS = {'الاولى': 1, 'الاولي': 1, 'الاول': 1, 'الحادية': 1, 'الحادي': 1, 'الثانية': 2, 'الثاني': 2, 'الثالثة': 3, 'الثالث': 3, 'الرابعة': 4, 'الرابع': 4,
         'الخامسة': 5, 'الخامس': 5, 'السادسة': 6, 'السادس': 6, 'السابعة': 7, 'السابع': 7, 'الثامنة': 8, 'الثامن': 8, 'التاسعة': 9, 'التاسع': 9, 'العاشرة': 10, 'العاشر': 10}
TENS = {'العشرون': 20, 'العشرين': 20, 'الثلاثون': 30, 'الثلاثين': 30, 'الاربعون': 40, 'الاربعين': 40, 'الخمسون': 50, 'الخمسين': 50, 'الستون': 60, 'الستين': 60,
        'السبعون': 70, 'السبعين': 70, 'الثمانون': 80, 'الثمانين': 80, 'التسعون': 90, 'التسعين': 90}
HUND = {'المائة': 100, 'المئة': 100, 'المائه': 100, 'المئه': 100, 'المئتين': 200, 'المائتين': 200, 'الثلاثمائة': 300, 'الثلاثمئة': 300, 'الاربعمائة': 400}
GRADE = {'اول': '1st', 'ثاني': '2nd', 'ثالث': '3rd', 'رابع': '4th', 'خامس': '5th', 'سادس': '6th'}


def uvar(w):
    for v in variants(w):
        if v in UNITS: return UNITS[v]
    return None


def tvar(w):
    w2 = w[1:] if w.startswith('و') else w
    for v in variants(w2):
        if v in TENS: return TENS[v]
    return None


def hvar(w):
    for v in variants(w):
        if v in HUND: return HUND[v]
    return None


def ordinal(n):
    suf = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f'{n}{suf}'


def parse_ordinal(ws, i):
    """Return (number, words used) for an ordinal starting at ws[i], or (None, 0)."""
    j, n = i, None
    u = uvar(ws[j]) if j < len(ws) else None
    if u is not None:
        n = u; j += 1
        if j < len(ws) and ws[j] in ('عشر', 'عشرة', 'عشره'): n += 10; j += 1
        elif j < len(ws) and tvar(ws[j]) and ws[j].startswith('و'): n += tvar(ws[j]); j += 1
    elif j < len(ws) and tvar(ws[j]) and not ws[j].startswith('و'):
        n = tvar(ws[j]); j += 1
    elif j < len(ws) and hvar(ws[j]):
        return hvar(ws[j]), 1
    if n is None: return None, 0
    if j + 1 < len(ws) + 1 and j < len(ws) and ws[j] == 'بعد' and j + 1 < len(ws) and hvar(ws[j + 1]):
        n += hvar(ws[j + 1]); j += 2
    return n, j - i


# ---- transliteration fallback
CONS = {'ب': 'b', 'ت': 't', 'ث': 'th', 'ج': 'j', 'ح': 'h', 'خ': 'kh', 'د': 'd', 'ذ': 'dh', 'ر': 'r', 'ز': 'z', 'س': 's', 'ش': 'sh', 'ص': 's', 'ض': 'd',
        'ط': 't', 'ظ': 'z', 'غ': 'gh', 'ف': 'f', 'ق': 'q', 'ك': 'k', 'ل': 'l', 'م': 'm', 'ن': 'n', 'ه': 'h', 'ة': 'h', 'ء': '', 'ئ': 'e', 'ؤ': 'u', 'ع': ''}


def translit(w):
    STATS['translit'] += 1
    pre = ''
    if w.startswith('ال') and len(w) > 3: pre, w = 'Al-', w[2:]
    out, prev_cons = [], False
    for k, ch in enumerate(w):
        last = k == len(w) - 1
        if ch == 'ا': out.append('a'); prev_cons = False
        elif ch == 'ى': out.append('a'); prev_cons = False
        elif ch == 'و':
            if k == 0: out.append('w'); prev_cons = True
            elif prev_cons: out.append('u' if not last else 'u'); prev_cons = False
            else: out.append('w'); prev_cons = True
        elif ch == 'ي':
            if k == 0: out.append('y'); prev_cons = True
            elif prev_cons: out.append('i'); prev_cons = False
            else: out.append('y'); prev_cons = True
        elif ch == 'ة': out.append('ah' if out and out[-1][-1:] != 'a' else 'h'); prev_cons = False
        elif ch == 'ع':
            if prev_cons: out.append('a'); prev_cons = False
            elif k == 0: out.append('A'.lower()); prev_cons = False
        elif ch in CONS:
            c = CONS[ch]
            if not c: continue
            if prev_cons and k > 1: out.append('a')
            elif prev_cons and k == 1: out.append('a')
            out.append(c); prev_cons = True
        else:
            out.append(ch); prev_cons = False
    s = ''.join(out)
    s = re.sub(r'(.)\1\1+', r'\1\1', s)
    return pre + (s[:1].upper() + s[1:] if s else s)


def word_en(w):
    """English for one normalised Arabic word, handling و / ب / لل prefixes."""
    t = lookup(w)
    if t is not None: STATS['dict'] += 1; return t, None
    if w.startswith('و') and len(w) > 3:
        t = lookup(w[1:])
        if t is not None: STATS['dict'] += 1; return '& ' + t, None
    if w.startswith('ب') and len(w) > 3:
        stem = w[1:]
        for v in variants(stem):
            if v in PLACES: STATS['dict'] += 1; return None, PLACES[v]
        if stem.startswith('ال'):
            t = lookup(stem)
            if t is not None: STATS['dict'] += 1; return None, t
    if w.startswith('لل') and len(w) > 4:
        t = lookup('ال' + w[2:])
        if t is not None: STATS['dict'] += 1; return 'for ' + t, None
    if w.startswith('ال'):
        t = lookup(w[2:])
        if t is not None and t[:1].isupper() and not t.startswith('Al-'): STATS['dict'] += 1; return t, None
    return translit(w), None


def tokens(s):
    s = BIDI.sub('', s).translate(DIGITS)
    s = re.sub(r'[()\[\]{}«»"“”،,]', ' ', s)
    s = re.sub(r'\s*[-–—_/]\s*', ' - ', s)
    s = re.sub(r'(?<=[\u0600-\u06FF])(?=\d)|(?<=\d)(?=[\u0600-\u06FF])', ' ', s)
    s = s.replace('.', ' ')
    return [norm(x) for x in s.split()]


def school_en(name, nickname=False):
    if not name: return ''
    raw = BIDI.sub('', name).strip()
    if raw in OVERRIDES: return OVERRIDES[raw]
    if not AR.search(raw): return raw
    MODE['order'] = NICK_ORDER if nickname else SCHOOL_ORDER
    ws = tokens(raw)
    core, mods, types, venues, tail, places = [], [], [], [], [], []
    i = 0
    while i < len(ws):
        w = ws[i]
        hit = None
        for p, e, role in PHRASES:
            if ws[i:i + len(p)] == p: hit = (p, e, role); break
        if hit:
            p, e, role = hit
            if e:
                {'mod': mods, 'type': types, 'tail': tail}.get(role, core).append(e)
            i += len(p); continue
        n, used = parse_ordinal(ws, i)
        if n and (i > 0 and any(ws[i - 1] in d for d in (TYPE, VENUE)) or (i + used < len(ws) and ws[i + used] in TYPE) or used > 1):
            core.insert(0, ordinal(n)); i += used; continue
        if w == '-':
            rest = ws[i + 1:]
            if rest and all(lookup(x) or x.startswith('ب') for x in rest[:1]) and any(v in PLACES for x in rest for v in variants(x)):
                places.append(' '.join(word_en(x)[0] or word_en(x)[1] for x in rest)); break
            i += 1; continue
        if not nickname and w in TYPE: types.append(TYPE[w]); i += 1; continue
        if not nickname and w.startswith('و') and w[1:] in TYPE: types.append(TYPE[w[1:]]); i += 1; continue
        if w in ('بمحافظة', 'بمنطقة', 'بمدينة') and i + 1 < len(ws) and AR.search(ws[i + 1]):
            t, pl = word_en(ws[i + 1]); places.append(t or pl); i += 2; continue
        if w in ('حي', 'بحي') and i + 1 < len(ws) and AR.search(ws[i + 1]):
            t, pl = word_en(ws[i + 1]); places.append((t or pl) + ' District'); i += 2; continue
        if (w.startswith('بال') and len(w) > 5 or (i == len(ws) - 1 and w.startswith('ب') and len(w) > 3 and i > 0)) and lookup(w) is None and lookup(w[1:]) is None:
            places.append(translit(w[1:])); i += 1; continue
        if not nickname and w in VENUE: venues.append(VENUE[w]); i += 1; continue
        if not nickname and w in MOD: mods.append(MOD[w]); i += 1; continue
        if nickname and w in GRADE: core.append(GRADE[w]); i += 1; continue
        if nickname and w in TYPE: core.append(TYPE[w].replace(' School', '')); i += 1; continue
        if nickname and w in MOD: core.append(MOD[w]); i += 1; continue
        if w in ('في', 'فى') and i + 1 < len(ws):
            t, pl = word_en(ws[i + 1]); places.append(t or pl); i += 2; continue
        if not AR.search(w): core.append(w); i += 1; continue
        t, pl = word_en(w)
        if pl: places.append(pl)
        else: core.append(t)
        i += 1
    # most specific school type wins: Primary/Intermediate/Secondary over School/Schools
    spec = [t for t in types if t not in ('School', 'Schools', 'Complex')]
    other = [t for t in types if t in ('Complex', 'Academy', 'Kindergarten', 'Student Activity Complex', 'Institute', 'Centre')]
    tparts = []
    if spec: tparts.append(spec[-1] if len(set(spec)) == 1 else ' & '.join(dict.fromkeys(x.replace(' School', '') for x in spec)) + ' School')
    elif 'Schools' in types: tparts.append('Schools')
    elif 'School' in types: tparts.append('School')
    for o in other:
        if o not in tparts: tparts.append(o)
    seen = set(); mods = [m for m in mods if not (m in seen or seen.add(m))]
    out = ' '.join(x for x in core + mods + tparts + venues + tail if x)
    if nickname and len(core) == 2 and not mods and not types and core[0] in TEAM_NOUNS:
        out = core[1].replace('Al-', '') + ' ' + core[0] if core[1] not in ('&',) else out
    if places: out += ', ' + ', '.join(dict.fromkeys(p for p in places if p))
    out = re.sub(r'\s+', ' ', out).strip(' ,-')
    out = re.sub(r'\bbin\b', 'bin', out)
    return out[:1].upper() + out[1:] if out else raw


TEAM_NOUNS = {'Stars', 'Falcons', 'Cubs', 'Knights', 'Champions', 'Lions', 'Tigers', 'Eagles', 'Legends', 'Buds', 'Pioneers', 'Generations', 'Sons',
              'Talents', 'Princesses', 'Queens', 'Butterflies', 'Flowers', 'Wolves', 'Cheetahs', 'Team', 'Youth', 'Blossoms', 'Elite', 'Girls', 'Boys', 'Squad', 'Club'}


def team_en(team):
    """'school (nickname)' as built by build_from_live.team()."""
    if not team: return ''
    m = re.match(r'^(.*) \((.*)\)$', team)
    if not m: return school_en(team)
    school, nick = m[1], m[2]
    s_en = school_en(school)
    n_en = school_en(nick, nickname=True) if AR.search(nick) else nick
    return f'{s_en} ({n_en})' if n_en and n_en != s_en else s_en


def field_en(name):
    return school_en(name)
