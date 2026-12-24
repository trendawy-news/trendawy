import json, os
from PIL import Image

im = Image.open("/tmp/egp.jpg").convert("RGB")
w, h = im.size
nw = int(h * 1200 / 675)
left = (w - nw) // 2
out = im.crop((left, 0, left + nw, h)).resize((1200, 675), Image.LANCZOS)
out.save("static/img/pension-minimum-2080-dec24.webp", "WEBP", quality=88, method=6)
out.save("/tmp/pension-minimum-2080-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, nw)

post = {
    "slug": "pension-minimum-2080-dec24",
    "title": "الحد الأدنى للمعاش يرتفع إلى 2080 جنيهًا.. ولا يعني زيادة 325 جنيهًا لكل صاحب معاش حالي",
    "kicker": "معاشات",
    "category": "economy",
    "published": "2026-12-24T13:45:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "الهيئة القومية للتأمين الاجتماعي رفعت الحد الأدنى للمعاش إلى 2080 جنيهًا بدلًا من 1755 جنيهًا، والحد الأقصى من 13360 إلى 15480 جنيهًا، وأجر الاشتراك التأميني من 2700 إلى 3200 جنيهًا كحد أدنى ومن 16700 إلى 19300 جنيهًا كحد أقصى، تطبيقًا من يناير 2027. التعديل يسري على المعاشات المستحقة من ذلك التاريخ، ولا يعني إضافة 325 جنيهًا لكل صاحب معاش حالي، فزيادتهم السنوية تحكمها المادة 35 من قانون التأمينات: أول يوليو من كل عام وبحد أقصى 15%.",
    "tags": ["المعاشات", "التأمين الاجتماعي", "الحد الأدنى للمعاش", "أجر الاشتراك", "يناير 2027"],
    "image": "/static/img/pension-minimum-2080-dec24.webp",
    "image_alt": "ورقة فئة 200 جنيه من البنك المركزي المصري",
    "image_credit": "تصوير: Szajci / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "sources": [
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4445836"},
        {"name": "القاهرة مباشر", "url": "https://www.cairomubasher.com/282914"},
        {"name": "بوابة الأهرام", "url": "https://gate.ahram.org.eg/News/5969182.aspx"},
    ],
    "blocks": [
        {"t": "p", "x": "رفعت الهيئة القومية للتأمين الاجتماعي الحد الأدنى للمعاش إلى 2080 جنيهًا شهريًا بدلًا من 1755 جنيهًا، بزيادة 325 جنيهًا، ضمن تعديلات على الحدود التأمينية تطبق من يناير 2027، بحسب ما نقله المصري اليوم والقاهرة مباشر عن إعلان الهيئة ورئيسها اللواء جمال عوض."},
        {"t": "h2", "x": "الأرقام الجديدة"},
        {"t": "ul", "items": [
            "الحد الأدنى للمعاش: من 1755 إلى 2080 جنيهًا شهريًا.",
            "الحد الأقصى للمعاش: من 13360 إلى 15480 جنيهًا.",
            "الحد الأدنى لأجر الاشتراك التأميني: من 2700 إلى 3200 جنيهًا.",
            "الحد الأقصى لأجر الاشتراك التأميني: من 16700 إلى 19300 جنيهًا.",
        ]},
        {"t": "h2", "x": "مين اللي هيستفيد؟"},
        {"t": "p", "x": "الأهم في التعديل هو من يشمله: الحدود الجديدة تسري على حالات استحقاق المعاش اعتبارًا من يناير 2027، أي المعاشات الجديدة التي تُسوّى بعد هذا التاريخ، ولا تعني أن كل من يستلم معاشًا اليوم سيحصل على 325 جنيهًا إضافية."},
        {"t": "p", "x": "زيادة أصحاب المعاشات الحاليين لها مسار مختلف، تحكمه المادة 35 من قانون التأمينات الاجتماعية والمعاشات رقم 148 لسنة 2019: زيادة سنوية تسري من أول يوليو من كل عام، وفق معدل التضخم وبحد أقصى 15%."},
        {"t": "p", "x": "رفع أجر الاشتراك التأميني بدوره لا يزيد معاشات الحاليين، لكنه يرفع قيمة معاشات المؤمن عليهم عند انتهاء خدمتهم، لأن التسوية تُحسب على أساس الأجر والحدود السارية في فترة الاشتراك."},
        {"t": "p", "x": "وقالت القاهرة مباشر إن الهيئة تعمل على إعداد بيان رسمي بتفاصيل التعديلات والفئات المستفيدة وآليات التطبيق، بهدف إنهاء حالة الالتباس حول استفادة أصحاب المعاشات الحاليين من الزيادة."},
        {"t": "note", "x": "الأرقام والتطبيق من يناير 2027 من إعلان الهيئة القومية للتأمين الاجتماعي ورئيسها اللواء جمال عوض، كما نقله المصري اليوم والقاهرة مباشر (21 و23 ديسمبر 2026)، ومن تصريح سابق لرئيس الهيئة نقلته بوابة الأهرام. تاريخ التطبيق مذكور في المتن لا في العنوان، لأن البيان الرسمي التفصيلي الذي أعلنت الهيئة أنها تعدّه لم يكن منشورًا وقت النشر. الصورة ورقة فئة 200 جنيه، تصوير Szajci، من ويكيميديا كومنز برخصة CC BY-SA 3.0."},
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
    "file": "pension-minimum-2080-dec24.webp",
    "what": "The reverse of the Egyptian 200-pound banknote",
    "source_page": "https://commons.wikimedia.org/wiki/File:EGP_200_Pounds_Apr_2007_(Back).jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/1/1c/EGP_200_Pounds_Apr_2007_%28Back%29.jpg",
    "owner": "Szajci",
    "licence": "CC BY-SA 3.0",
    "retrieved": "2026-12-24",
    "credit_line": "تصوير: Szajci / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "reuse_basis": "Free licence (CC BY-SA 3.0). Real scan of Egyptian currency, used because the story is about pension amounts in pounds; the only clean publisher photograph available for this story carried the outlet's watermark and was rejected.",
    "changes": "Centre-cropped from the 700x313 scan to a 1200x675 frame and upscaled, then converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
