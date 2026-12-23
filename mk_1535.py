import json, os
from PIL import Image

im = Image.open("/tmp/mogamma.jpg").convert("RGB")
w, h = im.size
band = int(w * 675 / 1200)
top = max(0, (h - band) // 2)
box = (0, top, w, top + band)
im.crop(box).resize((1200, 675), Image.LANCZOS).save("static/img/gov-jobs-platform-dec23.webp", "WEBP", quality=85, method=6)
im.crop(box).resize((1200, 675), Image.LANCZOS).save("/tmp/gov-jobs-platform-dec23.jpg", "JPEG", quality=90)
print("img ok", w, h, "band", band, "top", top)

post = {
    "slug": "gov-jobs-platform-careers-dec23",
    "title": "الوظائف الحكومية انتقلت لمنصة careers.gov.eg.. وخطوات متابعة مواعيد الاختبارات والنتائج",
    "kicker": "وظائف",
    "category": "economy",
    "published": "2026-12-23T15:35:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "الجهاز المركزي للتنظيم والإدارة أطلق المنصة الوطنية للتأهيل والتوظيف الحكومي على careers.gov.eg، وحلت محل بوابة الوظائف الحكومية، ونشر عليها إعلانات الوظائف الشاغرة في وحدات الجهاز الإداري للدولة والتقديم عليها إلكترونيًا. من تقدّم لمسابقات أُعلنت قبل 20 ديسمبر 2026 يقدر يستعلم عن موعد اختباره ونتيجته وموقف تظلمه بالرقم القومي ورقم التسجيل، والجهاز أتاح مواعيد اختبارات وظائف تابعة لوزارة النقل.",
    "tags": ["الوظائف الحكومية", "التنظيم والإدارة", "مسابقات التوظيف", "وزارة النقل", "careers.gov.eg"],
    "image": "/static/img/gov-jobs-platform-dec23.webp",
    "image_alt": "مبنى مجمع التحرير الحكومي في القاهرة من ميدان التحرير",
    "image_credit": "تصوير: R Prazeres / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "الأهرام اليومي", "url": "https://gate.ahram.org.eg/daily/NewsQ/1039426.aspx"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D8%AE%D8%B7%D9%88%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D9%88%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D8%A8%D8%B1-%D8%A7%D9%84%D9%85%D9%86%D8%B5%D8%A9-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%D8%A9-%D9%84%D9%84%D8%AA%D8%A3%D9%87%D9%8A%D9%84-%D9%88%D8%A7%D9%84%D8%AA%D9%88%D8%B8%D9%8A%D9%81-%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A/7666077"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D8%A7%D9%84%D8%AA%D9%86%D8%B8%D9%8A%D9%85-%D9%88%D8%A7%D9%84%D8%A5%D8%AF%D8%A7%D8%B1%D8%A9-%D9%8A%D8%AA%D9%8A%D8%AD-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%85%D9%88%D8%A7%D8%B9%D9%8A%D8%AF-%D8%A7%D9%84%D8%A7%D8%AE%D8%AA%D8%A8%D8%A7%D8%B1%D8%A7%D8%AA-%D9%84%D8%B4%D8%BA%D9%84-%D9%88%D8%B8%D8%A7%D8%A6%D9%81-%D8%A8%D9%88%D8%B2%D8%A7%D8%B1%D8%A9/7665975"},
        {"name": "المنصة الوطنية للتأهيل والتوظيف الحكومي", "url": "https://careers.gov.eg/"},
    ],
    "blocks": [
        {"t": "p", "x": "أطلق الجهاز المركزي للتنظيم والإدارة المنصة الوطنية للتأهيل والتوظيف الحكومي على الرابط careers.gov.eg، لتحل محل بوابة الوظائف الحكومية، وتنشر عليها إعلانات الوظائف الشاغرة في وحدات الجهاز الإداري للدولة، مع التقديم الإلكتروني ومتابعة مراحل المسابقة من التقديم حتى النتيجة والتظلم."},
        {"t": "p", "x": "المنصة مش مجرد واجهة جديدة لإعلانات الوظائف: الجهاز بيقول إن كل المسابقات اللي كانت بتتنشر على البوابة القديمة بقى لها مسار واحد عليها، ومنها الوظائف التخصصية التابعة لوزارة النقل اللي أُعلن اليوم عن إتاحة مواعيد وأماكن اختباراتها."},
        {"t": "h2", "x": "لو قدّمت قبل 20 ديسمبر"},
        {"t": "p", "x": "الجهاز أوضح إن من قدّم على مسابقات نُشرت على بوابة الوظائف الحكومية قبل 20 ديسمبر 2026 يقدر يستعلم عن موعد اختباره ونتيجته وموقف التظلم عبر المنصة الجديدة، وده بإدخال الرقم القومي ورقم التسجيل اللي حصل عليه وقت التقديم على البوابة القديمة."},
        {"t": "p", "x": "ونفس المسار متاح لمن لم يقدّم بعد على مسابقات أُعلنت قبل التاريخ ده: التقديم بقى من على المنصة الجديدة، وليس من البوابة القديمة."},
        {"t": "h2", "x": "وظائف وزارة النقل"},
        {"t": "p", "x": "أعلن الجهاز إتاحة الاستعلام عن موعد ومكان الاختبار للمتقدمين لشغل عدد من الوظائف التخصصية في جهات تابعة لوزارة النقل: الهيئة القومية لسكك حديد مصر، وجهاز تنظيم النقل البري الداخلي والدولي، والهيئة العامة للنقل النهري، والهيئة القومية للأنفاق، وقطاع النقل البحري."},
        {"t": "p", "x": "خطوات الاستعلام كما أعلنها الجهاز:"},
        {"t": "ul", "items": [
            "الدخول على المنصة الوطنية للتأهيل والتوظيف الحكومي من careers.gov.eg/portal.",
            "الضغط على «التقديم على الوظائف المتاحة».",
            "اختيار «تعيين وظائف تكرارية».",
            "الضغط على «الاستعلام عن طلب التوظيف».",
            "إدخال الرقم القومي ورقم التقديم.",
        ]},
        {"t": "p", "x": "وشدّد الجهاز على المتقدمين بالالتزام بالموعد والمكان المحددين لكل متقدم، وإحضار المستندات والأوراق المطلوبة حسب تعليمات كل إعلان، ومتابعة الصفحة الرسمية للجهاز على فيسبوك وموقع المنصة لأي تعليمات أو مستجدات خاصة بالمسابقة."},
        {"t": "h2", "x": "اللي محتاج تعرفه"},
        {"t": "p", "x": "المنصة هي القناة الرسمية الوحيدة المعلنة حاليًا لإعلانات الوظائف في الجهاز الإداري للدولة والتقديم عليها، وبالتالي أي رابط قديم على بوابة الوظائف الحكومية السابقة مش مصدر موثوق للمواعيد أو النتائج. ولو رقم التسجيل القديم ضاع، الجهاز بيوجّه المتقدمين لمتابعة صفحته الرسمية والمنصة للتعليمات، ولم يعلن عن رقم خدمة عملاء مخصص بديل."},
        {"t": "note", "x": "المعلومات من الجهاز المركزي للتنظيم والإدارة كما نقلتها الأهرام اليومي (21 ديسمبر 2026) واليوم السابع (23 ديسمبر 2026)، ومن صفحة المنصة careers.gov.eg التي تحققنا من عملها اليوم. الجهاز لم ينشر عدد الوظائف المتاحة في كل جهة ولا مواعيد نهائية للتقديم في هذا الإعلان، ولهذا لا نذكر أرقامًا أو تواريخ لم يعلنها. الصورة لمجمع التحرير الحكومي في القاهرة من ويكيميديا كومنز برخصة CC BY-SA 4.0، وهي صورة عامة لمبنى حكومي وليست مقر الجهاز المركزي للتنظيم والإدارة."},
    ],
}

os.makedirs("content/posts", exist_ok=True)
p = f"content/posts/{post['slug']}.json"
with open(p, "w", encoding="utf-8") as f:
    json.dump(post, f, ensure_ascii=False, indent=1)
print("wrote", p)

log = json.load(open("content/image-log.json", encoding="utf-8"))
log.append({
    "slug": post["slug"],
    "file": "gov-jobs-platform-dec23.webp",
    "what": "The Mogamma government services complex on Tahrir Square, Cairo",
    "source_page": "https://commons.wikimedia.org/wiki/File:Cairo_Mogamma_building_DSCF1980.jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Cairo%20Mogamma%20building%20DSCF1980.jpg?width=1600",
    "owner": "R Prazeres",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-23",
    "credit_line": "تصوير: R Prazeres / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "reuse_basis": "Free licence (CC BY-SA 4.0, own work). A real Egyptian government building, used to illustrate the state administrative apparatus that the jobs platform covers; the article note states it is not the Central Agency for Organization and Administration's own premises.",
    "changes": "Cropped from the 1920x1269 download to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
