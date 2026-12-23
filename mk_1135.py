import json, os
from PIL import Image

im = Image.open("/tmp/mof.jpg").convert("RGB")
im.resize((1200, 675), Image.LANCZOS).save("static/img/tax-season-dec23.webp", "WEBP", quality=85, method=6)
im.resize((1200, 675), Image.LANCZOS).save("/tmp/tax-season-dec23.jpg", "JPEG", quality=90)
print("img ok")

posts = []

posts.append({
    "slug": "tax-filing-season-2027-dec23",
    "title": "الضرائب: موسم الإقرارات يبدأ أول يناير.. 31 مارس للأفراد و30 أبريل للشركات",
    "kicker": "ضرائب",
    "category": "economy",
    "published": "2026-12-23T11:35:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "مصلحة الضرائب المصرية أعلنت بدء موسم تقديم إقرارات 2026 إلكترونيًا من أول يناير 2027، حتى 31 مارس للأشخاص الطبيعيين، وحتى 30 أبريل للأشخاص الاعتبارية أو خلال أربعة أشهر من انتهاء السنة المالية للشركة. ورئيس المصلحة رشا عبد العال أعلنت فرق دعم في كل المراكز والمأموريات وندوات مجانية يومية وخطًا ساخنًا 16395.",
    "tags": ["مصلحة الضرائب", "الإقرار الضريبي", "الضرائب", "الممولون", "السنة المالية"],
    "image": "/static/img/tax-season-dec23.webp",
    "image_alt": "مبنى وزارة المالية في العاصمة الإدارية الجديدة بواجهة حجرية ونوافذ زجاجية وحديقة أمامه",
    "image_credit": "تصوير: Abdelrhman 1990 / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "جريدة المال", "url": "https://almalnews.com/2155772/%D8%A7%D9%84%D8%B6%D8%B1%D8%A7%D8%A6%D8%A8-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%A5%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-2026-%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D9%8B%D8%A7-1%D9%8A%D9%86%D8%A7%D9%8A%D8%B1-%D9%84%D9%84%D8%A3%D9%81%D8%B1%D8%A7%D8%AF/"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D8%A7%D9%84%D8%B6%D8%B1%D8%A7%D8%A6%D8%A8-%D8%A8%D8%AF%D8%A1-%D9%85%D9%88%D8%B3%D9%85-%D8%AA%D9%82%D8%AF%D9%8A%D9%85-%D8%A7%D9%84%D8%A5%D9%82%D8%B1%D8%A7%D8%B1%D8%A7%D8%AA-%D8%A7%D9%84%D8%B6%D8%B1%D9%8A%D8%A8%D9%8A%D8%A9-%D8%B9%D9%86-%D8%B9%D8%A7%D9%85-2026-%D9%81%D9%8A/7665599"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلنت مصلحة الضرائب المصرية بدء موسم تقديم الإقرارات الضريبية عن عام 2026 إلكترونيًا من أول يناير 2027، على أن يستمر حتى 31 مارس 2027 للأشخاص الطبيعيين (الأفراد)، وحتى 30 أبريل 2027 للأشخاص الاعتبارية (الشركات)، أو خلال أربعة أشهر من انتهاء السنة المالية للشركة."},
        {"t": "p", "x": "وقالت رشا عبد العال، رئيس المصلحة، إن الاستعدادات لاستقبال الموسم إلكترونيًا انتهت، مع خطة للدعم الفني والتوعية، تنفيذًا لتوجيهات وزير المالية أحمد كجوك بالتيسير على الممولين."},
        {"t": "h2", "x": "المواعيد"},
        {"t": "ul", "items": [
            "بداية الموسم: 1 يناير 2027.",
            "الأشخاص الطبيعيون (الأفراد): حتى 31 مارس 2027.",
            "الأشخاص الاعتبارية (الشركات): حتى 30 أبريل 2027، أو خلال أربعة أشهر من انتهاء السنة المالية للشركة.",
        ]},
        {"t": "h2", "x": "الدعم الفني والقنوات"},
        {"t": "p", "x": "بحسب رئيس المصلحة، جرى تخصيص فرق دعم فني مدربة داخل جميع المراكز والمأموريات الضريبية، وإيفاد لجان متخصصة إلى النقابات المهنية والغرف التجارية والاتحادات ومؤسسات المجتمع المدني، مع ندوات توعوية مجانية يومية تُعلن مواعيدها وروابطها على موقع المصلحة وصفحاتها الرسمية. ويقدم مركز دعم التحول الرقمي بمبنى الخزانة العامة في لاظوغلي الدعم الفني وحل المشكلات التقنية، ويتلقى مركز الاتصالات المتكامل الاستفسارات على الخط الساخن 16395."},
        {"t": "h2", "x": "من أي بوابة يقدم إقراره؟"},
        {"t": "p", "x": "الممولون التابعون لمركزي أول وثانِ كبار الممولين، ومركز كبار المهن الحرة بالقاهرة، ومركز كبار ومتوسطي وجه بحري بالإسكندرية، ومركز كبار ومتوسطي وجه قبلي بالغردقة، ومركزي أول وثانِ متوسطي الممولين، يقدمون إقراراتهم عبر منظومة الأعمال الضريبية الرئيسية الجديدة على موقع المصلحة www.eta.gov.eg، وتشمل المنظومة نفسها ممولي المناطق المدمجة في مناطق القاهرة أول وثانِ وثالث ورابع، ومنطقة ضرائب القليوبية، ومنطقة ضرائب الجيزة أول. أما باقي الممولين فيستمرون في التقديم عبر البوابة الإلكترونية للخدمات الضريبية https://eservice.incometax.gov.eg/etax."},
        {"t": "note", "x": "المواعيد والقنوات ونقاط الدعم من تصريحات رئيس مصلحة الضرائب المصرية رشا عبد العال المنشورة في جريدة المال واليوم السابع صباح 23 ديسمبر 2026. لم يتضمن الإعلان أرقامًا عن عدد الممولين أو عن غرامات التأخير، ولم نضف شيئًا من خارجه. الصورة لمبنى وزارة المالية في العاصمة الإدارية الجديدة من ويكيميديا كومنز برخصة CC BY-SA 4.0، والمصلحة تتبع الوزارة."},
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
    "slug": "tax-filing-season-2027-dec23",
    "file": "tax-season-dec23.webp",
    "what": "The Ministry of Finance building in the New Administrative Capital, with its stone facade, glass windows and the garden in front",
    "source_page": "https://commons.wikimedia.org/wiki/File:Ministry_of_Finance_(Egypt).jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Ministry%20of%20Finance%20(Egypt).jpg?width=1600",
    "owner": "Abdelrhman 1990",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-23",
    "credit_line": "تصوير: Abdelrhman 1990 / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "reuse_basis": "Free licence (CC BY-SA 4.0, own work); a real photograph of the ministry the Tax Authority reports to, since no free photograph of the Tax Authority building itself exists on Commons.",
    "changes": "Resized from the 1920x1080 original to 1200x675 and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
