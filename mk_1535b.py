import json, os
from PIL import Image

im = Image.open("/tmp/cu.jpg").convert("RGB")
w, h = im.size
target = 1200 / 675
if w / h > target:
    nw = int(h * target); left = (w - nw) // 2; box = (left, 0, left + nw, h)
else:
    nh = int(w / target); top = (h - nh) // 2; box = (0, top, w, top + nh)
out = im.crop(box).resize((1200, 675), Image.LANCZOS)
out.save("static/img/economic-transformation-2030-dec24.webp", "WEBP", quality=86, method=6)
out.save("/tmp/economic-transformation-2030-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, box)

post = {
    "slug": "economic-transformation-program-2030-dec24",
    "title": "مدبولي يعلن مستهدفات التحول الاقتصادي 2027-2030: نمو 7% وتضخم 7% وبطالة 5.5%",
    "kicker": "اقتصاد",
    "category": "economy",
    "published": "2026-12-24T15:35:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "رئيس الوزراء مصطفى مدبولي أعلن من جامعة القاهرة التفاصيل النهائية للبرنامج الوطني للتحول الاقتصادي 2027-2030 تحت عنوان «المواطن أولًا والقادم أفضل لكل المصريين»، بمستهدفات تشمل رفع النمو من 5.1% في العام المالي الماضي إلى 5.4% ثم 7% بحلول 2030، وخفض التضخم إلى 7% والبطالة إلى 5.5%، ورفع الاستثمار الكلي من 12.7% إلى 20%، ومدفوعات الفوائد من 68% من الإيرادات إلى 43%، والحيز المالي من 2.3 إلى 4.8 تريليون جنيه.",
    "tags": ["البرنامج الوطني للتحول الاقتصادي", "مدبولي", "النمو الاقتصادي", "التضخم", "2030"],
    "image": "/static/img/economic-transformation-2030-dec24.webp",
    "image_alt": "مبنى جامعة القاهرة وقاعة الاحتفالات من الشارع",
    "image_credit": "تصوير: HudaKhalil wiki / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "بوابة الشروق", "url": "https://www.shorouknews.com/news/view.aspx?cdate=24122026&id=c2590080-41ec-4569-b09d-7cb4600a5933"},
        {"name": "فيتو", "url": "https://www.vetogate.com/5797994"},
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4447097"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلن رئيس مجلس الوزراء مصطفى مدبولي، اليوم الخميس من جامعة القاهرة، التفاصيل النهائية للبرنامج الوطني للتحول الاقتصادي للفترة 2027-2030، تحت عنوان «المواطن أولًا والقادم أفضل لكل المصريين»، ومعه مجموعة من المستهدفات الكمية حتى 2030."},
        {"t": "h2", "x": "الأرقام المستهدفة"},
        {"t": "ul", "items": [
            "النمو الاقتصادي: من 5.1% في العام المالي الماضي إلى 5.4% في العام الحالي، ثم نحو 7% بحلول 2030.",
            "التضخم: من 13.5% إلى 14% حاليًا إلى 7%.",
            "البطالة: إلى 5.5%.",
            "الاستثمار الكلي: من 12.7% إلى نحو 20%.",
            "مساهمة القطاع الخاص في الاستثمارات: من 58% إلى 67%.",
            "الإيرادات الضريبية: من 13% إلى 15% من الناتج المحلي الإجمالي.",
            "عجز الحساب الجاري: من 5.1% إلى 2.3%.",
            "مدفوعات الفوائد: من 68% من الإيرادات إلى 43%.",
            "الحيز المالي للحكومة: من 2.3 تريليون جنيه في العام المالي المنقضي إلى 4.8 تريليون جنيه بحلول 2029/2030.",
        ]},
        {"t": "p", "x": "وقال مدبولي إن خفض مدفوعات الفوائد هو المفتاح لتحويل موارد الموازنة إلى الصحة والتعليم والحماية الاجتماعية والإسكان والصرف الصحي، وإن البرنامج يستهدف توجيه الاستثمارات وحوكمة أولويات التنمية البشرية في الخطة الاستثمارية إلى نحو 2.5 تريليون جنيه."},
        {"t": "p", "x": "وفي معرض حديثه عن مستهدف النمو، قال: «لولا هذه الأزمات العالمية غير المسبوقة كنا تجاوزنا حتى الـ7 والـ8% بمنتهى السهولة»، بحسب ما نقله فيتو."},
        {"t": "h2", "x": "خلفية البرنامج"},
        {"t": "p", "x": "البرنامج يأتي تنفيذًا لتوصيات ومخرجات «منتدى مصر 2026» وتوجيهات الرئيس عبد الفتاح السيسي بشأن الانتقال من مرحلة الإصلاح إلى التحول الاقتصادي، ويستند إلى ثلاثة مرتكزات: ترسيخ الاستقرار الاقتصادي وجودة النمو، وتمكين القطاع الخاص وزيادة مساهمته في النمو والإنتاجية، وتحسين جودة حياة المواطنين."},
        {"t": "p", "x": "واختيرت جامعة القاهرة لاستضافة الإعلان، وقال مدبولي إن ذلك تقديرًا لمكانتها العلمية والثقافية ودورها كإحدى أبرز القوى الناعمة المصرية."},
        {"t": "note", "x": "المستهدفات والأرقام من كلمة رئيس الوزراء كما نقلتها بوابة الشروق وفيتو والمصري اليوم، 24 ديسمبر 2026. هذه مستهدفات معلنة وليست نتائج محققة، ولم تكن الحكومة نشرت وقت إعلان هذا التقرير جدولًا زمنيًا لكل مؤشر أو النص الكامل للبرنامج، ولهذا لا نضيف تقديرات من عندنا. الصورة لمبنى جامعة القاهرة، تصوير HudaKhalil wiki، من ويكيميديا كومنز برخصة CC BY-SA 4.0."},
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
    "file": "economic-transformation-2030-dec24.webp",
    "what": "The Cairo University campus and its clock tower seen from the street",
    "source_page": "https://commons.wikimedia.org/wiki/File:Cairo_UniversityHK.jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Cairo_UniversityHK.jpg",
    "owner": "HudaKhalil wiki",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-24",
    "reuse_basis": "Free licence (CC BY-SA 4.0, own work). Cairo University is where the programme was announced, so the photograph records the venue; it does not show the event itself.",
    "changes": "Cropped from the 4032x2268 original to a 1200x675 frame and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
