"""All words shown in the app, in English and Urdu. Change the wording here."""

EN = {
    "title": "Pakistan Flood Risk",
    "sub": "A simple 5-day flood check for every district. This is not an official warning.",
    "loading_fail": "The forecast services are not answering right now. Please use the official warnings below.",
    "search": "Search your district or town",
    "search_help": "Click, then start typing a name.",
    "next5": "next 5 days",
    "old": "This information is old ({t}). New data could not be loaded. Do not rely on it. Check the official warnings.",
    # big words on the card
    "card": {"none": "NO DATA", "low": "NO FLOOD ALERT", "snow": "HEAVY SNOW, NOT A FLOOD", "watch": "FLOOD WATCH", "high": "HIGH FLOOD RISK"},
    # short words on the day boxes, map and key
    "short": {"none": "No data", "low": "No alert", "snow": "Snow", "watch": "Watch", "high": "High"},
    "meaning": {"low": "No flood signs expected", "snow": "Heavy snow, but no flood signs. Roads may close",
                "watch": "A flood is possible. Stay alert and check the news",
                "high": "A flood is likely enough to get ready. Follow official advice",
                "none": "Data missing. Check the official warnings"},
    "today": "Today",
    "days": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "mm": "{n} mm", "rain_word": "rain", "snow_word": "snow",
    "when": {0: "today", 1: "tomorrow"},
    "when_day": "on {d}",
    "long_days": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"],
    "say": {
        "none": "We could not get enough data for this district. Please check the official warnings.",
        "low": "No flood signs are expected in the next 5 days.",
        "snow": "Heavy snow is likely {when}. This is not a flood, but roads may close and avalanches are possible. Check the official warnings.",
        "river1": "The river ({river}) may be higher than normal {when}. Stay alert if you live near it.",
        "river2": "The river ({river}) may be unusually high {when}. People near the river should be ready to move.",
        "rain1": "Heavy rain (about {mm} mm) is expected {when}. Water may collect in low areas.",
        "rain2": "Very heavy rain (about {mm} mm) is expected {when}. Low areas and streams may flood.",
        "fell1": "Heavy rain has already fallen (about {mm} mm in 3 days). Water may still be standing in low areas.",
        "fell2": "Heavy rain has already fallen (about {mm} mm in 3 days). Low areas and streams may be flooded.",
        "sum1": "Rain from several days adds up {when} (about {mm} mm in 3 days). Water may collect in low areas.",
        "sum2": "Rain from several days adds up {when} (about {mm} mm in 3 days). Low areas and streams may flood.",
        "model1": "Rain nearby and upstream may add up {when}, so a flood is possible. Stay alert, even if little rain falls where you are.",
        "model2": "Rain nearby and upstream may add up {when}, so a flood is likely enough that you should be ready."},
    "also_snow": "Heavy snow is also likely in higher places. The snow is not counted as flood water.",
    "why": "Why this result?",
    "why_day": "We make three checks. The highest one decides the colour. Day shown: {d}.",
    "chk": {"rain": "Heavy rain", "model": "Flood model (rain nearby and upstream, wet ground, past floods)", "river": "River level"},
    "chk_val": {None: "⚪ not available", 0: "🟢 no flood sign", 1: "🟠 Watch", 2: "🔴 High"},
    "no_river": "⚪ no river point in this district",
    "count": "**{n} of {m}** checks show flood risk.",
    "snow_note": "Snow found: about {mm} mm of water as snow. It is left out of all three checks.",
    "tile_note": "mm = rain expected at the wettest place we check. Snow is shown with ❄️ and is never counted as flood water. "
                 "A day can stay yellow or red after heavy rain, because water takes time to drain.",
    "no_riv": "River level could not be checked for this district.",
    "no_model": "The flood model could not run for this district. The colour uses heavy rain and rivers only.",
    "updated": "Last updated", "pk_time": "Pakistan time",
    "ffd": "Official flood warnings (FFD)", "pmd": "Official weather (PMD)",
    "map": "Map of Pakistan",
    "map_note": "Point at or tap a district to see its result. The black outline is the district you chose.",
    "sat": "Show flood water seen by NASA satellites",
    "sat_help": "Clouds can hide floods, so an empty map does not prove there is no flood.",
    "sat_ok": "NASA picture for the 2 days up to {d}. Clouds can hide floods.",
    "sat_bad": "The NASA satellite picture is not available right now. This does not mean there is no flood.",
    "more": "More about this district",
    "recent": "**Recent rain and snow (NASA):** about {mm} mm of water in the 7 days up to {d}.",
    "recent_bad": "**Recent rain (NASA):** not available right now.",
    "past": "**Past floods:** satellites found flood water in this wider area in {a} of {b} flood events they could see (2007-2018).",
    "past_bad": "**Past floods:** too few clear satellite pictures to say.",
    "right": "How often is it right?",
    "right_1": "We checked it on **{cases} real district floods** from {years}. It had not learned from any of them.",
    "right_2": "It showed Watch or High for **{hit} of {cases}**, using rain only.",
    "right_3": "In ordinary monsoon weeks it also showed Watch or High about **{false} times out of 100**.",
    "right_4": "This check used the rain that really fell. Real forecasts can be wrong.",
    "right_5": "It is weakest for river floods that start outside Pakistan, and for sudden cloudbursts.",
    "right_6": "It does not check for avalanches, landslides, glacier floods or fast snowmelt.",
    "right_bad": "Test results are not available.",
    "source": "Where does this information come from?",
    "src": {"nasa_forecast": "NASA GEOS-FP rain forecast", "open_meteo": "Open-Meteo forecast (rain, snow and temperature)",
            "model": "Flood model trained on satellite flood records (2007-2018)", "river": "GloFAS river flow, from Open-Meteo"},
    "src_note": "If the two rain forecasts differ, the heavy-rain check uses the higher one. No alert does not mean zero risk. "
                "Local flash floods, dam releases and blocked drains can be missed.",
    "borders": "District boundaries: geoBoundaries (2019 map, 126 districts). Newer districts appear inside their older ones. "
               "Boundaries are for display only.",
}

UR = {
    "title": "پاکستان میں سیلاب کا خطرہ",
    "sub": "ہر ضلع کے لیے اگلے 5 دن کی سادہ معلومات۔ یہ سرکاری وارننگ نہیں ہے۔",
    "loading_fail": "اس وقت موسم کی معلومات نہیں مل رہیں۔ براہِ کرم نیچے دی گئی سرکاری وارننگ دیکھیں۔",
    "search": "اپنا ضلع یا شہر تلاش کریں",
    "search_help": "یہاں دبائیں اور نام لکھیں۔ اردو یا انگریزی دونوں میں لکھ سکتے ہیں۔",
    "next5": "اگلے 5 دن",
    "old": "یہ معلومات پرانی ہیں ({t})۔ نئی معلومات نہیں مل سکیں۔ ان پر بھروسہ نہ کریں، سرکاری وارننگ دیکھیں۔",
    "card": {"none": "معلومات نہیں ملیں", "low": "سیلاب کا کوئی الرٹ نہیں", "snow": "شدید برفباری، سیلاب نہیں",
             "watch": "سیلاب ممکن ہے، ہوشیار رہیں", "high": "سیلاب کا زیادہ خطرہ"},
    "short": {"none": "معلومات نہیں", "low": "الرٹ نہیں", "snow": "برفباری", "watch": "ہوشیار", "high": "زیادہ خطرہ"},
    "meaning": {"low": "سیلاب کے آثار نہیں ہیں", "snow": "شدید برفباری ہے، سیلاب کے آثار نہیں۔ سڑکیں بند ہو سکتی ہیں",
                "watch": "سیلاب آ سکتا ہے۔ ہوشیار رہیں اور خبریں دیکھتے رہیں",
                "high": "سیلاب کا خطرہ زیادہ ہے۔ تیاری کریں اور سرکاری ہدایات پر عمل کریں",
                "none": "معلومات نہیں ملیں۔ سرکاری وارننگ دیکھیں"},
    "today": "آج",
    "days": ["پیر", "منگل", "بدھ", "جمعرات", "جمعہ", "ہفتہ", "اتوار"],
    "months": ["جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون", "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"],
    "mm": "{n} ملی میٹر", "rain_word": "بارش", "snow_word": "برف",
    "when": {0: "آج", 1: "آنے والے کل"},
    "when_day": "{d} کو",
    "long_days": ["پیر", "منگل", "بدھ", "جمعرات", "جمعہ", "ہفتہ", "اتوار"],
    "say": {
        "none": "اس ضلع کی پوری معلومات نہیں مل سکیں۔ براہِ کرم سرکاری وارننگ دیکھیں۔",
        "low": "اگلے 5 دنوں میں سیلاب کے آثار نہیں ہیں۔",
        "snow": "{when} شدید برفباری کا امکان ہے۔ یہ سیلاب نہیں ہے، لیکن سڑکیں بند ہو سکتی ہیں اور برفانی تودے گر سکتے ہیں۔ سرکاری وارننگ دیکھیں۔",
        "river1": "{when} دریا ({river}) میں پانی معمول سے زیادہ ہو سکتا ہے۔ دریا کے قریب رہنے والے ہوشیار رہیں۔",
        "river2": "{when} دریا ({river}) میں پانی بہت زیادہ ہو سکتا ہے۔ دریا کے قریب رہنے والے محفوظ جگہ جانے کے لیے تیار رہیں۔",
        "rain1": "{when} تیز بارش کا امکان ہے (تقریباً {mm} ملی میٹر)۔ نشیبی علاقوں میں پانی جمع ہو سکتا ہے۔",
        "rain2": "{when} بہت تیز بارش کا امکان ہے (تقریباً {mm} ملی میٹر)۔ نشیبی علاقوں اور ندی نالوں میں سیلاب آ سکتا ہے۔",
        "fell1": "تیز بارش ہو چکی ہے (3 دنوں میں تقریباً {mm} ملی میٹر)۔ نشیبی علاقوں میں پانی ابھی کھڑا ہو سکتا ہے۔",
        "fell2": "تیز بارش ہو چکی ہے (3 دنوں میں تقریباً {mm} ملی میٹر)۔ نشیبی علاقے اور ندی نالے زیرِ آب ہو سکتے ہیں۔",
        "sum1": "کئی دنوں کی بارش مل کر {when} زیادہ ہو سکتی ہے (3 دنوں میں تقریباً {mm} ملی میٹر)۔ نشیبی علاقوں میں پانی جمع ہو سکتا ہے۔",
        "sum2": "کئی دنوں کی بارش مل کر {when} بہت زیادہ ہو سکتی ہے (3 دنوں میں تقریباً {mm} ملی میٹر)۔ نشیبی علاقوں اور ندی نالوں میں سیلاب آ سکتا ہے۔",
        "model1": "{when} آس پاس اور اوپر کے علاقوں کی بارش کا پانی بڑھ سکتا ہے، اس لیے سیلاب آ سکتا ہے۔ ہوشیار رہیں، چاہے آپ کے ہاں بارش کم ہو۔",
        "model2": "{when} آس پاس اور اوپر کے علاقوں کی بارش کا پانی بہت بڑھ سکتا ہے۔ سیلاب کا خطرہ زیادہ ہے، تیار رہیں۔"},
    "also_snow": "اونچے علاقوں میں شدید برفباری کا بھی امکان ہے۔ برف کو سیلاب کے پانی میں نہیں گنا گیا۔",
    "why": "یہ نتیجہ کیوں؟",
    "why_day": "ہم تین چیزیں دیکھتے ہیں۔ جس میں خطرہ سب سے زیادہ ہو، رنگ اسی کے مطابق ہوتا ہے۔ دن: {d}",
    "chk": {"rain": "تیز بارش", "model": "سیلاب کا ماڈل (آس پاس اور اوپر کی بارش، گیلی زمین، پرانے سیلاب)", "river": "دریا میں پانی"},
    "chk_val": {None: "⚪ معلومات نہیں", 0: "🟢 سیلاب کے آثار نہیں", 1: "🟠 ہوشیار", 2: "🔴 زیادہ خطرہ"},
    "no_river": "⚪ اس ضلع میں دریا کا کوئی مقام نہیں دیکھا جاتا",
    "count": "**{m}** میں سے **{n}** چیزیں سیلاب کا خطرہ دکھا رہی ہیں۔",
    "snow_note": "برف: تقریباً {mm} ملی میٹر پانی کے برابر۔ اسے تینوں میں شامل نہیں کیا گیا۔",
    "tile_note": "ملی میٹر = ضلع کے سب سے زیادہ بارش والے مقام پر متوقع بارش۔ ❄️ کا مطلب برف ہے۔ برف کو سیلاب کا پانی نہیں گنا جاتا۔ "
                 "تیز بارش کے بعد رنگ پیلا یا سرخ رہ سکتا ہے، کیونکہ پانی اترنے میں وقت لگتا ہے۔",
    "no_riv": "اس ضلع کے لیے دریا کی معلومات نہیں مل سکیں۔",
    "no_model": "اس ضلع کے لیے سیلاب کا ماڈل نہیں چل سکا۔ رنگ صرف تیز بارش اور دریا کے مطابق ہے۔",
    "updated": "آخری اپ ڈیٹ", "pk_time": "پاکستانی وقت",
    "ffd": "سیلاب کی سرکاری وارننگ (FFD)", "pmd": "موسم کی سرکاری معلومات (PMD)",
    "map": "پاکستان کا نقشہ",
    "map_note": "کسی ضلع کو دبائیں تو اس کی معلومات نظر آئیں گی۔ کالی لکیر آپ کا چنا ہوا ضلع ہے۔",
    "sat": "ناسا کے سیٹلائٹ سے نظر آنے والا سیلابی پانی دکھائیں",
    "sat_help": "بادل سیلاب کو چھپا سکتے ہیں، اس لیے خالی نقشے کا مطلب یہ نہیں کہ سیلاب نہیں ہے۔",
    "sat_ok": "ناسا کی تصویر، {d} تک کے 2 دن۔ بادل سیلاب کو چھپا سکتے ہیں۔",
    "sat_bad": "ناسا کی تصویر اس وقت نہیں مل رہی۔ اس کا مطلب یہ نہیں کہ سیلاب نہیں ہے۔",
    "more": "اس ضلع کے بارے میں مزید",
    "recent": "**حالیہ بارش اور برف (ناسا):** {d} تک 7 دنوں میں تقریباً {mm} ملی میٹر پانی۔",
    "recent_bad": "**حالیہ بارش (ناسا):** اس وقت معلومات نہیں مل رہیں۔",
    "past": "**پرانے سیلاب:** سیٹلائٹ نے {b} میں سے {a} سیلابوں کے دوران اس بڑے علاقے میں سیلابی پانی دیکھا (2007 سے 2018)۔",
    "past_bad": "**پرانے سیلاب:** صاف سیٹلائٹ تصویریں بہت کم ہیں، اس لیے کچھ کہا نہیں جا سکتا۔",
    "right": "یہ کتنی بار درست ہوتا ہے؟",
    "right_1": "ہم نے اسے {years} کے **{cases} اصل ضلعی سیلابوں** پر آزمایا۔ ماڈل نے ان میں سے کسی سے نہیں سیکھا تھا۔",
    "right_2": "صرف بارش کی بنیاد پر اس نے **{cases} میں سے {hit}** سیلابوں میں خطرہ دکھایا۔",
    "right_3": "مون سون کے عام دنوں میں بھی اس نے **100 میں سے تقریباً {false} بار** خطرہ دکھایا۔",
    "right_4": "اس آزمائش میں وہ بارش استعمال ہوئی جو واقعی ہوئی تھی۔ پیش گوئی غلط بھی ہو سکتی ہے۔",
    "right_5": "پاکستان سے باہر شروع ہونے والے دریائی سیلاب اور اچانک بادل پھٹنے کے واقعات میں یہ کمزور ہے۔",
    "right_6": "یہ برفانی تودے، لینڈ سلائیڈنگ، گلیشیئر کے سیلاب یا تیزی سے پگھلتی برف کو نہیں دیکھتا۔",
    "right_bad": "آزمائش کے نتائج دستیاب نہیں۔",
    "source": "یہ معلومات کہاں سے آتی ہیں؟",
    "src": {"nasa_forecast": "ناسا (GEOS-FP) کی بارش کی پیش گوئی", "open_meteo": "Open-Meteo کی پیش گوئی (بارش، برف اور درجہ حرارت)",
            "model": "سیلاب کا ماڈل، جو 2007 سے 2018 کے سیٹلائٹ ریکارڈ پر بنا ہے", "river": "دریا کا بہاؤ (GloFAS)، Open-Meteo کے ذریعے"},
    "src_note": "اگر بارش کی دونوں پیش گوئیاں مختلف ہوں تو زیادہ والی استعمال ہوتی ہے۔ الرٹ نہ ہونے کا مطلب یہ نہیں کہ خطرہ بالکل نہیں۔ "
                "اچانک مقامی سیلاب، ڈیم سے چھوڑا گیا پانی اور بند نالے نظر سے رہ سکتے ہیں۔",
    "borders": "ضلعوں کی حدود 2019 کے نقشے (geoBoundaries) سے ہیں۔ نئے ضلعے اپنے پرانے ضلعوں کے اندر نظر آتے ہیں۔ حدود صرف دکھانے کے لیے ہیں۔",
}

LANG = {"en": EN, "ur": UR}

DISTRICT_UR = dict(x.split("=") for x in """Abbottabad=ایبٹ آباد|Astore=استور|Attock=اٹک|Awaran=آواران|Azad Jammu and Kashmir=آزاد جموں و کشمیر|Badin=بدین|Bahawalnagar=بہاولنگر|Bahawalpur=بہاولپور|Bajaur=باجوڑ|Bannu=بنوں|Barkhan=بارکھان|Battagram=بٹگرام|Bhakkar=بھکر|Buner=بونیر|Chagai=چاغی|Chakwal=چکوال|Charsadda=چارسدہ|Chitral=چترال|Dadu=دادو|Dera Bugti=ڈیرہ بگٹی|Dera Ghazi Khan=ڈیرہ غازی خان|Dera Ismail Khan=ڈیرہ اسماعیل خان|Diamer=دیامر|Faisalabad=فیصل آباد|Ghanche=گانچھے|Ghizer=غذر|Ghotki=گھوٹکی|Gilgit=گلگت|Gujranwala=گوجرانوالہ|Gujrat=گجرات|Gwadar=گوادر|Hafizabad=حافظ آباد|Hangu=ہنگو|Haripur=ہری پور|Hunza=ہنزہ|Hyderabad=حیدرآباد|Islamabad=اسلام آباد|Jacobabad=جیکب آباد|Jafarabad=جعفر آباد|Jamshoro=جامشورو|Jhal Magsi=جھل مگسی|Jhang=جھنگ|Jhelum=جہلم|Kachhi=کچھی|Kalat=قلات|Karachi=کراچی|Karak=کرک|Kashmore=کشمور|Kasur=قصور|Kech=کیچ|Khairpur=خیرپور|Khanewal=خانیوال|Kharan=خاران|Kharmang=کھرمنگ|Khushab=خوشاب|Khuzdar=خضدار|Khyber=خیبر|Kohat=کوہاٹ|Kohistan=کوہستان|Kohlu=کوہلو|Kurram=کرم|Lahore=لاہور|Lakki Marwat=لکی مروت|Lasbela=لسبیلہ|Layyah=لیہ|Lodhran=لودھراں|Loralai=لورالائی|Lower Dir=لوئر دیر|Malakand=مالاکنڈ|Mandi Bahauddin=منڈی بہاؤالدین|Mansehra=مانسہرہ|Mardan=مردان|Mastung=مستونگ|Matiari=مٹیاری|Mianwali=میانوالی|Mirpurkhas=میرپور خاص|Mohmand=مہمند|Multan=ملتان|Musakhel=موسیٰ خیل|Muzaffargarh=مظفر گڑھ|Nagar=نگر|Narowal=نارووال|Nasirabad=نصیر آباد|Naushehro Feroze=نوشہرو فیروز|North Waziristan=شمالی وزیرستان|Nowshera=نوشہرہ|Nushki=نوشکی|Okara=اوکاڑہ|Orakzai=اورکزئی|Pakpattan=پاکپتن|Panjgur=پنجگور|Peshawar=پشاور|Pishin=پشین|Qambar Shahdadkot=قمبر شہدادکوٹ|Qilla Abdullah=قلعہ عبداللہ|Qilla Saifullah=قلعہ سیف اللہ|Quetta=کوئٹہ|Rahim Yar Khan=رحیم یار خان|Rajanpur=راجن پور|Rawalpindi=راولپنڈی|Sahiwal=ساہیوال|Sanghar=سانگھڑ|Sargodha=سرگودھا|Shaheed Benazirabad (Nawabshah)=شہید بینظیر آباد (نوابشاہ)|Shangla=شانگلہ|Sheikhupura=شیخوپورہ|Shigar=شگر|Shikarpur=شکارپور|Sialkot=سیالکوٹ|Sibi=سبی|Skardu=سکردو|South Waziristan=جنوبی وزیرستان|Sukkur=سکھر|Swabi=صوابی|Swat=سوات|Tando Allahyar=ٹنڈو الہ یار|Tando Muhammad Khan=ٹنڈو محمد خان|Tank=ٹانک|Tharparkar=تھرپارکر|Thatta=ٹھٹھہ|Toba Tek Singh=ٹوبہ ٹیک سنگھ|Umerkot=عمرکوٹ|Upper Dir=اپر دیر|Vihari=وہاڑی|Zhob=ژوب|Ziarat=زیارت""".split("|"))

TOWN_UR = dict(x.split("=") for x in """Larkana=لاڑکانہ|Chiniot=چنیوٹ|Nankana Sahib=ننکانہ صاحب|Murree=مری|Mingora=مینگورہ|New Mirpur City=میرپور|Kotli=کوٹلی|Rawalakot=راولاکوٹ|Muzaffarabad=مظفر آباد|Kot Addu=کوٹ ادو|Turbat=تربت|Chaman=چمن|Nawabshah=نوابشاہ|Burewala=بورے والا|Kamoke=کامونکی|Gojra=گوجرہ|Jaranwala=جڑانوالہ|Muridke=مریدکے|Khanpur=خان پور|Hasilpur=حاصل پور|Tando Adam=ٹنڈو آدم|Chishtian=چشتیاں|Mian Channun=میاں چنوں|Wazirabad=وزیر آباد|Gujar Khan=گوجر خان|Arifwala=عارف والا|Arif Wala=عارف والا|Chunian=چونیاں|Jhang Sadr=جھنگ صدر|Shekhupura=شیخوپورہ|Jalalpur Pirwala=جلالپور پیروالا|Pindi Bhattian=پنڈی بھٹیاں|Tando Bago=ٹنڈو باگو|Wah Cantt=واہ کینٹ|Chak Jhumra=چک جھمرہ|Bhawana=بھوانہ|Sinjhoro=سنجھورو|Malir Cantonment=ملیر کینٹ|Saddiqabad=صادق آباد|Mirpur Khas=میرپور خاص|Shahkot=شاہکوٹ|Kunri=کنری|Digri=ڈگری|Talhar=تلہار|Qadirpur Ran=قادرپور راں|Dajal=داجل|Ahmadpur East=احمد پور شرقیہ|Hub=حب|Dhirkot=دھیرکوٹ|Garhi Khairo=گڑھی خیرو|Khairpur Mirs=خیرپور میرس|Kamalia=کمالیہ|Jampur=جام پور|Shujaabad=شجاع آباد|Eminabad=ایمن آباد|Harunabad=ہارون آباد|Jalalpur Jattan=جلالپور جٹاں|Umarkot=عمرکوٹ|Moro=مورو|Attock City=اٹک شہر|Manjhand=مانجھند|Daur=دوڑ|Daska Kalan=ڈسکہ|Shakargarh=شکر گڑھ|Mailsi=میلسی|Dokri=ڈوکری|Haveli Lakha=حویلی لکھا|Shahdad Kot=شہداد کوٹ|Sambrial=سمبڑیال|Taunsa=تونسہ|Phool Nagar=پھول نگر|Pattoki=پتوکی|Shahdadpur=شہداد پور|Jauharabad=جوہر آباد|Chichawatni=چیچہ وطنی|Dera Murad Jamali=ڈیرہ مراد جمالی|Kotri=کوٹری|Sangla Hill=سانگلہ ہل|Kharian=کھاریاں|Pasrur=پسرور|Pano Aqil=پنو عاقل|Shabqadar=شبقدر|Kot Radha Kishan=کوٹ رادھا کشن|Renala Khurd=رینالہ خورد|Raja Jang=راجہ جنگ|Model Town=ماڈل ٹاؤن|Dipalpur=دیپالپور|Kandhkot=کندھ کوٹ|Dijkot=ڈجکوٹ|Khurarianwala=کھرڑیانوالہ|Gambat=گمبٹ|Rohri=روہڑی|Kabirwala=کبیر والا|Kunjah=کنجاہ|Daharki=ڈہرکی|Dinga=ڈنگہ|Thul=ٹھل|Nowshera Kalan=نوشہرہ کلاں|Fort Abbas=فورٹ عباس|Ratodero=رتوڈیرو|Fatehjang=فتح جنگ|Alahabad=الہ آباد|Khewra=کھیوڑہ|Talagang=تلہ گنگ|Kahna Nau=کاہنہ نو|Kambar=قمبر|Zahir Pir=ظاہر پیر|Hujra Shah Muqim=حجرہ شاہ مقیم|Paharpur=پہاڑ پور|Topi=ٹوپی|Bhalwal=بھلوال|Mirpur Mathelo=میرپور ماتھیلو|Sarai Alamgir=سرائے عالمگیر|Bat Khela=بٹ خیلہ|Sakrand=سکرنڈ|Tando Jam=ٹنڈو جام|Hala=ہالا|Rabwah=ربوہ|Kahror Pakka=کہروڑ پکا|Darya Khan=دریا خان|Shorkot=شورکوٹ|Minchinabad=منچن آباد|Basirpur=بصیر پور|Lala Musa=لالہ موسیٰ|Usta Muhammad=اوستہ محمد|Pindi Gheb=پنڈی گھیب|Phalia=پھالیہ|Faqirwali=فقیر والی|Yazman=یزمان|Jahangira=جہانگیرہ|Jamrud=جمرود|Dullewala=دلے والا|Pir Jo Goth=پیر جو گوٹھ|Pabbi=پبی|Lalian=لالیاں|Qabula=قبولہ|Pir Mahal=پیر محل|Mithi=مٹھی|Kot Mumin=کوٹ مومن|Ubauro=اوباوڑو|Matli=ماتلی|Jahanian=جہانیاں|Buni=بونی|Hadali=ہڈالی|Sillanwali=سلانوالی|Mustafabad=مصطفیٰ آباد|Kamra=کامرہ|Kanganpur=کنگن پور|Mach=مچھ|Kandiaro=کنڈیارو|Fatehpur=فتح پور|Pasni=پسنی|Kundian=کندیاں|Sukheke Mandi=سکھیکی منڈی|Dunyapur=دنیا پور|Sehwan=سیہون|Washuk=واشک|Choa Saidan Shah=چوآ سیدن شاہ|Chak=چک|Khalabat=کھلابٹ|Kamar Mushani=کمر مشانی|Tandlianwala=تاندلیانوالہ|Havelian=حویلیاں|Lakki=لکی|Risalpur Cantonment=رسالپور کینٹ|Tangi=تنگی|Mehrabpur=محراب پور|Malakwal City=ملکوال شہر|Malakwal=ملکوال|Khangah Dogran=خانقاہ ڈوگراں|Narang Mandi=نارنگ منڈی|Ranipur=رانی پور|Utmanzai=اتمانزئی|Zaida=زیدہ|Kashmor=کشمور|Alipur=علی پور|Bagh=باغ|Naudero=نوڈیرو|Mamu Kanjan=ماموں کانجن|Sharqpur Sharif=شرقپور شریف|Bhera=بھیرہ|Raiwind=رائیونڈ|Khairpur Tamewah=خیرپور ٹامیوالی|Nok Kundi=نوکنڈی|Nowshera Cantonment=نوشہرہ کینٹ|Mehar=میہڑ|Khairpur Nathan Shah=خیرپور ناتھن شاہ|Pind Dadan Khan=پنڈ دادن خان|Ghauspur=غوث پور|Akora Khattak=اکوڑہ خٹک|Kalur Kot=کلور کوٹ|Bela=بیلہ|Thal=ٹل|Garh Maharaja=گڑھ مہاراجہ|Hajira=ہجیرہ|Fazilpur=فاضل پور|Talamba=تلمبہ|Bhimber=بھمبر|Jaglot=جگلوٹ|Chawinda=چونڈہ|Daud Khel=داؤد خیل|Mitha Tiwana=مٹھہ ٹوانہ|Hazro City=حضرو|Karor=کروڑ|Kot Diji=کوٹ ڈیجی|Jiwani=جیوانی|Ahmadpur Sial=احمد پور سیال|Kulachi=کلاچی|Harappa=ہڑپہ|Pallandri=پلندری|Zafarwal=ظفروال|Kot Samaba=کوٹ سمابہ|Kahuta=کہوٹہ|Khanpur Mahar=خان پور مہر|Naukot=نوکوٹ|Chaksawari=چکسواری|Kotli Loharan=کوٹلی لوہاراں|Shahpur Chakar=شاہ پور چاکر|Chhor=چھور|Oghi=اوگی|Pad Idan=پڈعیدن|Kot Ghulam Muhammad=کوٹ غلام محمد|Lawa=لاوہ|Khangarh=خان گڑھ|Sarai Naurang=سرائے نورنگ|Gharo=گھارو|Baddomalhi=بدوملہی|Bhit Shah=بھٹ شاہ|Warah=وارہ|Lachi=لاچی|Taftan=تفتان|Jand=جنڈ|Tharu Shah=ٹھارو شاہ|Naushahro Firoz=نوشہرو فیروز|Baffa=بفہ|Dadhar=ڈھاڈر|Bhan=بھان|Islamgarh=اسلام گڑھ|Uthal=اوتھل|Johi=جوہی|Mangla=منگلا|Shahr Sultan=شہر سلطان|Karimabad=کریم آباد|Sodhri=سوہدرہ|Kalabagh=کالاباغ|Kallar Kahar=کلر کہار|Harnoli=ہرنولی|Sarai Sidhu=سرائے سدھو""".split("|"))

RIVER_UR = dict(x.split("=") for x in """Indus at Tarbela=سندھ، تربیلا|Indus at Kalabagh=سندھ، کالاباغ|Indus at Chashma=سندھ، چشمہ|Indus at Taunsa=سندھ، تونسہ|Indus at Guddu=سندھ، گڈو|Indus at Sukkur=سندھ، سکھر|Indus at Kotri=سندھ، کوٹری|Kabul River at Nowshera=کابل، نوشہرہ|Swat River at Chakdara=سوات، چکدرہ|Jhelum at Mangla=جہلم، منگلا|Jhelum at Rasul=جہلم، رسول|Chenab at Marala=چناب، مرالہ|Chenab at Khanki=چناب، خانکی|Chenab at Qadirabad=چناب، قادر آباد|Chenab at Trimmu=چناب، تریموں|Chenab at Panjnad=چناب، پنجند|Ravi at Shahdara (Lahore)=راوی، شاہدرہ|Ravi at Balloki=راوی، بلوکی|Ravi at Sidhnai=راوی، سدھنائی|Sutlej at Ganda Singh Wala=ستلج، گنڈا سنگھ والا|Sutlej at Sulemanki=ستلج، سلیمانکی|Sutlej at Islam=ستلج، اسلام""".split("|"))


def district(name, lang):
    return DISTRICT_UR.get(name, name) if lang == "ur" else name


def label(text, name, lang):
    """Name in the search box. In Urdu it holds both scripts, so people can type either one."""
    if lang != "ur":
        return text
    if "(town" not in text:
        return f"{district(name, lang)} - {text}"
    town = text.split(" (town")[0]
    return f"{TOWN_UR.get(town, town)} - {town} (ضلع {district(name, lang)})" if town in TOWN_UR else f"{town} (ضلع {district(name, lang)})"


def when(iso, today, lang):
    from datetime import date
    d, t = date.fromisoformat(iso), LANG[lang]
    n = (d - today).days
    return t["when"].get(n) or t["when_day"].format(d=t["long_days"][d.weekday()])


def say(msg, today, lang):
    """The one plain sentence. msg = {code, date, mm, river} from flood_core."""
    river = msg.get("river") or ""
    s = LANG[lang]["say"][msg["code"]].format(
        when=when(msg["date"], today, lang) if msg.get("date") else "", mm=msg.get("mm"),
        river=RIVER_UR.get(river, river) if lang == "ur" else river)
    return s[0].upper() + s[1:] if s else s


def day_label(d, lang):
    t = LANG[lang]
    return f"{t['long_days'][d.weekday()]} {d.day} {t['months'][d.month - 1]}"


def show_date(d, lang):
    return f"{d.day} {LANG[lang]['months'][d.month - 1]} {d.year}"
