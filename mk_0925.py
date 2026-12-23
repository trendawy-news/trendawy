import json, os
from PIL import Image

def crop(src, dst, top):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    band = int(w * 675 / 1200)
    top = max(0, min(top, h - band))
    c = im.crop((0, top, w, top + band)).resize((1200, 675), Image.LANCZOS)
    c.save(dst, "WEBP", quality=85, method=6)
    c.save("/tmp/" + dst.split("/")[-1].replace(".webp", ".jpg"), "JPEG", quality=90)
    print("img", dst, top, band)

crop("/tmp/vendor.jpg", "static/img/poverty-capmas-dec23.webp", 100)

posts = []

posts.append({
    "slug": "air-quality-warning-dec23",
    "title": "البيئة تحذر من تراجع جودة الهواء اليوم وغدًا.. وتراكم للملوثات في المساء والصباح الباكر",
    "kicker": "بيئة",
    "category": "trends",
    "published": "2026-12-23T09:35:00+02:00",
    "author": "فريق ترنداوي",
    "hero": True,
    "summary": "وزارة التنمية المحلية والبيئة أعلنت أن جودة الهواء ستتأثر الأربعاء والخميس 23 و24 ديسمبر بسبب سوء الأحوال الجوية وتراجع التهوية، ما يؤدي إلى تراكم الملوثات قرب سطح الأرض خاصة في المساء والصباح الباكر. الوزيرة منال عوض ناشدت كبار السن والأطفال وأصحاب الأمراض الصدرية تجنب الأنشطة المجهدة في الهواء الطلق، وأعلنت البحيرة رفع درجة الاستعداد.",
    "tags": ["جودة الهواء", "وزارة البيئة", "الأتربة", "البحيرة", "الطقس"],
    "image": "/static/img/cairo-air-quality-dec23.webp",
    "image_alt": "صورة واسعة لمبانٍ سكنية في القاهرة يغطيها ضباب وأتربة حتى الأفق",
    "image_credit": "تصوير: Sturm58 / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "sources": [
        {"name": "بوابة الأهرام", "url": "https://gate.ahram.org.eg/News/6038173.aspx"},
        {"name": "بوابة الشروق", "url": "https://www.shorouknews.com/mobile/news/view.aspx?cdate=23122026&id=21112c70-ffef-4191-9ccb-c03921e2251c"},
        {"name": "مصرواي", "url": "https://www.masrawy.com/news/news_egypt/details/2026/12/23/3098026/%D9%86%D8%B5%D8%A7%D8%A6%D8%AD-%D8%B5%D8%AD%D9%8A%D8%A9-%D9%84%D8%AA%D8%AC%D9%86%D8%A8-%D8%A3%D8%B6%D8%B1%D8%A7%D8%B1-%D8%A7%D9%84%D8%A3%D8%AA%D8%B1%D8%A8%D8%A9-%D8%A8%D8%B9%D8%AF-%D8%AA%D8%AD%D8%B0%D9%8A%D8%B1-%D8%A7%D9%84%D8%A8%D9%8A%D8%A6%D8%A9"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلنت وزارة التنمية المحلية والبيئة أن جودة الهواء من المتوقع أن تتأثر يومي الأربعاء والخميس 23 و24 ديسمبر، نتيجة سوء الأحوال الجوية وتراجع معدلات التهوية، وفق ما تشير إليه منظومة الإنذار المبكر التابعة للوزارة."},
        {"t": "p", "x": "الوزارة أوضحت أن سوء التهوية يؤدي إلى تراكم الملوثات بالقرب من سطح الأرض وعدم تشتتها بصورة كافية، خاصة خلال فترات المساء والصباح الباكر، ما يزيد من تركيز الملوثات في الهواء، بالتزامن مع نشاط الرياح الجنوبية."},
        {"t": "h2", "x": "ماذا قالت الوزيرة؟"},
        {"t": "p", "x": "أكدت الدكتورة منال عوض، وزيرة التنمية المحلية والبيئة، استمرار متابعة مؤشرات جودة الهواء على مستوى الجمهورية من خلال منظومة الرصد المستمر التابعة للوزارة، التي تضم شبكة من محطات الرصد في عدد من المناطق، لرصد أي تغيرات في مستويات الملوثات."},
        {"t": "p", "x": "وناشدت الوزيرة المواطنين، وخاصة كبار السن والأطفال وأصحاب الأمراض الصدرية والتنفسية، تجنب ممارسة الأنشطة المجهدة في الهواء الطلق خلال فترات تراجع التهوية، لا سيما في المساء والصباح الباكر. وأعلنت الوزارة أن غرفة العمليات المركزية تتلقى شكاوى المواطنين المتعلقة بمصادر تلوث الهواء على الرقم الأرضي 0220532502."},
        {"t": "h2", "x": "البحيرة ترفع الاستعداد"},
        {"t": "p", "x": "في البحيرة، وجهت الدكتورة جاكلين عازر، محافظ البحيرة، برفع درجة الاستعداد في جميع المراكز والمدن والجهات المعنية، بالتنسيق بين غرفة العمليات المركزية بالديوان العام وفرع جهاز شؤون البيئة بالمحافظة، مع تكثيف المرور الميداني لمنع أي حرق مكشوف للمخلفات الزراعية أو القمامة. وناشدت المواطنين الإبلاغ عن أي مصادر تلوث أو حالات طارئة عبر الخط الساخن 114."},
        {"t": "ul", "items": [
            "الفترة المتأثرة: الأربعاء والخميس 23 و24 ديسمبر 2026.",
            "السبب المعلن: سوء الأحوال الجوية وتراجع التهوية مع نشاط الرياح الجنوبية.",
            "التوقيت الأشد: فترات المساء والصباح الباكر.",
            "شكاوى التلوث: 0220532502، وخط البحيرة الساخن 114.",
        ]},
        {"t": "note", "x": "البيان وتفاصيله من وزارة التنمية المحلية والبيئة كما نقلتها بوابة الأهرام مساء 22 ديسمبر، ومن تحذير محافظة البحيرة المنقول في بوابة الشروق صباح 23 ديسمبر. الإرشادات المذكورة في المتن هي نص ما ناشدت به الوزارة والمحافظة، وليست توصيات من ترنداوي، ولم تنشر الوزارة حتى الآن قراءة رقمية لمؤشر جودة الهواء في كل محافظة. الصورة لمبانٍ في القاهرة تحت الأتربة من ويكيميديا كومنز برخصة CC BY-SA 3.0، وهي من 2007 ولا تخص حالة اليوم."},
    ],
})

posts.append({
    "slug": "clint-eastwood-dies-96-dec23",
    "title": "رحيل كلينت إيستوود عن 96 عامًا.. صاحب «الرجل بلا اسم» ومخرج «Unforgiven»",
    "kicker": "سينما",
    "category": "art",
    "published": "2026-12-23T09:40:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "ممثل ومخرج أمريكي توفي الثلاثاء 22 ديسمبر في مزرعته بكارميل في كاليفورنيا عن 96 عامًا، بحسب بيان عائلته. بدأ من مسلسل Rawhide ثم صار أيقونة الويسترن مع سيرجيو ليوني، وقدم «Dirty Harry» و«Unforgiven» و«Million Dollar Baby»، وأخرج أكثر من 40 فيلمًا ونال أربع جوائز أوسكار.",
    "tags": ["كلينت إيستوود", "هوليوود", "سينما", "أوسكار"],
    "image": "/static/img/clint-eastwood-dec23.webp",
    "image_alt": "صورة دعائية بالأبيض والأسود لكلينت إيستوود في شخصية الرجل بلا اسم بالبطانية على كتفه",
    "image_credit": "صورة دعائية قديمة، ملكية عامة عبر ويكيميديا كومنز",
    "sources": [
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D9%88%D9%81%D8%A7%D8%A9-%D8%A3%D8%B3%D8%B7%D9%88%D8%B1%D8%A9-%D9%87%D9%88%D9%84%D9%8A%D9%88%D9%88%D8%AF-%D9%83%D9%84%D9%8A%D9%86%D8%AA-%D8%A5%D9%8A%D8%B3%D8%AA%D9%88%D9%88%D8%AF-%D8%B9%D9%86-%D8%B9%D9%85%D8%B1-%D9%86%D8%A7%D9%87%D8%B2-96-%D8%B9%D8%A7%D9%85%D9%8B%D8%A7/7665482"},
        {"name": "الشرق الأوسط", "url": "https://aawsat.com/%D9%8A%D9%88%D9%85%D9%8A%D8%A7%D8%AA-%D8%A7%D9%84%D8%B4%D8%B1%D9%82/5355850-%D9%88%D9%81%D8%A7%D8%A9-%D8%B9%D9%85%D9%84%D8%A7%D9%82-%D9%87%D9%88%D9%84%D9%8A%D9%88%D9%88%D8%AF-%D9%83%D9%84%D9%8A%D9%86%D8%AA-%D8%A5%D9%8A%D8%B3%D8%AA%D9%88%D9%88%D8%AF-%D8%B9%D9%86-96-%D8%B9%D8%A7%D9%85%D8%A7%D9%8B"},
        {"name": "Associated Press", "url": "https://apnews.com/article/clint-eastwood-died-71c7109f48464406a64c1347ecdfbb63"},
        {"name": "CBS News", "url": "https://www.cbsnews.com/news/clint-eastwood-dies-age-96-oscar-winning-icon-cinema/"},
    ],
    "blocks": [
        {"t": "p", "x": "توفي الممثل والمخرج الأمريكي كلينت إيستوود يوم الثلاثاء 22 ديسمبر 2026 عن عمر 96 عامًا، في مزرعته بمدينة كارميل الساحلية في كاليفورنيا، بحسب بيان عائلته الذي نقلته وكالة أسوشيتد برس وشبكة CBS. وقالت المتحدثة باسم العائلة سوزي أرونس إن الوفاة كانت لأسباب طبيعية، وإن الجنازة ستكون خاصة."},
        {"t": "p", "x": "وُلد كلينتون إيستوود جونيور في سان فرانسيسكو في 31 مايو 1930، وبدأ مشواره في التلفزيون مع مسلسل الويسترن «Rawhide» في أواخر الخمسينيات، قبل أن يتحول إلى نجم عالمي في منتصف الستينيات بأفلام المخرج الإيطالي سيرجيو ليوني."},
        {"t": "h2", "x": "من «الرجل بلا اسم» إلى «Dirty Harry»"},
        {"t": "p", "x": "جسّد إيستوود في ثلاثية الدولار، «A Fistful of Dollars» و«For a Few Dollars More» و«The Good, the Bad and the Ugly»، شخصية «الرجل بلا اسم» التي صارت أيقونة سينما الويسترن، ثم رسّخ مكانته في السبعينيات والثمانينيات بدور المحقق هاري كالاهان في سلسلة «Dirty Harry»."},
        {"t": "h2", "x": "مخرجًا"},
        {"t": "p", "x": "بدأ الإخراج بفيلم «Play Misty for Me» عام 1971، وأخرج أكثر من 40 فيلمًا روائيًا بحسب اليوم السابع، من بينها «Mystic River» و«Letters from Iwo Jima» و«Gran Torino» و«American Sniper»، وكان آخرها «Juror #2» عام 2024."},
        {"t": "h2", "x": "الأوسكار والسياسة"},
        {"t": "ul", "items": [
            "أربع جوائز أوسكار تنافسية: أفضل مخرج وأفضل فيلم عن «Unforgiven» عام 1992، ومثلهما عن «Million Dollar Baby» عام 2004.",
            "جائزة إيرفينغ ثالبرغ التذكارية عن مجمل إنجازه الإنتاجي.",
            "عمدة مدينة كارميل-باي-ذا-سي بين عامي 1986 و1988.",
            "ترك ثمانية أبناء.",
        ]},
        {"t": "note", "x": "الخبر وتفاصيل الوفاة من بيان العائلة المنقول في اليوم السابع والشرق الأوسط وأسوشيتد برس وCBS، الثلاثاء 22 ديسمبر ومساء الثلاثاء بتوقيت الولايات المتحدة. عدد أفلامه الإخراجية كما ذكره اليوم السابع. الصورة صورة دعائية قديمة بالأبيض والأسود في ملكية عامة عبر ويكيميديا كومنز، ولا تخص يوم الوفاة."},
    ],
})

posts.append({
    "slug": "poverty-rate-36-6-capmas-dec23",
    "title": "الفقر في مصر 36.6% في 2023-2024.. والجهاز المركزي: كان سيصل إلى 46.9% لولا الدعم",
    "kicker": "اقتصاد",
    "category": "economy",
    "published": "2026-12-23T09:45:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "بحث الدخل والإنفاق والاستهلاك الذي أصدره الجهاز المركزي للتعبئة العامة والإحصاء أظهر ارتفاع معدل الفقر المادي إلى 36.6% في 2023-2024 مقابل 33.5% في 2021-2022، وأنه كان سيبلغ 46.9% دون الدعم. متوسط دخل الأسرة السنوي 136.5 ألف جنيه مقابل إنفاق 136.7 ألف، والطعام والشراب 40.2% من الإنفاق.",
    "tags": ["الفقر", "الجهاز المركزي للتعبئة العامة والإحصاء", "بحث الدخل والإنفاق", "الدعم", "الاقتصاد المصري"],
    "image": "/static/img/poverty-capmas-dec23.webp",
    "image_alt": "بائع بطاطا يجلس أمام عربة صغيرة بجوار مسجد أم السلطان شعبان في القاهرة",
    "image_credit": "تصوير: محمد الشامي / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "العربية Business", "url": "https://www.alarabiya.net/aswaq/egypt-economy/2026/12/22/%D9%85%D8%B9%D8%AF%D9%84-%D8%A7%D9%84%D9%81%D9%82%D8%B1-%D9%81%D9%8A-%D9%85%D8%B5%D8%B1-%D9%8A%D8%B1%D8%AA%D9%81%D8%B9-%D8%A7%D9%84%D9%89-366-%D8%AE%D9%84%D8%A7%D9%84-20232024"},
        {"name": "بوابة الشروق", "url": "https://www.shorouknews.com/mobile/news/view.aspx?cdate=22122026&id=6bc963c3-1249-4ecb-a8f2-834186496f72"},
        {"name": "صدى البلد", "url": "https://www.elbalad.news/7227836"},
    ],
    "blocks": [
        {"t": "p", "x": "كشف بحث الدخل والإنفاق والاستهلاك الذي أصدره الجهاز المركزي للتعبئة العامة والإحصاء ارتفاع معدل الفقر المادي في مصر إلى 36.6% خلال العام المالي 2023-2024، مقابل 33.5% في 2021-2022، بزيادة 3.1 نقطة مئوية، بحسب ما نقلته العربية Business."},
        {"t": "p", "x": "ووفقًا للجهاز، كان معدل الفقر سيصل إلى 46.9% دون الدعم، بما يشمل دعم الغذاء والبوتاجاز والكهرباء والمواصلات والمنح والخدمات الاجتماعية. كما ارتفع معدل الفقر متعدد الأبعاد إلى 23.8% في 2023-2024 مقابل 21.3% في البحث السابق."},
        {"t": "h2", "x": "خط الفقر ارتفع مع الأسعار"},
        {"t": "ul", "items": [
            "حد الفقر الكلي: بين 2127 و2372 جنيهًا شهريًا، مقابل 857 جنيهًا في بحث 2019-2020.",
            "خط الفقر المدقع: بين 1421 و1617 جنيهًا شهريًا، مقابل 550 جنيهًا.",
            "متوسط الدخل السنوي للأسرة: 136.5 ألف جنيه، مقابل إنفاق كلي 136.7 ألف جنيه.",
            "متوسط الدخل السنوي 144.3 ألف جنيه في الحضر و130.4 ألف في الريف، بحسب بوابة الشروق.",
        ]},
        {"t": "h2", "x": "أين تذهب النقود؟"},
        {"t": "p", "x": "استحوذ الطعام والشراب على 40.2% من إنفاق الأسر، يليه المسكن بنسبة 20.2%، ثم الصحة 9.3%. ولدى أدنى 10% دخلًا يتصدر الطعام والشراب 49.8% من الإنفاق والمسكن 22.8%، ولا يتبقى بعد المأكل والمأوى سوى ما يزيد قليلًا على ربع الإنفاق لتغطية بقية الاحتياجات، منها 7% للصحة و3.6% للملابس و2.5% للتعليم. وفي أعلى 10% ينخفض نصيب الطعام إلى 31.6% ويرتفع نصيب الصحة إلى 11.8% والملابس إلى 9.2%."},
        {"t": "p", "x": "وأظهرت النتائج أن نحو 70% من المستفيدين من برنامج «تكافل وكرامة» ينتمون إلى الفئات الفقيرة، بحسب صدى البلد. وقال الجهاز إن عينة البحث شملت 27 ألف أسرة على مستوى الجمهورية، وجُمعت البيانات بين أكتوبر 2023 ونوفمبر 2024."},
        {"t": "note", "x": "كل الأرقام من بحث الدخل والإنفاق والاستهلاك 2023-2024 كما نقلته العربية Business وبوابة الشروق وصدى البلد، 22 ديسمبر 2026. البحث يغطي بيانات جُمعت بين أكتوبر 2023 ونوفمبر 2024، أي قبل عام من نشر النتائج، ولا يعكس أثر أي قرارات لاحقة على الأسعار أو الدعم. الصورة لبائع بطاطا بجوار مسجد أم السلطان شعبان في القاهرة من ويكيميديا كومنز برخصة CC BY-SA 4.0، وهي صورة لشارع مصري وليست قياسًا للفقر."},
    ],
})

os.makedirs("content/posts", exist_ok=True)
for post in posts:
    p = f"content/posts/{post['slug']}.json"
    with open(p, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=1)
    print("wrote", p)

log = json.load(open("content/image-log.json", encoding="utf-8"))
log.append({
    "slug": "air-quality-warning-dec23",
    "file": "cairo-air-quality-dec23.webp",
    "what": "Wide view of dense Cairo apartment blocks disappearing into haze and dust at the horizon (photograph from 2007)",
    "source_page": "https://commons.wikimedia.org/wiki/File:Cairo_in_smog.jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Cairo%20in%20smog.jpg?width=1600",
    "owner": "Sturm58 (English Wikipedia)",
    "licence": "CC BY-SA 3.0",
    "retrieved": "2026-12-23",
    "credit_line": "تصوير: Sturm58 / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "reuse_basis": "Free licence (CC BY-SA 3.0); a real photograph of Cairo under heavy haze, used as an illustration and dated in the caption note because it is not from today.",
    "changes": "Cropped from the 1183x887 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
log.append({
    "slug": "clint-eastwood-dies-96-dec23",
    "file": "clint-eastwood-dec23.webp",
    "what": "Black-and-white publicity still of Clint Eastwood in the poncho of the Man with No Name",
    "source_page": "https://commons.wikimedia.org/wiki/File:Clint_Eastwood_-_1960s.JPG",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Clint%20Eastwood%20-%201960s.JPG?width=1200",
    "owner": "Public domain (published in the United States between 1931 and 1977 without a copyright notice)",
    "licence": "Public domain",
    "retrieved": "2026-12-23",
    "credit_line": "صورة دعائية قديمة، ملكية عامة عبر ويكيميديا كومنز",
    "reuse_basis": "Public domain still of the subject himself; chosen over the free 2010 snapshot, in which he is small, dim and partly hidden behind photographers.",
    "changes": "Cropped from the 1280x974 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
log.append({
    "slug": "poverty-rate-36-6-capmas-dec23",
    "file": "poverty-capmas-dec23.webp",
    "what": "A street sweet-potato vendor sitting beside his cart in front of the Mosque of Umm al-Sultan Shaaban in Cairo",
    "source_page": "https://commons.wikimedia.org/wiki/File:%D8%A8%D8%A7%D8%A6%D8%B9_%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D8%B7%D8%A7_%D8%A8%D9%85%D8%B3%D8%AC%D8%AF_%D8%A3%D9%85_%D8%A7%D9%84%D8%B3%D9%84%D8%B7%D8%A7%D9%86_%D8%B4%D8%B9%D8%A8%D8%A7%D9%86_%D8%A8%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9.jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/%D8%A8%D8%A7%D8%A6%D8%B9%20%D8%A7%D9%84%D8%A8%D8%B7%D8%A7%D8%B7%D8%A7%20%D8%A8%D9%85%D8%B3%D8%AC%D8%AF%20%D8%A3%D9%85%20%D8%A7%D9%84%D8%B3%D9%84%D8%B7%D8%A7%D9%86%20%D8%B4%D8%B9%D8%A8%D8%A7%D9%86%20%D8%A8%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9.jpg?width=1600",
    "owner": "Mareyashraf (Wikimedia Commons)",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-23",
    "credit_line": "تصوير: Mareyashraf / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "reuse_basis": "Free licence (CC BY-SA 4.0, own work); a real Egyptian street scene used as an illustration, not as evidence of the poverty figures.",
    "changes": "Cropped from the 1920x1440 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
