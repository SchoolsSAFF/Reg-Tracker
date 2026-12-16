# -*- coding: utf-8 -*-
"""Arabic → English word list for school, team and venue names (Schools League).

Keys are normalised Arabic (أ/إ/آ → ا, no diacritics). Values are English.
Generic school words are handled in en_translate.py; this file holds names, places and nicknames.
Add or correct entries freely; exact whole-name corrections go in en_overrides.json.
"""

# ---- places (conventional English spellings)
PLACES = {
 'الرياض': 'Riyadh', 'رياض': 'Riyadh', 'جدة': 'Jeddah', 'جده': 'Jeddah', 'مكة': 'Makkah', 'مكه': 'Makkah', 'المكرمة': 'Al-Mukarramah',
 'المدينة': 'Madinah', 'المنورة': 'Al-Munawwarah', 'الدمام': 'Dammam', 'الخبر': 'Khobar', 'الظهران': 'Dhahran', 'القطيف': 'Qatif',
 'الجبيل': 'Jubail', 'الاحساء': 'Al-Ahsa', 'الهفوف': 'Hofuf', 'المبرز': 'Al-Mubarraz', 'حفر': 'Hafar', 'الباطن': 'Al-Batin',
 'الخفجي': 'Khafji', 'سيهات': 'Saihat', 'صفوى': 'Safwa', 'صفوي': 'Safwa', 'تاروت': 'Tarout', 'دارين': 'Darin', 'ابقيق': 'Abqaiq', 'بقيق': 'Abqaiq', 'الثقبة': 'Thuqbah',
 'النعيرية': 'Al-Nairyah', 'قرية': 'Qaryat', 'العليا': 'Al-Ulya', 'تبوك': 'Tabuk', 'تيماء': 'Tayma', 'الوجه': 'Al-Wajh', 'الوجة': 'Al-Wajh', 'املج': 'Umluj', 'ضباء': 'Duba',
 'حقل': 'Haql', 'البدع': 'Al-Bada', 'نيوم': 'NEOM', 'حائل': 'Hail', 'بقعاء': 'Baqaa', 'الغزالة': 'Al-Ghazalah', 'الشنان': 'Al-Shinan', 'الحائط': 'Al-Hait',
 'عرعر': 'Arar', 'رفحاء': 'Rafha', 'طريف': 'Turaif', 'العويقيلة': 'Al-Uwayqilah', 'الجوف': 'Al-Jouf', 'سكاكا': 'Sakaka', 'دومة': 'Dumat', 'الجندل': 'Al-Jandal',
 'القريات': 'Al-Qurayyat', 'طبرجل': 'Tabarjal', 'القصيم': 'Qassim', 'بريدة': 'Buraydah', 'بريده': 'Buraydah', 'عنيزة': 'Unaizah', 'عنيزه': 'Unaizah', 'الرس': 'Al-Rass',
 'البكيرية': 'Al-Bukayriyah', 'المذنب': 'Al-Mithnab', 'البدائع': 'Al-Badai', 'رياض': 'Riyadh', 'الخبراء': 'Al-Khabra', 'عيون': 'Uyun', 'الجواء': 'Al-Jiwa',
 'الطائف': 'Taif', 'القنفذة': 'Al-Qunfudhah', 'الليث': 'Al-Lith', 'رابغ': 'Rabigh', 'خليص': 'Khulais', 'الجموم': 'Al-Jumum', 'الكامل': 'Al-Kamil',
 'ينبع': 'Yanbu', 'العلا': 'AlUla', 'المهد': 'Mahd Al-Dhahab', 'خيبر': 'Khaybar', 'الحناكية': 'Al-Hanakiyah', 'بدر': 'Badr',
 'ابها': 'Abha', 'خميس': 'Khamis', 'مشيط': 'Mushait', 'بيشة': 'Bisha', 'بيشه': 'Bisha', 'النماص': 'Al-Namas', 'تنومة': 'Tanomah', 'محايل': 'Muhayil', 'عسير': 'Asir',
 'رجال': 'Rijal', 'المع': 'Alma', 'سراة': 'Sarat', 'عبيدة': 'Abidah', 'ظهران': 'Dhahran', 'الجنوب': 'Al-Janub', 'احد': 'Ahad', 'رفيدة': 'Rufaidah', 'بلقرن': 'Balqarn',
 'الباحة': 'Al-Baha', 'المخواة': 'Al-Makhwah', 'بلجرشي': 'Baljurashi', 'المندق': 'Al-Mandaq', 'قلوة': 'Qilwah', 'العقيق': 'Al-Aqiq', 'القرى': 'Al-Qura',
 'جازان': 'Jazan', 'صبيا': 'Sabya', 'ابوعريش': 'Abu Arish', 'صامطة': 'Samtah', 'نجران': 'Najran', 'شرورة': 'Sharurah',
 'المجمعة': 'Al-Majmaah', 'الزلفي': 'Al-Zulfi', 'الغاط': 'Al-Ghat', 'شقراء': 'Shaqra', 'الدوادمي': 'Al-Dawadmi', 'عفيف': 'Afif', 'القويعية': 'Al-Quwaiiyah',
 'الخرج': 'Al-Kharj', 'الافلاج': 'Al-Aflaj', 'ليلى': 'Layla', 'ليلي': 'Layla', 'وادي': 'Wadi', 'الدواسر': 'Al-Dawasir', 'الخماسين': 'Al-Khamasin', 'السليل': 'Al-Sulayyil',
 'حوطة': 'Hawtat', 'سدير': 'Sudair', 'الحريق': 'Al-Hariq', 'تمير': 'Tumair', 'جلاجل': 'Jalajil', 'حوطه': 'Hawtat', 'الارطاوية': 'Al-Artawiyah', 'رماح': 'Rimah',
 'الدرعية': 'Diriyah', 'ضرماء': 'Dhurma', 'المزاحمية': 'Al-Muzahmiyah', 'الحوطة': 'Al-Hawtah', 'الدلم': 'Al-Dilam', 'السيح': 'Al-Saih', 'الحوية': 'Al-Hawiyah',
 'القيصومة': 'Al-Qaisumah', 'الصمان': 'Al-Summan', 'عسفان': 'Usfan', 'الشملي': 'Al-Shamli', 'قنا': 'Qana', 'بارق': 'Bariq', 'المجاردة': 'Al-Majardah',
 'السعودية': 'Saudi', 'السعوديه': 'Saudi', 'المملكة': 'Kingdom', 'نجد': 'Najd', 'الحجاز': 'Hejaz', 'تهامة': 'Tihamah', 'اليمامة': 'Al-Yamamah',
 'الاندلس': 'Andalusia', 'اندلس': 'Andalusia', 'قرطبة': 'Cordoba', 'غرناطة': 'Granada', 'اشبيلية': 'Seville', 'اشبيليا': 'Seville', 'صقلية': 'Sicily', 'القيروان': 'Kairouan',
 'القدس': 'Jerusalem', 'فلسطين': 'Palestine', 'الاقصى': 'Al-Aqsa', 'حطين': 'Hattin', 'اليرموك': 'Al-Yarmouk', 'مؤتة': 'Mutah', 'عمورية': 'Amorium', 'القادسية': 'Al-Qadisiyah',
 'القادسيه': 'Al-Qadisiyah', 'قادسية': 'Qadisiyah', 'قادسيه': 'Qadisiyah', 'الحديبية': 'Al-Hudaybiyah', 'الخندق': 'Al-Khandaq', 'حنين': 'Hunayn', 'تبوك': 'Tabuk', 'جواثا': 'Jawatha',
 'عكاظ': 'Ukaz', 'حراء': 'Hira', 'طويق': 'Tuwaiq', 'الفرات': 'Euphrates', 'الكوفة': 'Kufa', 'البصرة': 'Basra', 'بغداد': 'Baghdad', 'دمشق': 'Damascus', 'خوارزم': 'Khwarazm',
 'مدريد': 'Madrid', 'برشلونة': 'Barcelona', 'برشلونه': 'Barcelona', 'ريال': 'Real', 'يونايتد': 'United', 'سيتي': 'City', 'ستار': 'Star', 'ستارز': 'Stars', 'ناسا': 'NASA',
 'الشرقية': 'Eastern', 'الشماليه': 'Northern', 'الشمالية': 'Northern', 'الجنوبية': 'Southern', 'الغربية': 'Western', 'الوسطى': 'Central', 'الشمال': 'the North', 'الشرق': 'the East', 'غرب': 'West', 'الغرب': 'the West',
 'طيبة': 'Taibah', 'طيبه': 'Taibah', 'الحلاه': 'Al-Hulah', 'قارا': 'Qara', 'الوسيعة': 'Al-Wasiah', 'العرداء': 'Al-Ardaa', 'الهياثم': 'Al-Hayathim', 'الدغمية': 'Al-Daghmiyah',
 'العقير': 'Al-Uqair', 'الجوفاء': 'Al-Jawfa', 'الحبيل': 'Al-Hubail', 'الشنانة': 'Al-Shinanah', 'الضرم': 'Al-Dharm', 'عنيكر': 'Unaikir', 'هشبل': 'Hashbal', 'الملقاء': 'Al-Malqa',
 'السروات': 'Al-Sarawat', 'العارض': 'Al-Aridh', 'الصالحية': 'Al-Salihiyah', 'العزيزية': 'Al-Aziziyah', 'الفيصلية': 'Al-Faisaliyah', 'الفيصليه': 'Al-Faisaliyah', 'الخالدية': 'Al-Khalidiyah',
 'المحمدية': 'Al-Muhammadiyah', 'المحمديه': 'Al-Muhammadiyah', 'السعدية': 'Al-Saadiyah', 'الحمدانية': 'Al-Hamdaniyah', 'الفهدية': 'Al-Fahdiyah', 'الهلالية': 'Al-Hilaliyah',
 'الشيحية': 'Al-Shihiyah', 'البديعة': 'Al-Badiah', 'النزهة': 'Al-Nuzhah', 'الربوة': 'Al-Rabwah', 'الروضة': 'Al-Rawdah', 'العوالي': 'Al-Awali', 'المروج': 'Al-Muruj',
 'الوشم': 'Al-Washm', 'الجوة': 'Al-Juwwah', 'الدفي': 'Al-Daffi', 'الاوجام': 'Al-Awjam', 'الفرعة': 'Al-Faraa', 'العسلة': 'Al-Asalah', 'الشعف': 'Al-Shaaf', 'الحماطة': 'Al-Hamatah',
 'القصب': 'Al-Qasab', 'الكدوة': 'Al-Kadwah', 'النابية': 'Al-Nabiyah', 'النويعمة': 'Al-Nuwaimah', 'الحليلة': 'Al-Halilah', 'المحاسنة': 'Al-Mahasinah', 'الاطاولة': 'Al-Atawlah',
 'ابحر': 'Obhur', 'العاقول': 'Al-Aqoul', 'الولامين': 'Al-Walamin', 'القوز': 'Al-Qouz', 'الطرف': 'Al-Taraf', 'مصدة': 'Masdah', 'الجرن': 'Al-Jurn', 'شواص': 'Shawas',
 'الحجرة': 'Al-Hajrah', 'الزويراء': 'Al-Zuwairaa', 'الغالة': 'Al-Ghalah', 'الحمام': 'Al-Hammam', 'اللدام': 'Al-Ladam', 'الاشتاء': 'Al-Ishta', 'قفار': 'Qufar', 'سنام': 'Sanam',
 'الوهدة': 'Al-Wahdah', 'خاط': 'Khat', 'الاسفل': 'Al-Asfal', 'غميقة': 'Ghumaiqah', 'شفان': 'Shafan', 'الكوفي': 'Al-Kufi', 'الصواري': 'Al-Sawari', 'جهام': 'Jaham',
 'الفيحاء': 'Al-Fayha', 'النسيم': 'Al-Naseem', 'الياسمين': 'Al-Yasmin', 'الريان': 'Al-Rayyan', 'الروابي': 'Al-Rawabi', 'الضاحية': 'Al-Dhahiyah', 'المشارق': 'Al-Mashariq',
 'العين': 'Al-Ain', 'العيون': 'Al-Uyun', 'الوادي': 'Al-Wadi', 'الساحل': 'Al-Sahil', 'الجبل': 'Al-Jabal', 'الشعبين': 'Al-Shabain', 'العمران': 'Al-Omran', 'المدائن': 'Al-Madain',
 'الحرس': 'National Guard', 'الجوية': 'Air Base', 'القاعدة': 'Base', 'القاعده': 'Base', 'قاعدة': 'Base', 'الصناعية': 'Industrial', 'العاصمة': 'Capital',
}

# ---- personal and historical names (conventional transliteration)
NAMES = {
 'محمد': 'Mohammed', 'احمد': 'Ahmed', 'علي': 'Ali', 'عمر': 'Omar', 'عثمان': 'Othman', 'ابوبكر': 'Abu Bakr', 'بكر': 'Bakr', 'الصديق': 'Al-Siddiq', 'الفاروق': 'Al-Farouq',
 'عبدالله': 'Abdullah', 'عبدالعزيز': 'Abdulaziz', 'عبدالرحمن': 'Abdulrahman', 'عبدالملك': 'Abdulmalik', 'عبدالمطلب': 'Abdulmuttalib', 'عبدالوهاب': 'Abdulwahhab',
 'عبدالمحسن': 'Abdulmohsen', 'عبدالكريم': 'Abdulkarim', 'عبدالقادر': 'Abdulqader', 'عبدالرزاق': 'Abdulrazzaq', 'عبدالحميد': 'Abdulhamid', 'عبدالمجيد': 'Abdulmajeed', 'عبداللطيف': 'Abdullatif',
 'عبدالاله': 'Abdulilah', 'عبدالباري': 'Abdulbari', 'عبدالهادي': 'Abdulhadi', 'عبد': 'Abd', 'الله': 'Allah', 'الرحمن': 'Al-Rahman', 'العزيز': 'Al-Aziz', 'المطلب': 'Al-Muttalib',
 'سعد': 'Saad', 'سعيد': 'Saeed', 'زيد': 'Zaid', 'خالد': 'Khalid', 'فهد': 'Fahd', 'فيصل': 'Faisal', 'سلطان': 'Sultan', 'سلمان': 'Salman', 'سعود': 'Saud', 'نايف': 'Nayef',
 'تركي': 'Turki', 'ماجد': 'Majed', 'مساعد': 'Musaed', 'مقرن': 'Muqrin', 'جلوي': 'Jalawi', 'عبدالعزيزية': 'Abdulaziziyah', 'الفيصل': 'Al-Faisal', 'الفهد': 'Al-Fahd',
 'الحسن': 'Al-Hasan', 'الحسين': 'Al-Hussein', 'حسن': 'Hasan', 'حسين': 'Hussein', 'حمزة': 'Hamza', 'العباس': 'Al-Abbas', 'عباس': 'Abbas', 'جعفر': 'Jaafar', 'طالب': 'Talib',
 'ابي': 'Abi', 'ابى': 'Abi', 'ابو': 'Abu', 'ام': 'Umm', 'بن': 'bin', 'ابن': 'Ibn', 'بنت': 'bint', 'ذو': 'Dhu', 'ذات': 'Dhat',
 'عمرو': 'Amr', 'العاص': 'Al-Aas', 'الخطاب': 'Al-Khattab', 'عفان': 'Affan', 'الزبير': 'Al-Zubair', 'طلحة': 'Talha', 'عبيدة': 'Ubaidah', 'الجراح': 'Al-Jarrah',
 'معاذ': 'Muadh', 'جبل': 'Jabal', 'انس': 'Anas', 'مالك': 'Malik', 'كعب': 'Kaab', 'ابي': 'Abi', 'بلال': 'Bilal', 'رباح': 'Rabah', 'صهيب': 'Suhaib', 'الرومي': 'Al-Rumi',
 'سلمة': 'Salamah', 'اسامة': 'Osama', 'زياد': 'Ziyad', 'عمار': 'Ammar', 'ياسر': 'Yasir', 'مصعب': 'Musab', 'عمير': 'Umair', 'حذيفة': 'Hudhaifah', 'اليمان': 'Al-Yaman',
 'خبيب': 'Khubaib', 'عدي': 'Adi', 'حاتم': 'Hatim', 'الطائي': 'Al-Tai', 'عقبة': 'Uqbah', 'عامر': 'Amir', 'نافع': 'Nafi', 'سفيان': 'Sufyan', 'معاوية': 'Muawiyah',
 'يزيد': 'Yazid', 'هشام': 'Hisham', 'الوليد': 'Al-Walid', 'خويلد': 'Khuwailid', 'خديجة': 'Khadijah', 'عائشة': 'Aisha', 'فاطمة': 'Fatimah', 'زينب': 'Zainab', 'رقية': 'Ruqayyah',
 'ام': 'Umm', 'كلثوم': 'Kulthum', 'اسماء': 'Asma', 'صفية': 'Safiyyah', 'حفصة': 'Hafsa', 'ميمونة': 'Maymunah', 'ميمونه': 'Maymunah', 'سمية': 'Sumayyah', 'خولة': 'Khawlah',
 'الخنساء': 'Al-Khansa', 'رفيدة': 'Rufaidah', 'نسيبة': 'Nusaybah', 'امامة': 'Umamah', 'اروى': 'Arwa', 'اروي': 'Arwa', 'رابعة': 'Rabia', 'الانصارية': 'Al-Ansariyah',
 'سودة': 'Sawdah', 'جويرية': 'Juwayriyah', 'مارية': 'Mariyah', 'ليلى': 'Layla', 'عفراء': 'Afra', 'نورة': 'Noura', 'الاميرة': 'Princess', 'هند': 'Hind', 'الزهراء': 'Al-Zahra',
 'البتول': 'Al-Batool', 'مريم': 'Maryam', 'سارة': 'Sarah', 'لبنى': 'Lubna', 'هاجر': 'Hajar', 'حليمة': 'Halimah', 'السعدية': 'Al-Saadiyah', 'الشيماء': 'Al-Shaimaa',
 'حنبل': 'Hanbal', 'الشافعي': 'Al-Shafii', 'حنيفة': 'Hanifah', 'البخاري': 'Al-Bukhari', 'مسلم': 'Muslim', 'الترمذي': 'Al-Tirmidhi', 'النسائي': 'Al-Nasai', 'ماجة': 'Majah',
 'ماجه': 'Majah', 'داود': 'Dawud', 'ابوداوود': 'Abu Dawud', 'البيهقي': 'Al-Bayhaqi', 'النووي': 'Al-Nawawi', 'تيمية': 'Taymiyyah', 'القيم': 'Al-Qayyim', 'كثير': 'Kathir',
 'الغزالي': 'Al-Ghazali', 'الشاطبي': 'Al-Shatibi', 'الاوزاعي': 'Al-Awzai', 'الطبري': 'Al-Tabari', 'القرطبي': 'Al-Qurtubi', 'الصنعاني': 'Al-Sanani', 'البصري': 'Al-Basri',
 'الرازي': 'Al-Razi', 'الفارابي': 'Al-Farabi', 'الخوارزمي': 'Al-Khwarizmi', 'الكندي': 'Al-Kindi', 'الهيثم': 'Al-Haytham', 'خلدون': 'Khaldun', 'سينا': 'Sina', 'رشد': 'Rushd',
 'الجاحظ': 'Al-Jahiz', 'الادريسي': 'Al-Idrisi', 'البيروني': 'Al-Biruni', 'حيان': 'Hayyan', 'جابر': 'Jabir', 'المعتصم': 'Al-Mutasim', 'المامون': 'Al-Mamun', 'المنصور': 'Al-Mansour',
 'الرشيد': 'Al-Rashid', 'هارون': 'Harun', 'الداخل': 'Al-Dakhil', 'الايوبي': 'Al-Ayyubi', 'صلاح': 'Salah', 'الدين': 'Al-Din', 'طارق': 'Tariq', 'زياد': 'Ziyad', 'قتيبة': 'Qutaibah',
 'مسلم': 'Muslim', 'الغافقي': 'Al-Ghafiqi', 'المثنى': 'Al-Muthanna', 'حارثة': 'Harithah', 'القعقاع': 'Al-Qaqaa', 'عكرمة': 'Ikrimah', 'خزيمة': 'Khuzaimah', 'ثابت': 'Thabit',
 'حسان': 'Hassan', 'الارقم': 'Al-Arqam', 'الانصاري': 'Al-Ansari', 'الانصار': 'Al-Ansar', 'المهاجرين': 'Al-Muhajirin', 'الخدري': 'Al-Khudri', 'الاشعري': 'Al-Ashari', 'الغفاري': 'Al-Ghifari',
 'الغفارية': 'Al-Ghifariyah', 'ذر': 'Dharr', 'الدرداء': 'Al-Darda', 'هريرة': 'Hurairah', 'موسى': 'Musa', 'موسي': 'Musa', 'عيسى': 'Isa', 'ابراهيم': 'Ibrahim', 'اسماعيل': 'Ismail',
 'يوسف': 'Yusuf', 'يحيى': 'Yahya', 'يحيي': 'Yahya', 'سليمان': 'Sulaiman', 'ايوب': 'Ayyub', 'يونس': 'Yunus', 'نوح': 'Nuh', 'هود': 'Hud', 'صالح': 'Saleh', 'شعيب': 'Shuaib',
 'اسيد': 'Usaid', 'حضير': 'Hudair', 'عبادة': 'Ubadah', 'الصامت': 'Al-Samit', 'عوف': 'Awf', 'الحارث': 'Al-Harith', 'عكاشة': 'Ukashah', 'محصن': 'Mihsan', 'ضرار': 'Dirar',
 'الازور': 'Al-Azwar', 'المنذر': 'Al-Mundhir', 'العوام': 'Al-Awwam', 'نوفل': 'Nawfal', 'خارجة': 'Kharijah', 'المقداد': 'Al-Miqdad', 'الاسود': 'Al-Aswad', 'عروة': 'Urwah',
 'شرحبيل': 'Shurahbil', 'حسنة': 'Hasanah', 'البراء': 'Al-Baraa', 'عازب': 'Azib', 'جبير': 'Jubair', 'مطعم': 'Mutim', 'سراقة': 'Suraqah', 'مالك': 'Malik', 'الطفيل': 'Al-Tufail',
 'عمرو': 'Amr', 'العلاء': 'Al-Alaa', 'الحضرمي': 'Al-Hadrami', 'سهل': 'Sahl', 'سهيل': 'Suhail', 'تميم': 'Tamim', 'الداري': 'Al-Dari', 'سلمان': 'Salman', 'الفارسي': 'Al-Farsi',
 'النعمان': 'Al-Numan', 'بشير': 'Bashir', 'بشر': 'Bishr', 'مسعود': 'Masoud', 'الربيع': 'Al-Rabi', 'رواحة': 'Rawahah', 'رواحه': 'Rawahah', 'حنظلة': 'Hanzalah', 'الثقفي': 'Al-Thaqafi',
 'قيس': 'Qais', 'سعد': 'Saad', 'وقاص': 'Waqqas', 'قاص': 'Qas', 'اوس': 'Aws', 'الاوس': 'Al-Aws', 'الخزرج': 'Al-Khazraj', 'عبيد': 'Ubaid', 'سنان': 'Sinan', 'صفوان': 'Safwan',
 'ربيعة': 'Rabiah', 'هاشم': 'Hashim', 'المغيرة': 'Al-Mughirah', 'شعبة': 'Shubah', 'عميرة': 'Umairah', 'ربعي': 'Ribi', 'عامر': 'Amir', 'العاص': 'Al-Aas', 'مروان': 'Marwan',
 'امية': 'Umayyah', 'عتاب': 'Attab', 'اسيد': 'Usaid', 'الطفيل': 'Al-Tufail', 'عقيل': 'Aqil', 'عطاء': 'Ataa', 'سيرين': 'Sirin', 'الحكم': 'Al-Hakam', 'قدامة': 'Qudamah',
 'مظعون': 'Madhoun', 'معن': 'Maan', 'زائدة': 'Zaidah', 'المسيب': 'Al-Musayyab', 'الحباب': 'Al-Hubab', 'المنذر': 'Al-Mundhir', 'جالوت': 'Goliath', 'داوود': 'Dawud',
 'النجاشي': 'Al-Najashi', 'نصير': 'Nusair', 'زيدون': 'Zaidun', 'الخليل': 'Al-Khalil', 'سيف': 'Saif', 'عتبة': 'Utbah', 'غزوان': 'Ghazwan', 'نعيم': 'Nuaim', 'عمران': 'Imran',
 'حصين': 'Husain', 'ابان': 'Aban', 'المظفر': 'Al-Muzaffar', 'الفضل': 'Al-Fadl', 'حمد': 'Hamad', 'حماد': 'Hammad', 'يعقوب': 'Yaqub', 'باز': 'Baz', 'عثيمين': 'Uthaymin',
 'الشيخ': 'Sheikh', 'الامام': 'Imam', 'الامير': 'Prince', 'الملك': 'King', 'الملكة': 'Queen', 'خادم': 'Custodian', 'الحرمين': 'Two Holy Mosques', 'المؤسس': 'the Founder',
 'المصطفى': 'Al-Mustafa', 'ابوموسى': 'Abu Musa', 'ابوعبيدة': 'Abu Ubaidah', 'ابوذر': 'Abu Dharr', 'ابوالدرداء': 'Abu Al-Darda', 'مؤتة': 'Mutah', 'مؤته': 'Mutah', 'المؤمنين': 'the Believers', 'امير': 'Prince', 'شيخ': 'Sheikh',
}

# ---- nouns, adjectives and team nicknames (translated)
WORDS = {
 'فريق': 'Team', 'الفريق': 'Team', 'منتخب': 'Squad', 'نادي': 'Club', 'دوري': 'League', 'كرة': 'Football', 'القدم': 'Football', 'الكرة': 'Football',
 'ابطال': 'Champions', 'الابطال': 'Champions', 'بطل': 'Champion', 'بطلات': 'Champions', 'البطلات': 'Champions', 'نجوم': 'Stars', 'النجوم': 'Stars', 'نجم': 'Star', 'نجمة': 'Star', 'النجمة': 'Star', 'نجمات': 'Stars', 'النجمات': 'Stars',
 'صقور': 'Falcons', 'الصقور': 'Falcons', 'صقر': 'Falcon', 'اشبال': 'Cubs', 'الاشبال': 'Cubs', 'شبل': 'Cub', 'فرسان': 'Knights', 'الفرسان': 'Knights', 'فارس': 'Knight', 'فارسات': 'Knights', 'الفارسات': 'Knights',
 'براعم': 'Buds', 'البراعم': 'Buds', 'نخبة': 'Elite', 'النخبة': 'Elite', 'نخبه': 'Elite', 'النخبه': 'Elite', 'اسود': 'Lions', 'الاسود': 'Lions', 'اسد': 'Lion', 'نمور': 'Tigers', 'النمور': 'Tigers',
 'نسور': 'Eagles', 'النسور': 'Eagles', 'فهود': 'Cheetahs', 'الفهود': 'Cheetahs', 'ذئاب': 'Wolves', 'الذئاب': 'Wolves', 'فراشات': 'Butterflies', 'الفراشات': 'Butterflies', 'زهور': 'Flowers', 'الزهور': 'Flowers', 'زهرات': 'Blossoms', 'الزهرات': 'Blossoms',
 'شباب': 'Youth', 'الشباب': 'Youth', 'ناشئين': 'Juniors', 'الناشئين': 'Juniors', 'صغار': 'Young Ones', 'الصغار': 'Young Ones', 'فتيات': 'Girls', 'البنات': 'Girls', 'بنات': 'Girls', 'البنين': 'Boys', 'بنين': 'Boys',
 'اميرات': 'Princesses', 'الاميرات': 'Princesses', 'ملكات': 'Queens', 'الملكات': 'Queens', 'ملوك': 'Kings', 'الملوك': 'Kings', 'زعيم': 'Leader', 'الزعيم': 'Al-Zaeem', 'عميد': 'Dean', 'العميد': 'Al-Ameed',
 'رواد': 'Pioneers', 'الرواد': 'Pioneers', 'رائدات': 'Pioneers', 'اجيال': 'Generations', 'الاجيال': 'Generations', 'جيل': 'Generation', 'الجيل': 'Generation', 'ابناء': 'Sons', 'الابناء': 'Sons', 'انجال': 'Sons', 'الانجال': 'Sons',
 'اساطير': 'Legends', 'الاساطير': 'Legends', 'اسطورة': 'Legend', 'الاسطورة': 'Legend', 'مواهب': 'Talents', 'المواهب': 'Talents', 'الموهوبين': 'the Gifted', 'الموهوبات': 'the Gifted', 'مبدعين': 'Creatives', 'المبدعين': 'Creatives', 'مبدعات': 'Creatives', 'المبدعات': 'Creatives',
 'المتميزات': 'Distinguished', 'المتميزة': 'Distinguished', 'متميزات': 'Distinguished', 'التميز': 'Excellence', 'تميز': 'Excellence', 'التفوق': 'Excellence', 'الابداع': 'Creativity', 'ابداع': 'Creativity',
 'المجد': 'Glory', 'مجد': 'Glory', 'امجاد': 'Glories', 'الامجاد': 'Glories', 'العز': 'Pride', 'عز': 'Pride', 'فخر': 'Pride', 'الفخر': 'Pride', 'العزم': 'Resolve', 'العزيمة': 'Determination', 'همة': 'Ambition', 'الهمة': 'Ambition', 'همه': 'Ambition', 'الهمه': 'Ambition',
 'التحدي': 'Challenge', 'تحدي': 'Challenge', 'القمة': 'Summit', 'قمة': 'Summit', 'القمه': 'Summit', 'قمم': 'Summits', 'القمم': 'Summits', 'المستقبل': 'Future', 'مستقبل': 'Future', 'الغد': 'Tomorrow',
 'الامل': 'Hope', 'امل': 'Hope', 'الوعد': 'Promise', 'وعد': 'Promise', 'النصر': 'Victory', 'نصر': 'Victory', 'الفوز': 'Victory', 'الفتح': 'Conquest', 'الهلال': 'Crescent', 'هلال': 'Crescent', 'الاتحاد': 'Union', 'اتحاد': 'Union',
 'التعاون': 'Cooperation', 'تعاون': 'Cooperation', 'الوحدة': 'Unity', 'الاخاء': 'Brotherhood', 'التضامن': 'Solidarity', 'تكافل': 'Solidarity', 'الوطن': 'Homeland', 'وطن': 'Homeland', 'الوطني': 'National', 'الوطنية': 'National',
 'العلم': 'Knowledge', 'العلوم': 'Sciences', 'المعرفة': 'Knowledge', 'المعرفه': 'Knowledge', 'الحكمة': 'Wisdom', 'الفكر': 'Thought', 'الثقافة': 'Culture', 'الهداية': 'Guidance', 'الهدى': 'Guidance', 'الهدي': 'Guidance',
 'الايمان': 'Faith', 'الاسلام': 'Islam', 'الاسلامية': 'Islamic', 'التوحيد': 'Monotheism', 'الاحسان': 'Benevolence', 'التقوى': 'Piety', 'الفضيلة': 'Virtue', 'القيم': 'Values', 'الكرامة': 'Dignity', 'الشرف': 'Honour',
 'السلام': 'Peace', 'النور': 'Light', 'نور': 'Light', 'انوار': 'Lights', 'الانوار': 'Lights', 'اضواء': 'Lights', 'منار': 'Beacon', 'المنار': 'Beacon', 'منارة': 'Beacon', 'منارات': 'Beacons', 'المنارات': 'Beacons', 'نبراس': 'Lantern',
 'الشروق': 'Sunrise', 'شروق': 'Sunrise', 'الفجر': 'Dawn', 'فجر': 'Dawn', 'شمس': 'Sun', 'الشمس': 'Sun', 'سماء': 'Sky', 'سما': 'Sky', 'السماء': 'Sky', 'الافق': 'Horizon', 'افاق': 'Horizons', 'الافاق': 'Horizons',
 'شعلة': 'Torch', 'الشعلة': 'Torch', 'الشعله': 'Torch', 'شعاع': 'Ray', 'وهج': 'Glow', 'الوهج': 'Glow', 'الشهاب': 'Meteor', 'البرق': 'Lightning', 'برق': 'Lightning', 'الرعد': 'Thunder', 'رعد': 'Thunder', 'عاصفة': 'Storm', 'العاصفة': 'Storm',
 'الاعصار': 'Hurricane', 'اعصار': 'Hurricane', 'الموج': 'Waves', 'البحر': 'Sea', 'البحرية': 'Marine', 'الشاطئ': 'Beach', 'النخيل': 'Palms', 'الورد': 'Roses', 'الوردية': 'Pink', 'الياسمين': 'Jasmine', 'النرجس': 'Narcissus',
 'الرياحين': 'Basil', 'السنابل': 'Ears of Wheat', 'سنابل': 'Ears of Wheat', 'الربيع': 'Spring', 'سدرة': 'Lote Tree', 'الماس': 'Diamond', 'الالماس': 'Diamond', 'الذهب': 'Gold', 'الذهبي': 'Golden', 'الذهبية': 'Golden',
 'الجوهرة': 'Jewel', 'اللؤلؤ': 'Pearls', 'الازرق': 'Blue', 'الاخضر': 'Green', 'الحمراء': 'Red', 'الابيض': 'White', 'الاسود': 'Black',
 'القوة': 'Power', 'قوة': 'Power', 'القوه': 'Power', 'العاصفة': 'Storm', 'الصاعقة': 'Thunderbolt', 'الحزم': 'Resolve', 'حزم': 'Resolve', 'الطموح': 'Ambition', 'طموح': 'Ambition', 'المعالي': 'Heights', 'السمو': 'Highness', 'سمو': 'Highness',
 'الريادة': 'Leadership', 'الصدارة': 'Lead', 'الطليعة': 'Vanguard', 'طلائع': 'Vanguard', 'الطلائع': 'Vanguard', 'الاوائل': 'Top Achievers', 'اوائل': 'Top Achievers', 'العرين': 'Den', 'الميدان': 'Field', 'الكون': 'Universe',
 'النجاح': 'Success', 'الفلاح': 'Success', 'التقدم': 'Progress', 'النهضة': 'Renaissance', 'التطوير': 'Development', 'التجديد': 'Renewal', 'الحديثة': 'Modern', 'الجديد': 'New', 'الحضارة': 'Civilisation', 'الريادي': 'Pioneering',
 'العطاء': 'Giving', 'الخير': 'Goodness', 'الوفاء': 'Loyalty', 'الكوثر': 'Al-Kawthar', 'الفرقان': 'Al-Furqan', 'فرقان': 'Furqan', 'البيان': 'Al-Bayan', 'بيان': 'Bayan', 'الرؤية': 'Vision', 'رؤية': 'Vision', 'الهدف': 'Goal',
 'الكفاح': 'Struggle', 'الجهاد': 'Struggle', 'الشهداء': 'the Martyrs', 'الاحلام': 'Dreams', 'احلام': 'Dreams', 'السعادة': 'Happiness', 'المرح': 'Joy', 'البشرى': 'Good News', 'البشائر': 'Good Tidings', 'بشائر': 'Good Tidings',
 'الشعب': 'People', 'العرب': 'Arabs', 'قريش': 'Quraysh', 'تربية': 'Education', 'التربية': 'Education', 'التعليم': 'Education', 'التعلم': 'Learning', 'التعليمي': 'Educational', 'التعليمية': 'Educational', 'التربوي': 'Educational',
 'الحنان': 'Tenderness', 'الدعوة': 'Dawah', 'الذكر': 'Remembrance', 'الراي': 'Opinion', 'الاخلاص': 'Sincerity', 'الصفا': 'Al-Safa', 'المروة': 'Al-Marwah', 'زمزم': 'Zamzam', 'الهجرة': 'Hijrah', 'السيرة': 'Seerah',
 'الحسنة': 'Good', 'العصر': 'Era', 'العصرية': 'Modern', 'العصريه': 'Modern', 'العصري': 'Modern', 'عصرية': 'Modern', 'الراقي': 'Refined', 'المتقدمة': 'Advanced', 'المتقدم': 'Advanced', 'الابتكار': 'Innovation', 'الابتكارية': 'Innovative',
 'المنهل': 'Spring', 'المناهل': 'Springs', 'مناهل': 'Springs', 'نبع': 'Spring', 'المورد': 'Source', 'الواحة': 'Oasis', 'واحة': 'Oasis', 'الفيض': 'Abundance', 'المنح': 'Grants', 'النافع': 'Beneficial', 'النفيس': 'Precious',
 'المكتشف': 'Explorer', 'الوسام': 'Medal', 'وسام': 'Medal', 'درع': 'Shield', 'الدرع': 'Shield', 'سهم': 'Arrow', 'السهم': 'Arrow', 'سهما': 'Arrow', 'الجناح': 'Wing', 'الصواري': 'Masts', 'الرياضية': 'Sports', 'الرياضي': 'Sports',
 'شموخ': 'Pride', 'الشموخ': 'Pride', 'اثراء': 'Ithra', 'رند': 'Rand', 'دنيا': 'Dunya', 'رحاب': 'Rehab', 'هوية': 'Identity', 'اتقان': 'Mastery', 'الاتقان': 'Mastery', 'المنهج': 'Curriculum', 'المعارف': 'Al-Maarif',
 'الاحمر': 'Red', 'الرماية': 'Archery', 'الصمود': 'Steadfastness', 'الثبات': 'Firmness', 'الامان': 'Safety', 'الحرية': 'Freedom', 'الجزيرة': 'Peninsula', 'الخليج': 'Gulf', 'الاقليم': 'Region',
 'البرنامج': 'Programme', 'برنامج': 'Programme', 'البرامج': 'Programmes', 'مسارات': 'Pathways', 'المسارات': 'Pathways', 'مسار': 'Pathway', 'المسار': 'Pathway', 'المرحلة': 'Stage', 'فرع': 'Branch', 'القسم': 'Section',
 'العربي': 'Arabic', 'الانجليزي': 'English', 'الدولي': 'International', 'الدولية': 'International', 'دولي': 'International', 'عالمي': 'International', 'العالمي': 'International', 'امريكي': 'American', 'الامريكي': 'American', 'البريطانية': 'British',
 'الحي': 'District', 'حي': 'District', 'محافظة': 'Governorate', 'المحافظة': 'Governorate', 'شركة': 'Company', 'الشركة': 'Company', 'رقم': 'No.', 'ملحقة': 'Annex', 'الملحقة': 'Annex', 'ملحق': 'Annex', 'احتياط': 'Reserve', 'اساسي': 'First Team', 'الاساسي': 'First Team',
 'صف': 'Grade', 'الصف': 'Grade', 'فصل': 'Class', 'فصول': 'Classes', 'صفوف': 'Grades', 'الصفوف': 'Grades', 'فئة': 'Category', 'دبلوم': 'Diploma', 'اللغة': 'Language', 'قادة': 'Leaders', 'الملعب': 'Pitch', 'الملاعب': 'Pitches',
 'المكية': 'Makki', 'الحجازي': 'Hejazi', 'النجدي': 'Najdi', 'العسيري': 'Asiri', 'الوسطى': 'Central', 'الاوسط': 'Middle', 'العليا': 'Upper', 'عليا': 'Upper', 'الاسفل': 'Lower',
 'الكبير': 'Big', 'الصغير': 'Little', 'الجنوب': 'South', 'الشمال': 'North', 'الخاصة': 'Private', 'الاهلي': 'Al-Ahli', 'الملكي': 'Royal', 'الملكية': 'Royal', 'الحكومية': 'Public',
 'الاول': '1st', 'الاولى': '1st', 'الثاني': '2nd', 'الثانية': '2nd', 'الثالث': '3rd', 'الثالثة': '3rd', 'الرابع': '4th', 'الرابعة': '4th', 'الخامس': '5th', 'السادس': '6th',
 'ديوان': 'Diwan', 'باب': 'Gate', 'دار': 'Dar', 'رياح': 'Winds', 'نبض': 'Pulse', 'روح': 'Spirit', 'قلب': 'Heart', 'عين': 'Eye', 'الثريا': 'Pleiades', 'الهلالي': 'Hilali', 'الفهود': 'Cheetahs',
}

ALL = {}
for d in (WORDS, NAMES, PLACES):  # later wins: places > names > words
    ALL.update(d)

# ---- generic words translated even inside school and venue names
GENERIC = {
 'فرع': 'Branch', 'الفرع': 'Branch', 'ملحقة': 'Annex', 'الملحقة': 'Annex', 'ملحقه': 'Annex', 'الملحقه': 'Annex', 'ملحق': 'Annex', 'حي': 'District', 'الحي': 'District',
 'شركة': 'Company', 'دبلوم': 'Diploma', 'كلية': 'College', 'مدينة': 'City', 'المدينة': 'City', 'عام': 'General', 'اطفال': 'Children', 'الاطفال': 'Children', 'محافظة': 'Governorate', 'المحافظة': 'Governorate',
 'المنطقة': 'Region', 'منطقة': 'Region', 'المرحلة': 'Stage', 'مرحلة': 'Stage', 'البرنامج': 'Programme', 'برنامج': 'Programme', 'البرامج': 'Programmes', 'فصول': 'Classes', 'الفصول': 'Classes', 'صفوف': 'Classes', 'الصفوف': 'Classes',
 'دمج': 'Inclusion', 'الحاق': 'Attached', 'ثنائي': 'Bilingual', 'ثنائية': 'Bilingual', 'امريكي': 'American', 'الامريكي': 'American', 'الامريكية': 'American', 'البريطانية': 'British', 'الاجنبية': 'Foreign',
 'دولي': 'International', 'البنين': 'Boys', 'البنات': 'Girls', 'بنين': 'Boys', 'بنات': 'Girls', 'للبنين': 'for Boys', 'للبنات': 'for Girls', 'فريق': 'Team', 'الفريق': 'Team', 'نادي': 'Club', 'النادي': 'Club',
 'الجامعة': 'University', 'جامعة': 'University', 'البلدية': 'Municipality', 'اسكان': 'Housing', 'الدفاع': 'Defence', 'الجوي': 'Air', 'الحرس': 'National Guard', 'المعسكر': 'Camp', 'مصنع': 'Factory', 'الاسمنت': 'Cement',
 'حديقة': 'Park', 'الكورنيش': 'Corniche', 'شارع': 'Street', 'بيت': 'House', 'بوابة': 'Gate', 'مركز': 'Centre', 'السعودي': 'Saudi', 'السعودية': 'Saudi', 'التقنية': 'Technical', 'التطبيقية': 'Applied',
 'العلوم': 'Sciences', 'علوم': 'Sciences', 'اللغة': 'Language', 'اللغه': 'Language', 'رقم': 'No.', 'تعليم': 'Education', 'لتعليم': 'for Education', 'الشرعية': 'Sharia', 'الفنون': 'Arts', 'الرياضية': 'Sports', 'الرياضي': 'Sports',
 'الجديدة': 'New', 'الجديد': 'New', 'القديمة': 'Old', 'الصغير': 'Small', 'الكبير': 'Big', 'كبير': 'Big', 'السفلى': 'Lower', 'العليا': 'Upper', 'العلمي': 'Scientific', 'العلمية': 'Scientific', 'التعليمي': 'Educational',
 'التعليمية': 'Educational', 'التربوي': 'Educational', 'الموهوبين': 'Gifted', 'الموهوبات': 'Gifted', 'للموهوبين': 'for the Gifted', 'المتميزة': 'Distinguished', 'المميزة': 'Distinguished', 'الكشفي': 'Scouts',
 'مستودع': 'Warehouse', 'استاد': 'Stadium', 'الاستاد': 'Stadium', 'ميدان': 'Field', 'الميدان': 'Field',
}

# ---- conventional romanisation of words used as school or venue names
TRANSLIT = {}
for _line in '''
التربية=Al-Tarbiyah|تربية=Tarbiyah|مسارات=Masarat|المسارات=Al-Masarat|مسار=Masar|المسار=Al-Masar|الابناء=Al-Abnaa|ابناء=Abnaa|الخميس=Al-Khamis|بني=Bani|الابداع=Al-Ibdaa|ابداع=Ibdaa
الرواد=Al-Ruwad|رواد=Ruwad|اجيال=Ajyal|الاجيال=Al-Ajyal|المعرفة=Al-Marifah|عاصم=Asim|التعليم=Al-Taleem|العلم=Al-Ilm|الفرسان=Al-Fursan|فرسان=Fursan|المتقدمة=Al-Mutaqaddimah
طلائع=Talaea|منارات=Manarat|المنارات=Al-Manarat|الغد=Al-Ghad|الفكر=Al-Fikr|النخبة=Al-Nukhbah|نخبة=Nukhbah|الجزيرة=Al-Jazirah|الحديثة=Al-Hadithah|الحصان=Al-Hisan|المجد=Al-Majd|مجد=Majd
حكيم=Hakim|الانجال=Al-Anjal|انجال=Anjal|منار=Manar|المنار=Al-Manar|السلام=Al-Salam|سلام=Salam|الجيل=Al-Jeel|جيل=Jeel|الفلاح=Al-Falah|نور=Noor|النور=Al-Noor|البيان=Al-Bayan|بيان=Bayan
المستقبل=Al-Mustaqbal|البحر=Al-Bahr|الشهداء=Al-Shuhadaa|المواهب=Al-Mawahib|مواهب=Mawahib|التعاون=Al-Taawun|المعالي=Al-Maali|براعم=Baraem|البراعم=Al-Baraem|حرمة=Harmah|الكفاح=Al-Kifah|اتقان=Itqan
الوطن=Al-Watan|الايمان=Al-Iman|التعلم=Al-Taallum|التميز=Al-Tamayyuz|الذكر=Al-Dhikr|عالم=Alam|وعد=Waad|الوعد=Al-Waad|حزم=Hazm|الاسلام=Al-Islam|النجاح=Al-Najah|حزام=Hizam|صقر=Saqr|عين=Ain
الخليج=Al-Khaleej|الحكمة=Al-Hikmah|عليا=Ulya|احة=Ahah|الاوائل=Al-Awael|اوائل=Awael|العصرية=Al-Asriyah|التقدم=Al-Taqaddum|الفرقان=Al-Furqan|الفضيلة=Al-Fadilah|الكون=Al-Kawn|المنهل=Al-Manhal
سبت=Sabt|سماء=Samaa|سما=Sama|قريش=Quraish|منارة=Manarah|اراء=Araa|نجوم=Nujoom|النجوم=Al-Nujoom|الثقافة=Al-Thaqafah|الاحسان=Al-Ihsan|الظفير=Al-Dhafeer|اسناد=Isnad|الحضارة=Al-Hadarah|البشرى=Al-Bushra
الاسلامية=Al-Islamiyah|الزهور=Al-Zuhoor|الطموح=Al-Tumooh|العصر=Al-Asr|المنهج=Al-Manhaj|النهضة=Al-Nahdah|القاسم=Al-Qasim|الفكرية=Al-Fikriyah|الصالحين=Al-Salihin|المبدعين=Al-Mubdieen|فقيه=Faqih
المكتشف=Al-Muktashif|نبراس=Nebras|الحنان=Al-Hanan|العبدالوهاب=Al-Abdulwahhab|سنابل=Sanabel|الريادة=Al-Riyadah|الابتكار=Al-Ibtikar|رحاب=Rehab|امنة=Aminah|اضواء=Adwaa|الهداية=Al-Hidayah
المونسية=Al-Munsiyah|الاثير=Al-Atheer|البحرية=Al-Bahriyah|الوطني=Al-Watani|الشاطئ=Al-Shatee|البشائر=Al-Bashaer|التجديد=Al-Tajdeed|التفوق=Al-Tafawwuq|الحمراء=Al-Hamra|النرجس=Al-Narjis
الرياحين=Al-Rayaheen|الشروق=Al-Shurooq|شروق=Shurooq|العز=Al-Izz|عبدالسلام=Abdulsalam|المكية=Al-Makkiyah|عياض=Iyad|المعارف=Al-Maarif|النصر=Al-Nasr|ثعلبة=Thaalabah|رؤية=Ruya|الراي=Al-Rai
الهدى=Al-Huda|ساحل=Sahil|سكينة=Sukainah|شراف=Sharaf|الصدر=Al-Sadr|شيبة=Shaibah|عبيدالله=Ubaidullah|النجود=Al-Nujood|علو=Uluw|الخير=Al-Khair|مسلمة=Maslamah|نبع=Nabaa|اضم=Idam
الامجاد=Al-Amjad|الشعبة=Al-Shubah|المظيلف=Al-Mudhailif|الاخاء=Al-Ikhaa|البجادية=Al-Bijadiyah|الكوثر=Al-Kawthar|المهلب=Al-Muhallab|صفرة=Sufrah|رند=Rand|افاق=Afaq|الافاق=Al-Afaq|الشافي=Al-Shafi
جميلة=Jamilah|جنى=Jana|سار=Sar|اطياب=Atyab|الاسلمية=Al-Aslamiyah|الذهبي=Al-Dhahabi|فصيل=Fusail|النفيس=Al-Nafees|فراس=Firas|الحمداني=Al-Hamdani|التحدي=Al-Tahaddi|بثلوث=Bithlouth|المدني=Al-Madani
الابتكارية=Al-Ibtikariyah|الساهك=Al-Sahik|البسام=Al-Bassam|التضامن=Al-Tadamun|التهذيب=Al-Tahdheeb|الجش=Al-Jish|الحمران=Al-Hamran|الحميد=Al-Hamid|الفويلق=Al-Fuwailiq|المربع=Al-Murabba|الرفق=Al-Rifq
السلامة=Al-Salamah|السمو=Al-Sumuw|العدوية=Al-Adawiyah|العرب=Al-Arab|العصداء=Al-Asdaa|النافع=Al-Nafie|العيساوية=Al-Isawiyah|الفيض=Al-Faidh|القمة=Al-Qimmah|المروة=Al-Marwah|المريبي=Al-Muraibi
المشاعل=Al-Mashael|المصنعة=Al-Masnaah|مجامد=Majamid|الواديين=Al-Wadiyain|المنح=Al-Minah|النايفية=Al-Nayifiyah|النقيع=Al-Naqee|الواسط=Al-Wasit|الوقف=Al-Waqf|الشعراء=Al-Shuaraa|براس=Bras
تنورة=Tanourah|العطف=Al-Atf|تلال=Tilal|تمرة=Tamrah|وهب=Wahb|محيش=Muhaish|خيران=Khairan|دلتا=Delta|ديوان=Diwan|رافع=Rafie|الحياة=Al-Hayat|زين=Zain|العابدين=Al-Abideen|سلم=Salam|سمرة=Samurah
سمو=Sumuw|سهما=Sahma|شداد=Shaddad|خليفة=Khalifah|الكلبي=Al-Kalbi|شعاع=Shuaa|شمس=Shams|بلومة=Blumah|عمارة=Imarah|عمرة=Amrah|الجموح=Al-Jamouh|الزناد=Al-Zinad|غسلة=Ghaslah|قادة=Qadah
قرن=Qarn|مزعل=Mizal|مناهل=Manahil|هجر=Hajar|الاحنف=Al-Ahnaf|الافق=Al-Ufuq|العلاية=Al-Alayah|الواحدة=Al-Wahidah|بندر=Bandar|الامين=Al-Amin|الشواق=Al-Shuwaq|المبارك=Al-Mubarak|العدل=Al-Adl
الفتح=Al-Fath|المورد=Al-Mawrid|الوسقة=Al-Wasqah|التوحد=Al-Tawahhud|الصفا=Al-Safa|جلمودة=Jalmudah|رضوى=Radwa|زهرة=Zahrah|زمعة=Zamaah|صفوة=Safwah|الصفوة=Al-Safwah|الهاشمية=Al-Hashimiyah
ايمن=Ayman|عياش=Ayyash|الدار=Al-Dar|الشورى=Al-Shura|التيمي=Al-Taimi|السبيل=Al-Sabeel|انوار=Anwar|الملقا=Al-Malqa|نكون=Nakun|خلف=Khalaf|الزرقاء=Al-Zarqaa|اميمة=Umaimah|النعيم=Al-Naeem
اويس=Uwais|القرني=Al-Qarni|حجي=Hujji|ربوة=Rabwah|صدى=Sada|علماء=Ulamaa|فخر=Fakhr|مزاحم=Muzahim|اسية=Asiyah|حارث=Harith|دحمان=Dahman|يعلا=Yala|حنيش=Hunaish|ابوهريرة=Abu Hurairah
القوارير=Al-Qawarir|عميس=Umais|الحضير=Al-Hudair|اشيقر=Ushaiqir|اسحاق=Ishaq|الرومان=Al-Ruman|الحكيم=Al-Hakim|اثراء=Ithraa|البيطار=Al-Baitar|الحاجب=Al-Hajib|الخطيب=Al-Khatib|المهدية=Al-Mahdiyah
سرحان=Sarhan|الالماس=Al-Almas|الحيلة=Al-Hailah|الغربي=Al-Gharbi|الالهام=Al-Ilham|المنظر=Al-Manzar|الاسامر=Al-Asamir|البديع=Al-Badee|الزاهر=Al-Zahir|التطوير=Al-Tatweer|الثراء=Al-Tharaa
الثمامية=Al-Thumamiyah|الجناح=Al-Janah|الحرف=Al-Harf|الحروف=Al-Huroof|الراكه=Al-Rakah|الحفير=Al-Hufair|الخرماء=Al-Kharmaa|الفراهيدي=Al-Farahidi|الرافعي=Al-Rafie|معوذ=Muawwidh|الرديغة=Al-Rudaighah
الاخضر=Al-Akhdar|الرمادة=Al-Ramadah|الرميلة=Al-Rumailah|المنصورة=Al-Mansourah|الروغ=Al-Rawgh|الرويضة=Al-Ruwaidah|السليمي=Al-Sulaimi|الشرافا=Al-Sharafa|الشرجة=Al-Sharjah|الشرف=Al-Sharaf
الاوسط=Al-Awsat|الشعب=Al-Shaab|الشفاء=Al-Shifaa|الصانع=Al-Sanie|الطلقية=Al-Talqiyah|العقيدة=Al-Aqidah|العمارة=Al-Imarah|العمرية=Al-Umariyah|العناية=Al-Inayah|الغبشة=Al-Ghabshah|الفائجة=Al-Faijah
الشرائع=Al-Sharaea|الفضيل=Al-Fudail|القحمان=Al-Qahman|الكرامة=Al-Karamah|روام=Rawam|الندوة=Al-Nadwah|المجيرمة=Al-Mujairimah|المدراء=Al-Mudaraa|المزاوي=Al-Mazawi|المضفاة=Al-Mudfah|المطلا=Al-Mutla
المفارجة=Al-Mafarijah|المفجر=Al-Mufjir|المناهل=Al-Manahil|ساوى=Sawa|النوار=Al-Nawwar|الجنابين=Al-Janabain|الوزير=Al-Wazeer|اليقين=Al-Yaqeen|باب=Bab|باشوت=Bashout|بلاط=Balat|النقرة=Al-Nuqrah
بناوان=Banawan|سليم=Saleem|جرداء=Jardaa|الطيار=Al-Tayyar|جمانة=Jumanah|الريحان=Al-Raihan|حجلاء=Hajlaa|حلة=Hillah|دينار=Dinar|النطاقين=Al-Nitaqain|رسالة=Risalah|العرين=Al-Areen|زمزم=Zamzam
جندب=Jundub|الخياط=Al-Khayyat|اسلم=Aslam|سيد=Sayyid|الذيبية=Al-Dhibiyah|عاتكة=Atikah|غامد=Ghamid|الفرح=Al-Farah|فجر=Fajr|قمة=Qimmah|القبطية=Al-Qibtiyah|العليان=Al-Olayan|التويجري=Al-Tuwaijri
معالم=Maalim|منابر=Manabir|موسوعة=Mawsuah|نائلة=Nailah|نبهان=Nabhan|هالة=Halah|الشيباني=Al-Shaibani|الكدسة=Al-Kadsah|الجرف=Al-Jurf|معمر=Muammar|الثامرية=Al-Thamiriyah|الجارودية=Al-Jaroudiyah
الخويلدية=Al-Khuwailidiyah|الربيعية=Al-Rubaiyah|الامم=Al-Umam|البحتري=Al-Buhturi|التنعيم=Al-Taneem|العالية=Al-Aliyah|السيل=Al-Sail|الضبيعة=Al-Dubaiah|متعب=Mitab|سيبويه=Sibawayh|القاضي=Al-Qadi
الرفيعة=Al-Rafiah|الواحة=Al-Wahah|النخيل=Al-Nakheel|اياس=Iyas|حفص=Hafs|درة=Durrah|ربوع=Rubu|روضات=Rawdat|سدر=Sidr|الزواهر=Al-Zawahir|الطليعة=Al-Taliah|انيس=Anees|قتادة=Qatadah|زنكي=Zangi
بركة=Barakah|البغدادية=Al-Baghdadiyah|شهاب=Shihab|الاجفر=Al-Ajfar|الثغر=Al-Thaghr|البيضاء=Al-Baidaa|الرمال=Al-Rimal|السيوطي=Al-Suyuti|الشعلة=Al-Shulah|القرين=Al-Qurain|حبيبة=Habibah|حواء=Hawwa
دنيا=Dunya|اكثم=Aktham|ريم=Reem|الابرار=Al-Abrar|الشارقة=Al-Sharjah|الفصحى=Al-Fusha|الوسام=Al-Wisam|الشوكاني=Al-Shawkani|الرتاج=Al-Rittaj|العهد=Al-Ahd|التميمية=Al-Tamimiyah|اعلام=Alam
القيم=Al-Qiyam|الحسن=Al-Hasan|الوعد=Al-Waad|الريان=Al-Rayyan|القدس=Al-Quds|الشمال=Al-Shamal|الجنوب=Al-Janoub|الشرق=Al-Sharq|الغرب=Al-Gharb|الامل=Al-Amal|امل=Amal|النسيم=Al-Naseem|الياسمين=Al-Yasmeen|البيان=Al-Bayan|اليمامة=Al-Yamamah|الهلال=Al-Hilal
الاتحاد=Al-Ittihad|الوحدة=Al-Wahdah|الحزم=Al-Hazm|الفيحاء=Al-Fayhaa|الشباب=Al-Shabab|الاهلي=Al-Ahli|التعاون=Al-Taawun|الرائد=Al-Raed|الفيصلي=Al-Faisaly|الخلود=Al-Kholood|الاخدود=Al-Akhdoud
الاندلس=Al-Andalus|اندلس=Andalus|القادسية=Al-Qadisiyah|حطين=Hittin|اليرموك=Al-Yarmouk|عين=Ain|جالوت=Jalut|الصديق=Al-Siddiq|الكوفي=Al-Kufi|الاقصى=Al-Aqsa|مؤتة=Mutah|القيروان=Al-Qairawan
غرناطة=Gharnatah|قرطبة=Qurtubah|اشبيلية=Ishbiliyah|صقلية=Siqilliyah|طيبة=Taibah|الجوهرة=Al-Jawharah|الحكمة=Al-Hikmah|الوفاء=Al-Wafaa|الرحمة=Al-Rahmah|السعادة=Al-Saadah|الهجرة=Al-Hijrah
الخندق=Al-Khandaq|الحديبية=Al-Hudaibiyah|حنين=Hunain|عكاظ=Ukaz|حراء=Hiraa|جواثا=Jawatha|خوارزم=Khwarizm|القرى=Al-Qura|المجمعة=Al-Majmaah|الرياض=Al-Riyadh|رياض=Riyadh
'''.strip().splitlines():
    for _pair in _line.split('|'):
        if '=' in _pair:
            _a, _e = _pair.split('=', 1)
            TRANSLIT[_a] = _e
