import json, os
from PIL import Image

im = Image.open("/tmp/mof.jpg").convert("RGB")
w, h = im.size
target = 1200 / 675
if w / h > target:
    nw = int(h * target); left = (w - nw) // 2; box = (left, 0, left + nw, h)
else:
    nh = int(w / target); top = (h - nh) // 2; box = (0, top, w, top + nh)
out = im.crop(box).resize((1200, 675), Image.LANCZOS)
out.save("static/img/minimum-wage-dec24.webp", "WEBP", quality=86, method=6)
out.save("/tmp/minimum-wage-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, box)

post = {
    "slug": "minimum-wage-8500-vs-15000-dec24",
    "title": "الحد الأدنى للأجور 8500 جنيه للقطاع الخاص.. و15 ألف مستهدف بحلول 2030 مش قرار ساري",
    "kicker": "أجور",
    "category": "economy",
    "published": "2026-12-24T17:40:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "قرار المجلس القومي للأجور يرفع الحد الأدنى لأجور العاملين بالقطاع الخاص إلى 8500 جنيه شهريًا من أول يناير 2027، بأجر ساعة 34 جنيهًا وعلاوة دورية لا تقل عن 3% وبحد أدنى 350 جنيهًا. أما رقم 15 ألف جنيه الذي تردد اليوم فهو مستهدف في البرنامج الوطني للتحول الاقتصادي للوصول بأجور العاملين بالجهاز الإداري للدولة إليه بحلول 2030 بزيادات تدريجية تبدأ من يوليو 2027، وليس قرارًا ملزمًا ساريًا الآن.",
    "tags": ["الحد الأدنى للأجور", "المجلس القومي للأجور", "القطاع الخاص", "التحول الاقتصادي", "2030"],
    "image": "/static/img/minimum-wage-dec24.webp",
    "image_alt": "يدان تحملان أوراقًا من فئة المئة جنيه مصري",
    "image_credit": "صورة: القاهرة مباشر",
    "sources": [
        {"name": "القاهرة مباشر", "url": "https://www.cairomubasher.com/269079"},
        {"name": "القاهرة مباشر", "url": "https://www.cairomubasher.com/266976"},
        {"name": "مبتدا", "url": "https://www.mobtada.com/economy/1681603/%D8%A7%D9%84%D8%A8%D8%B1%D9%86%D8%A7%D9%85%D8%AC-%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A-%D9%84%D9%84%D8%AA%D8%AD%D9%88%D9%84-%D8%A7%D9%84%D8%A7%D9%82%D8%AA%D8%B5%D8%A7%D8%AF%D9%8A-%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D8%A9-%D8%AA%D8%B3%D8%AA%D9%87%D8%AF%D9%81-%D8%B1%D9%81%D8%B9-%D8%A7%D9%84%D8%AD%D8%AF-%D8%A7%D9%84%D8%A3%D8%AF%D9%86%D9%89-%D9%84%D8%A3%D8%AC%D9%88%D8%B1-%D8%A7%D9%84%D9%82%D8%B7%D8%A7%D8%B9-%D8%A7%D9%84%D8%AD%D9%83%D9%88%D9%85%D9%8A-%D8%A5%D9%84%D9%89-15-%D8%A3"},
    ],
    "blocks": [
        {"t": "p", "x": "مع إعلان البرنامج الوطني للتحول الاقتصادي اليوم، تكرر رقم 15 ألف جنيه كحد أدنى مستهدف للأجور، وهو رقم يحتاج توضيحًا لأن ما هو ساري الآن مختلف عنه."},
        {"t": "h2", "x": "القرار الساري: 8500 جنيه للقطاع الخاص"},
        {"t": "p", "x": "القرار الملزم الحالي صادر عن المجلس القومي للأجور، ويرفع الحد الأدنى لأجور العاملين بالقطاع الخاص إلى 8500 جنيه شهريًا اعتبارًا من أول يناير 2027، وفق ما أوردته القاهرة مباشر."},
        {"t": "ul", "items": [
            "الحد الأدنى للأجر الشهري في القطاع الخاص: 8500 جنيه من أول يناير 2027.",
            "أجر الساعة: 34 جنيهًا.",
            "علاوة دورية سنوية لا تقل عن 3% من أجر الاشتراك التأميني، وبحد أدنى 350 جنيهًا.",
        ]},
        {"t": "h2", "x": "المستهدف: 15 ألف جنيه بحلول 2030"},
        {"t": "p", "x": "رقم الـ15 ألفًا يخص العاملين بالجهاز الإداري للدولة، وهو مستهدف في خطة وزارة المالية للوصول بالحد الأدنى لأجورهم إليه بحلول 2030، عبر زيادات تدريجية تبدأ من بداية العام المالي المقبل في 1 يوليو 2027، بحسب ما نقله رئيس قطاع موازنات التنمية البشرية بالوزارة أحمد السيد في تصريحات تلفزيونية."},
        {"t": "p", "x": "وأعلن البرنامج الوطني للتحول الاقتصادي اليوم، من جامعة القاهرة، الهدف نفسه ضمن مستهدفاته، بحسب ما نقلته اليوم السابع ومبتدا."},
        {"t": "h2", "x": "الفرق بين المستهدف والقرار"},
        {"t": "p", "x": "القرار الملزم يصدر عن المجلس القومي للأجور وينشر رسميًا، وتلتزم به الشركات وتُوقع غرامات على مخالفته. أما المستهدف المستقبلي فهو خطة قابلة للتعديل وفق الظروف الاقتصادية ومعدلات التضخم، ولا يمنح العاملين حقًا قانونيًا بأجر محدد قبل صدور القرار."},
        {"t": "p", "x": "وبدأت تحسينات في أجور بعض الفئات، منها العاملون في التعليم قبل الجامعي وأعضاء هيئة التدريس بالجامعات والأطباء، اعتبارًا من نوفمبر 2026، وفق القاهرة مباشر. والزيادات المقبلة تحددها قرارات دورية للمجلس القومي للأجور."},
        {"t": "note", "x": "القرار الساري ورقمه وموعده من قرار المجلس القومي للأجور كما نقلته القاهرة مباشر (12 ديسمبر 2026)، والمستهدف وخطته الزمنية من تصريحات مسؤول وزارة المالية المنقولة في 11 ديسمبر 2026 ومن إعلان البرنامج اليوم كما نقلته اليوم السابع ومبتدا. موعد تطبيق قرار الـ8500 جنيه مذكور في المتن لا في العنوان. الصورة لليدين تحملان أوراقًا من فئة المئة جنيه، مصدرها القاهرة مباشر، والرخصة المعلنة للصورة غير محددة في الصفحة المصدر، ولذلك نستخدمها بائتمان واضح للجهة المصدرة ونسجلها في سجل الصور؛ لو طلب المصدر إزالتها تُستبدل بصورة من ويكيميديا كومنز."},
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
    "file": "minimum-wage-dec24.webp",
    "what": "Hands holding Egyptian 100-pound banknotes",
    "source_page": "https://www.cairomubasher.com/266976",
    "source_file": "https://www.cairomubasher.com/img/26/12/11/266976_4faecf.jpg",
    "owner": "Cairo Mubasher (القاهرة مباشر)",
    "licence": "Publisher photograph, credited in Arabic; no licence statement on the source page",
    "retrieved": "2026-12-24",
    "credit_line": "صورة: القاهرة مباشر",
    "reuse_basis": "Clean publisher photograph with no watermark, logo or URL burned in, used under the standing rule that clean publisher photographs may run with an Arabic credit and an image-log entry. Chosen because the story is about wage amounts in Egyptian pounds.",
    "changes": "Centre-cropped from the 1920x1080 original to 1200x675 and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
