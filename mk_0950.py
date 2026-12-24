import json, os
from PIL import Image

im = Image.open("/tmp/azhar.jpg").convert("RGB")
w, h = im.size
target = 1200 / 675
if w / h > target:
    nw = int(h * target)
    left = (w - nw) // 2
    box = (left, 0, left + nw, h)
else:
    nh = int(w / target)
    top = (h - nh) // 2
    box = (0, top, w, top + nh)
out = im.crop(box).resize((1200, 675), Image.LANCZOS)
out.save("static/img/azhar-teachers-result-dec24.webp", "WEBP", quality=85, method=6)
out.save("/tmp/azhar-teachers-result-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, "box", box)

post = {
    "slug": "azhar-teachers-result-dec24",
    "title": "نتيجة مسابقة 8 آلاف معلم مساعد لغة عربية بالأزهر ظهرت.. وخطوات الاستعلام والتظلم",
    "kicker": "وظائف",
    "category": "economy",
    "published": "2026-12-24T09:50:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "الجهاز المركزي للتنظيم والإدارة أتاح الاستعلام عن نتيجة الامتحان الإلكتروني لمسابقة التعاقد على 8 آلاف وظيفة معلم مساعد لغة عربية بالأزهر الشريف، للمراحل الابتدائية والإعدادية والثانوية، عبر المنصة الوطنية للتأهيل والتوظيف الحكومي careers.gov.eg بالرقم القومي ورقم التقديم. وأعلن الجهاز أن التظلمات تُقدَّم إلكترونيًا عبر المنصة نفسها لمدة أسبوعين تبدأ اليوم الخميس 24 ديسمبر.",
    "tags": ["الأزهر", "معلم مساعد", "التنظيم والإدارة", "نتيجة المسابقة", "التظلمات"],
    "image": "/static/img/azhar-teachers-result-dec24.webp",
    "image_alt": "جامع الأزهر الشريف في القاهرة",
    "image_credit": "تصوير: Ahmedalbadawy / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "بوابة أخبار اليوم", "url": "https://akhbarelyom.com/news/newdetails/4927538/1/%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%86%D8%AA%D9%8A%D8%AC%D8%A9-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%B9%D9%84%D8%A7%D9%85-%D8%B9%D9%86-%D9%86%D8%AA%D9%8A%D8%AC%D8%A9-%D9%85%D8%B3%D8%A7%D8%A8%D9%82%D8%A9-%D8%A7%D9%84%D8%A3%D8%B2%D9%87%D8%B1"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D9%86%D8%AA%D9%8A%D8%AC%D8%A9-%D9%85%D8%B3%D8%A7%D8%A8%D9%82%D8%A9-8-%D8%A2%D9%84%D8%A7%D9%81-%D9%85%D8%B9%D9%84%D9%85-%D9%85%D8%B3%D8%A7%D8%B9%D8%AF-%D9%84%D8%BA%D8%A9-%D8%B9%D8%B1%D8%A8%D9%8A%D8%A9-%D8%A8%D8%A7%D9%84%D8%A3%D8%B2%D9%87%D8%B1-%D8%B1%D8%A7%D8%A8%D8%B7/7666631"},
        {"name": "المنصة الوطنية للتأهيل والتوظيف الحكومي", "url": "https://careers.gov.eg/"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلن الجهاز المركزي للتنظيم والإدارة إتاحة الاستعلام عن نتيجة الامتحان الإلكتروني للمتقدمين في مسابقة التعاقد لشغل 8 آلاف وظيفة معلم مساعد لغة عربية بالأزهر الشريف، للمراحل التعليمية الابتدائية والإعدادية والثانوية، عبر المنصة الوطنية للتأهيل والتوظيف الحكومي."},
        {"t": "p", "x": "الاستعلام متاح بالرقم القومي ورقم التقديم، وهما الرقمان اللذان حصل عليهما المتقدم وقت التقديم على المسابقة."},
        {"t": "h2", "x": "خطوات الاستعلام"},
        {"t": "ul", "items": [
            "الدخول على المنصة الوطنية للتأهيل والتوظيف الحكومي من careers.gov.eg.",
            "الضغط على «التقديم على الوظائف المتاحة».",
            "اختيار «تعيين وظائف تكرارية».",
            "الضغط على «اضغط هنا» ثم «الاستعلام عن طلب التوظيف».",
            "إدخال الرقم القومي ورقم التقديم.",
        ]},
        {"t": "h2", "x": "التظلمات"},
        {"t": "p", "x": "الجهاز أعلن أن من يرغب في التظلم من النتيجة يقدّم تظلمه إلكترونيًا عبر المنصة ذاتها، لمدة أسبوعين تبدأ اليوم الخميس 24 ديسمبر، بحسب ما نقلته بوابة أخبار اليوم واليوم السابع عن إعلان الجهاز."},
        {"t": "p", "x": "والمسابقة كانت لشغل وظائف معلم مساعد لغة عربية بالأزهر الشريف بالتعاقد، على ثلاث مراحل تعليمية، والامتحان كان إلكترونيًا."},
        {"t": "p", "x": "المنصة الوطنية للتأهيل والتوظيف الحكومي حلت محل بوابة الوظائف الحكومية، وبقت هي القناة الرسمية للاستعلام عن مواعيد الامتحانات والنتائج وموقف التظلمات في المسابقات التي أُعلنت قبل 20 ديسمبر 2026، ولهذا أي متابعة من روابط البوابة القديمة مش مضمونة."},
        {"t": "note", "x": "المعلومات من إعلان الجهاز المركزي للتنظيم والإدارة كما نقلته بوابة أخبار اليوم (23 ديسمبر 2026) واليوم السابع، ومن صفحة المنصة careers.gov.eg. مدة التظلمات (أسبوعان تبدأ 24 ديسمبر) واردة في الإعلان المنقول عن الجهاز ولم نعثر عليها منشورة كنص على صفحة المنصة وقت النشر، ولهذا ذكرناها في المتن منسوبة للإعلان ولم نضعها في العنوان. الصورة لجامع الأزهر من ويكيميديا كومنز برخصة CC BY-SA 4.0."},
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
    "file": "azhar-teachers-result-dec24.webp",
    "what": "The Al-Azhar Mosque in Cairo",
    "source_page": "https://commons.wikimedia.org/wiki/File:Al-Azhar_Mosque_01.jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/2/26/Al-Azhar_Mosque_01.jpg",
    "owner": "Ahmedalbadawy",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-24",
    "credit_line": "تصوير: Ahmedalbadawy / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "reuse_basis": "Free licence (CC BY-SA 4.0, own work). A real photograph of Al-Azhar, the institution the teaching competition belongs to; it does not depict the exam or the applicants.",
    "changes": "Cropped from the 1500x829 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
