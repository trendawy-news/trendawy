import json, os
from PIL import Image

im = Image.open("/tmp/kasr.jpg").convert("RGB")
w, h = im.size
band = int(w * 675 / 1200)
top = 600
im.crop((0, top, w, top + band)).resize((1200, 675), Image.LANCZOS).save("static/img/salamtak-dec23.webp", "WEBP", quality=85, method=6)
im.crop((0, top, w, top + band)).resize((1200, 675), Image.LANCZOS).save("/tmp/salamtak-dec23.jpg", "JPEG", quality=90)
print("img ok", band, top)

posts = []

posts.append({
    "slug": "salamtak-health-discounts-dec23",
    "title": "الصحة: خصومات بين 20% و80% على الخدمات الطبية في منظومة «سلامتك».. و7 آلاف مقدم خدمة",
    "kicker": "صحة",
    "category": "economy",
    "published": "2026-12-23T13:30:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "وزارة الصحة أعلنت استعدادها لإطلاق منظومة «سلامتك» خلال 2027 بشبكة تضم أكثر من 7 آلاف مقدم خدمة في 27 محافظة، بخصومات تتراوح بين 20% و80% بمتوسط 40% إلى 50%، وتقسيط بعض الخدمات حتى عامين. تسجيل مقدمي الخدمات متاح الآن، وتسجيل المواطنين يبدأ في الربع الأول من 2027، والمنظومة لا تلغي التأمين الصحي أو العلاج على نفقة الدولة.",
    "tags": ["سلامتك", "وزارة الصحة", "الخدمات الطبية", "التأمين الصحي", "الخصومات"],
    "image": "/static/img/salamtak-dec23.webp",
    "image_alt": "مبنى مستشفى القصر العيني الجديد في القاهرة من الشارع",
    "image_credit": "تصوير: Ashashyou / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "sources": [
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D8%A7%D9%84%D8%B5%D8%AD%D8%A9-%D8%AA%D8%B3%D8%AA%D8%B9%D8%AF-%D9%84%D8%A5%D8%B7%D9%84%D8%A7%D9%82-%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%B3%D9%84%D8%A7%D9%85%D8%AA%D9%83-%D8%AE%D8%B5%D9%88%D9%85%D8%A7%D8%AA-%D8%AA%D8%B5%D9%84-%D9%84%D9%8080-%D9%88%D8%AA%D9%82%D8%B3%D9%8A%D8%B7-%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/7665561"},
        {"name": "بوابة أخبار اليوم", "url": "https://akhbarelyom.com/news/newdetails/4927465/1/%D8%A7%D9%84%D8%B5%D8%AD%D8%A9-%D8%A8%D8%AF%D8%A1-%D8%AA%D8%B3%D8%AC%D9%8A%D9%84-%D8%A7%D9%84%D9%85%D9%88%D8%A7%D8%B7%D9%86%D9%8A%D9%86-%D9%81%D9%8A-%D9%85%D9%86%D8%B8%D9%88%D9%85%D8%A9-%D8%B3%D9%84%D8%A7%D9%85"},
        {"name": "بوابة الأهرام", "url": "https://gate.ahram.org.eg/News/6038365.aspx"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلنت وزارة الصحة والسكان استعدادها لإطلاق منظومة «سلامتك» الصحية، بشبكة تضم أكثر من 7 آلاف مقدم خدمة في 27 محافظة، وبخصومات تتراوح بين 20% و80%، وإمكانية تقسيط تكاليف بعض الخدمات الطبية على فترات تصل إلى عامين."},
        {"t": "p", "x": "وقال الدكتور حسام عبد الغفار، المتحدث الرسمي باسم الوزارة، إن المنظومة تستهدف جميع المواطنين دون شروط تتعلق بالمستوى المادي أو الاجتماعي، وتتيح لمن يرغب في الحصول على خدمات الرعاية الصحية على نفقته الخاصة أسعارًا تفضيلية من مقدمي الخدمات المشاركين."},
        {"t": "h2", "x": "الأرقام"},
        {"t": "ul", "items": [
            "أكثر من 7 آلاف مقدم خدمة في 27 محافظة.",
            "خصومات من 20% إلى 80%، بمتوسط بين 40% و50% حسب نوعية الخدمة ومقدمها.",
            "تقسيط بعض الخدمات على فترات تصل إلى عامين.",
            "تشمل مستشفيات وعيادات ومعامل ومراكز أشعة وصيدليات بمختلف المستويات.",
        ]},
        {"t": "p", "x": "وتشمل الخدمات الفحوصات والكشف والعمليات الجراحية والتحاليل والأشعة، إلى جانب خدمات الأسنان والتجميل وغيرها من الخدمات التي لا تغطيها بعض أنظمة التأمين الصحي التقليدية. وأعطى المتحدث مثالًا بأشعة الرنين المغناطيسي: من يدفع 3000 جنيه يمكنه إجراؤها مقابل 1500 جنيه داخل المنظومة."},
        {"t": "h2", "x": "دور الوزارة"},
        {"t": "p", "x": "بحسب عبد الغفار، تتولى الوزارة التأكد من ترخيص المنشآت المشاركة وجودة الخدمات، وضمان حقيقة الخصومات المعلنة بحيث يحصل المواطن على الخدمة بالسعر المحدد مسبقًا دون فواتير مفاجئة. وأكد أن «سلامتك» لا تلغي التأمين الصحي الشامل أو التأمين الصحي الحالي أو قرارات العلاج على نفقة الدولة، وأن كل منظومة تستمر في دورها دون تغيير."},
        {"t": "h2", "x": "من يسجل الآن؟"},
        {"t": "p", "x": "تسجيل مقدمي الخدمات الطبية متاح حاليًا عبر موقع وزارة الصحة والسكان والخط الساخن، بحسب ما نقله موقع بوابة أخبار اليوم عن المتحدث الرسمي، على أن يبدأ استقبال طلبات اشتراك المواطنين في الربع الأول من عام 2027 بعد استكمال تسجيل مقدمي الخدمات. وتشمل المنظومة كذلك خدمات رقمية ومساندة، منها التشخيص عن بُعد وتنظيم الزيارات الطبية المنزلية والاستعلام عن أماكن توافر بنوك الدم ومتابعة قرارات العلاج على نفقة الدولة وخدمات الرعاية المركزة والإسعاف."},
        {"t": "note", "x": "الأرقام والتصريحات من المتحدث الرسمي لوزارة الصحة حسام عبد الغفار، كما نقلتها اليوم السابع وبوابة أخبار اليوم وبوابة الأهرام، 23 ديسمبر 2026. موعد بدء تسجيل المواطنين في الربع الأول من 2027 منقول عن تصريحه في بوابة أخبار اليوم وليس عن بيان منشور على موقع الوزارة، ولهذا لم نضعه في العنوان. المنظومة لم تصدر بعد بقواعد تنفيذية معلنة، ولم تنشر الوزارة قائمة مقدمي الخدمات أو نسب الخصم لكل خدمة. الصورة لمبنى القصر العيني الجديد في القاهرة من ويكيميديا كومنز برخصة CC BY-SA 3.0."},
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
    "slug": "salamtak-health-discounts-dec23",
    "file": "salamtak-dec23.webp",
    "what": "The New Kasr al-Aini Hospital building in Cairo seen from the street",
    "source_page": "https://commons.wikimedia.org/wiki/File:Cairo_Univ_-_New_Kasr_al-Aini_Hospital.jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Cairo%20Univ%20-%20New%20Kasr%20al-Aini%20Hospital.jpg?width=1600",
    "owner": "Ashashyou",
    "licence": "CC BY-SA 3.0",
    "retrieved": "2026-12-23",
    "credit_line": "تصوير: Ashashyou / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "reuse_basis": "Free licence (CC BY-SA 3.0, own work); a real Cairo hospital building, used to illustrate the private-provider network rather than any specific hospital in the scheme.",
    "changes": "Cropped from the 1920x2560 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
