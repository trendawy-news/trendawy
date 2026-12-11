from PIL import Image
import json, os

def webp(src, dst):
    im = Image.open(src).convert("RGB"); w, h = im.size; tr = 1200/675
    if w/h > tr:
        nw = int(h*tr); im = im.crop(((w-nw)//2, 0, (w-nw)//2+nw, h))
    else:
        nh = int(w/tr); im = im.crop((0, (h-nh)//2, w, (h-nh)//2+nh))
    im.resize((1200, 675), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    print(dst, os.path.getsize(dst))

webp("/downloads/sah1_c.jpg", "static/img/sahure-burial-chamber.webp")
webp("/downloads/qamsan2.jpg", "static/img/ahly-qamsan-coach.webp")

posts = []

posts.append({
 "slug": "sahure-burial-chamber-abusir-dec11",
 "title": "لأول مرة منذ أكثر من 4500 عام.. الكشف عن حجرة دفن الملك ساحورع داخل هرمه بأبوصير",
 "kicker": "آثار", "category": "trends", "published": "2026-12-11T19:30:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "بعثة مصرية ألمانية تابعة لجامعة فورتسبورغ تعثر على حجرة الدفن الأصلية للملك ساحورع داخل هرمه في أبوصير، مع بقايا تابوته البازلتي وجزء من أرضية الحجرة وجدرانها، وتؤكد أن الحجرة المعروفة سابقًا كانت حجرة أمامية فقط.",
 "tags": ["آثار", "ساحورع", "أبوصير"],
 "image": "/static/img/sahure-burial-chamber.webp",
 "image_alt": "هرم الملك ساحورع في منطقة أبوصير الأثرية وأمامه أعمدة المعبد الجنائزي",
 "image_credit": "تصوير: Chanel Wheeler / ويكيميديا كومنز — رخصة CC BY-SA 2.0",
 "sources": [
  {"name": "العربية", "url": "https://www.alarabiya.net/arab-and-world/egypt/2026/12/11/%D8%A8%D8%B9%D8%AF-4500-%D8%B9%D8%A7%D9%85-%D9%85%D9%86-%D8%A7%D9%84%D8%BA%D9%85%D9%88%D8%B6-%D8%A7%D9%83%D8%AA%D8%B4%D8%A7%D9%81-%D8%AD%D8%AC%D8%B1%D8%A9-%D8%AF%D9%81%D9%86-%D8%A7%D9%84%D9%85%D9%84%D9%83-%D8%B3%D8%A7%D8%AD%D9%88%D8%B1%D8%B9-%D8%AF%D8%A7%D8%AE%D9%84-%D9%87%D8%B1%D9%85%D9%87-%D8%A8%D8%A7%D8%A8%D9%88%D8%B5%D9%8A%D8%B1"},
  {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/11/%D9%84%D8%A3%D9%88%D9%84-%D9%85%D8%B1%D8%A9-%D9%85%D9%86%D8%B0-%D8%A3%D9%83%D8%AB%D8%B1-%D9%85%D9%86-4500-%D8%B9%D8%A7%D9%85-%D8%A7%D9%84%D9%83%D8%B4%D9%81-%D8%B9%D9%86-%D8%AD%D8%AC%D8%B1%D8%A9/7651536"}],
 "blocks": [
  {"t": "p", "x": "أعلنت وزارة السياحة والآثار، الجمعة، أن بعثة أثرية مصرية ألمانية مشتركة تابعة لجامعة فورتسبورغ الألمانية كشفت حجرة الدفن الأصلية للملك ساحورع داخل هرمه بمنطقة أبوصير، للمرة الأولى منذ أكثر من 4500 عام، وعثرت على بقايا تابوته الملكي المصنوع من حجر البازلت، بحسب العربية واليوم السابع."},
  {"t": "h2", "x": "لماذا يهم الكشف"},
  {"t": "p", "x": "ظل الموقع الحقيقي لحجرة دفن ساحورع، أحد ملوك الأسرة الخامسة، مجهولًا للباحثين منذ بدء الدراسات الأثرية الحديثة للهرم في القرن التاسع عشر. وبحسب الدكتور هشام الليثي، الأمين العام للمجلس الأعلى للآثار، فإن الحجرة التي كان يعتقد أنها حجرة الدفن الرئيسية ليست سوى حجرة أمامية تقود إلى حجرة دفن مستقلة تقع إلى الغرب منها، وهو ما يغير التصور السائد لعقود عن التخطيط الداخلي لهرم من الدولة القديمة."},
  {"t": "h2", "x": "ماذا وجدت البعثة داخل الحجرة"},
  {"t": "ul", "items": [
    "بقايا كبيرة من التابوت الملكي البازلتي: جزء من جسم التابوت وآخر من غطائه، وقطع صغيرة متناثرة داخل الحجرة",
    "أجزاء محفوظة بحالة جيدة من الجدران والأرضية الأصلية، المشيدة بالحجر الجيري الأبيض الناعم من محاجر طرة",
    "أربع عوارض حجرية ضخمة لا تزال في مواضعها الأصلية، تنتمي للطبقة الأولى من سقف الحجرة المكوَّن من ثلاث طبقات",
    "التجويف المخصص للصندوق الكانوبي الملكي داخل الأرضية الأصلية، وهو دليل إضافي على وظيفة الحجرة الجنائزية"
  ]},
  {"t": "h2", "x": "خمسة أمتار من الأنقاض قبل الوصول"},
  {"t": "p", "x": "قال الدكتور محمد إسماعيل خالد، رئيس البعثة المصرية الألمانية، إن الفريق واجه تحديات هندسية كبيرة بعد انهيار كتل حجرية ضخمة من سقف حجرة الدفن وتراكم الرديم والأحجار المتساقطة بارتفاع تجاوز خمسة أمتار في بعض الأجزاء، وهو ما استلزم أعمال تدعيم إنشائي دقيقة قبل استكمال الحفائر."},
  {"t": "p", "x": "وأضاف أن الكشف يأتي استكمالًا لنتائج سابقة للبعثة داخل الهرم، منها تحديد الحجرة الأمامية والكشف عن ممر شرقي يؤدي إلى مجموعة تضم ثماني حجرات للتخزين."},
  {"t": "h2", "x": "مسح ثلاثي الأبعاد بالليدار"},
  {"t": "p", "x": "استعانت البعثة بتقنية الليدار، عبر جهاز المسح بالليزر ZEB Horizon وتقنيات GeoSLAM، لإجراء مسح ثلاثي الأبعاد للحجرة وعناصرها المعمارية، وأنتجت نموذجًا رقميًا يساعد الباحثين على إعادة تصور تصميمها الأصلي وتقييم حالتها الإنشائية ووضع خطط الحفاظ عليها."},
  {"t": "p", "x": "ويأتي الكشف في إطار مشروع لترميم هرم ساحورع وتدعيمه إنشائيًا ودراسة بنيته الداخلية بدأ عام 2019، بدعم من صندوق وقف الآثار (AEF) التابع لمركز البحوث الأمريكي في مصر (ARCE)."},
  {"t": "h2", "x": "نهب في العصور القديمة"},
  {"t": "p", "x": "أظهرت دراسة أجزاء التابوت المكسورة والمتناثرة، وآثار التلف في العناصر المعمارية المحيطة، أن حجرة الدفن تعرضت لعمليات نهب وتدمير في العصور القديمة."},
  {"t": "note", "x": "بيانات الكشف والتصريحات كما نقلتها العربية واليوم السابع عن بيان وزارة السياحة والآثار. صورة المقال لهرم ساحورع في أبوصير من ويكيميديا كومنز، وليست من داخل الحجرة المكتشفة."}
 ]
})

posts.append({
 "slug": "ahly-qamsan-coach-dec11",
 "title": "رسميًا.. الأهلي يثبّت سامي قمصان مديرًا فنيًا حتى نهاية الموسم ويكلّفه بجهازه",
 "kicker": "الدوري المصري", "category": "sport", "published": "2026-12-11T19:33:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "بيان الأهلي: استمرار سامي قمصان حتى نهاية الموسم، ويكلّفه باستكمال الجهاز الفني برؤيته، مع تدعيمات في انتقالات يناير. ثلاثة انتصارات في ثلاث مباريات، والفريق ثانٍ بفارق 7 نقاط عن بيراميدز.",
 "tags": ["الأهلي", "سامي قمصان", "الدوري المصري"],
 "image": "/static/img/ahly-qamsan-coach.webp",
 "image_alt": "سامي قمصان المدير الفني للأهلي في تدريب الفريق بزي النادي الرسمي",
 "image_credit": "تصوير: الموقع الرسمي للنادي الأهلي",
 "sources": [
  {"name": "الموقع الرسمي للنادي الأهلي", "url": "https://www.alahlyegypt.com/ar/news/article/%D8%B3%D8%A7%D9%85%D9%8A-%D9%82%D9%85%D8%B5%D8%A7%D9%86-%D9%85%D8%AF%D9%8A%D8%B1%D8%A7-%D9%81%D9%86%D9%8A%D8%A7-%D9%84%D9%84%D8%A3%D9%87%D9%84%D9%8A-%D8%AD%D8%AA%D9%89-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D9%88%D8%B3%D9%85"},
  {"name": "في الجول", "url": "https://www.filgoal.com/articles/543889"},
  {"name": "يلاكورة", "url": "https://www.yallakora.com/egyptian-league/3031/news/577432/%D8%B1%D8%B3%D9%85%D9%8A-%D8%A7-%D8%B3%D8%A7%D9%85%D9%8A-%D9%82%D9%85%D8%B5%D8%A7%D9%86-%D9%85%D8%AF%D9%8A%D8%B1-%D8%A7-%D9%81%D9%86%D9%8A-%D8%A7-%D9%84%D9%84%D8%A3%D9%87%D9%84%D9%8A-%D8%AD%D8%AA%D9%89-%D9%86%D9%87%D8%A7%D9%8A%D8%A9-%D8%A7%D9%84%D9%85%D9%88%D8%B3%D9%85"}],
 "blocks": [
  {"t": "p", "x": "أعلن النادي الأهلي، الجمعة، استقراره على استمرار سامي قمصان مديرًا فنيًا للفريق الأول لكرة القدم حتى نهاية الموسم، وأنه تم إبلاغه باستكمال الجهاز الفني بما يتفق مع رؤيته للمرحلة المقبلة، بحسب بيان النادي الرسمي."},
  {"t": "p", "x": "وجاء القرار في ضوء مشاورات جرت اليوم بين محمود الخطيب رئيس النادي، وياسين منصور نائب رئيس مجلس الإدارة، وسيد عبد الحفيظ عضو المجلس المكلفين بالإشراف على ملف الكرة. وسيعمل النادي على توفير التدعيمات الفنية التي يحتاجها الفريق في انتقالات يناير، وفق التصور الذي سيقدمه قمصان في الأيام القليلة المقبلة."},
  {"t": "h2", "x": "ثلاث مباريات وثلاثة انتصارات"},
  {"t": "p", "x": "أدار قمصان الأهلي في ثلاث مباريات بعد توليه المسؤولية خلفًا للمغربي الحسين عموتة، وفاز فيها كلها: 4-0 على بريميرو دي أجوستو و2-0 على أسكو دي كارا في كأس الكونفدرالية، و2-1 على غزل المحلة في الدوري المصري، بحسب في الجول."},
  {"t": "h2", "x": "طقم معاون وصفقة شتوية"},
  {"t": "p", "x": "قال مصدر في الأهلي لفي الجول إن قمصان طلب إضافة مدرب مساعد إلى جهازه الفني، وإن أحمد رضوان من بين المرشحين، مع اجتماع مع سيد عبد الحفيظ لحسم القرار، وإن هناك حالة رضا داخل النادي عن عمله."},
  {"t": "h2", "x": "من أين جاء قمصان"},
  {"t": "p", "x": "عمل قمصان في الأهلي مدربًا عامًا في جهازي السويسري مارسيل كولر والجنوب أفريقي بيتسو موسيماني، ومساعدًا مع رينيه فايلر ومارتين لاسارتي وريكاردو سواريش، وبدأ الموسم الحالي مديرًا فنيًا للمقاولون العرب قبل أن يعود مدربًا مؤقتًا للقلعة الحمراء."},
  {"t": "h2", "x": "الموقف في الجدول"},
  {"t": "p", "x": "الأهلي ثانٍ في ترتيب الدوري برصيد 23 نقطة بفارق 7 نقاط عن بيراميدز المتصدر بـ30 نقطة، ويلتقي بترول أسيوط في الجولة الحادية عشرة يوم الاثنين 14 ديسمبر على استاد السلام، قبل مواجهة الرجاء المغربي في كأس الكونفدرالية."},
  {"t": "note", "x": "التفاصيل من بيان النادي الأهلي الرسمي ومن في الجول ويلاكورة. صورة المقال من الموقع الرسمي للنادي الأهلي، ولا توجد صورة مجانية للمدرب على ويكيميديا كومنز."}
 ]
})

os.makedirs("content/posts", exist_ok=True)
for post in posts:
    p = "content/posts/%s.json" % post["slug"]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=2)
    print("wrote", p)

logp = "content/image-log.json"
log = json.load(open(logp, encoding="utf-8"))
have = {e["slug"] for e in log}
new = [
 {
  "slug": "sahure-burial-chamber-abusir-dec11",
  "file": "/static/img/sahure-burial-chamber.webp",
  "what": "Pyramid of Sahure at Abusir with the mortuary temple columns in front",
  "source_page": "https://commons.wikimedia.org/wiki/File:Pyramid_of_Sahure_at_Abusir.jpg",
  "source_file": "https://upload.wikimedia.org/wikipedia/commons/thumb/.../Pyramid_of_Sahure_at_Abusir.jpg (fetched at width 1600)",
  "owner": "Chanel Wheeler",
  "licence": "CC BY-SA 2.0",
  "retrieved": "2026-12-11",
  "credit_line": "تصوير: Chanel Wheeler / ويكيميديا كومنز — رخصة CC BY-SA 2.0",
  "reuse_basis": "CC BY-SA 2.0 via Wikimedia Commons: reuse allowed, including commercial use, with credit to the photographer and the licence, adaptations shared under the same licence. Credit and licence shown under the picture.",
  "changes": "Cropped to 16:9 and resized to 1200x675, converted to WebP, plus a 1200x630 JPEG for link previews. Nothing added or removed; no watermark cropped out."
 },
 {
  "slug": "ahly-qamsan-coach-dec11",
  "file": "/static/img/ahly-qamsan-coach.webp",
  "what": "Sami Qamsan, Al Ahly head coach, in club training kit on the pitch",
  "source_page": "https://www.alahlyegypt.com/ar/news/article/ (official club announcement, 11 Dec 2026)",
  "source_file": "https://alahly-images.s3.us-east-2.amazonaws.com/Article/original/76879-6b0c3a27527c1.jpg",
  "owner": "Al Ahly SC (official club website)",
  "licence": "None granted - publisher photograph used under the site's editorial practice",
  "retrieved": "2026-12-11",
  "credit_line": "تصوير: الموقع الرسمي للنادي الأهلي",
  "reuse_basis": "Publisher photograph from the club's own official announcement page. No licence granted and no permission requested: used under Belal's standing editorial practice of crediting the owner, with the risk accepted knowingly. No free photograph of this subject exists on Wikimedia Commons. Take down on request.",
  "changes": "Cropped to 16:9 and resized to 1200x675, converted to WebP, plus a 1200x630 JPEG for link previews. Nothing added or removed; the club crest on the training top is part of the original picture, not added."
 }
]
for e in new:
    if e["slug"] not in have:
        log.append(e)
with open(logp, "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
print("image log entries:", len(log))
