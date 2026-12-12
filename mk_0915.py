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

webp("/downloads/alex1.jpg", "static/img/egypt-weather-depression-dec12.webp")
webp("/downloads/netflix_hq.jpg", "static/img/netflix-world-cup-rights.webp")

posts = []

posts.append({
 "slug": "egypt-weather-depression-dec12",
 "title": "الأرصاد: هدوء السبت والأحد.. ومنخفض متعمق يضرب البلاد منتصف الأسبوع بأمطار ورياح وأتربة",
 "kicker": "طقس", "category": "trends", "published": "2026-12-12T09:25:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "هيئة الأرصاد: تحسن في الطقس السبت بارتفاع يصل إلى 4 درجات واستقرار الأحد والاثنين، ثم منخفض جوي متعمق يبدأ الثلاثاء ويشتد الأربعاء والخميس برياح مثيرة للأتربة وأمطار وانخفاض ملحوظ في الحرارة، وشبورة كثيفة صباحًا على شمال البلاد حتى القاهرة.",
 "tags": ["الطقس", "منخفض جوي", "الأرصاد"],
 "image": "/static/img/egypt-weather-depression-dec12.webp",
 "image_alt": "كورنيش الإسكندرية على البحر المتوسط في يوم صافٍ، صورة من أرشيف المنطقة التي تتعرض للأمطار",
 "image_credit": "تصوير: Vyacheslav Argenberg / ويكيميديا كومنز — رخصة CC BY 4.0",
 "sources": [
  {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4435350"},
  {"name": "العربية", "url": "https://www.alarabiya.net/arab-and-world/egypt/2026/12/11/%D8%A8%D8%B9%D8%AF-%D9%85%D9%88%D8%AC%D8%A9-%D9%85%D9%86-%D8%A7%D9%84%D8%AA%D9%82%D9%84%D8%A8%D8%A7%D8%AA-%D8%A7%D9%84%D8%AC%D9%88%D9%8A%D8%A9-%D9%85%D9%86%D8%AE%D9%81%D8%B6-%D8%AC%D9%88%D9%8A-%D9%8A%D8%B6%D8%B1%D8%A8-%D9%85%D8%B5%D8%B1-%D8%A7%D9%84%D8%A7%D8%B3%D8%A8%D9%88%D8%B9-%D8%A7%D9%84%D9%85%D9%82%D8%A8%D9%84"},
  {"name": "بوابة الأهرام", "url": "https://gate.ahram.org.eg/News/6030929.aspx"}],
 "blocks": [
  {"t": "p", "x": "توقعت الهيئة العامة للأرصاد الجوية استمرار التحسن في حالة الطقس السبت، وارتفاع درجات الحرارة بقيم تصل إلى 4 درجات مقارنة بالأيام الماضية لتقترب من معدلاتها الطبيعية لهذا الوقت من العام، مع استقرار الأحد والاثنين، بحسب المصري اليوم."},
  {"t": "p", "x": "لكن الأقمار الصناعية رصدت منخفضًا جويًا يبدأ تأثيره من الثلاثاء ويزداد عمقًا وتأثيرًا يومي الأربعاء والخميس، يصاحبه نشاط قوي للرياح قد يكون مثيرًا للأتربة والرمال، وأمطار مؤثرة على بعض المحافظات، وانخفاض ملحوظ في درجات الحرارة."},
  {"t": "h2", "x": "أمطار قد تصل إلى القاهرة الكبرى"},
  {"t": "p", "x": "وقالت العربية نقلًا عن الأرصاد إن المنخفض متعمق في طبقات الجو العليا، وإن حالة عدم الاستقرار تصاحبه أمطار متفاوتة الشدة قد تصل إلى رعدية خاصة على المناطق الساحلية، مع إمكانية امتدادها إلى القاهرة الكبرى، وإن الحالة قد تستمر حتى الجمعة."},
  {"t": "h2", "x": "شبورة كثيفة صباحًا"},
  {"t": "p", "x": "من الظواهر المؤثرة أيضًا الشبورة المائية التي قد تكون كثيفة أحيانًا من الثالثة إلى التاسعة صباحًا على مناطق من شمال البلاد حتى القاهرة الكبرى وشمال الصعيد ووسط سيناء ومدن القناة، ما يخفض مستوى الرؤية الأفقية على الطرق بين قائدي السيارات."},
  {"t": "h2", "x": "ماذا حدث هذا الأسبوع"},
  {"t": "p", "x": "جاء التحذير بعد أمطار غزيرة على عدة محافظات دفعت الأزهر وبعض الجهات الحكومية إلى تعطيل الدراسة الخميس في محافظات منها الإسكندرية ودمياط والبحيرة وشمال سيناء، بحسب العربية. وكانت الأرصاد أشارت في بيان سابق إلى احتمال عودة تأثير الموجة الباردة في النصف الثاني من الأسبوع المقبل بمنخفض قطبي آخر، وفق توقعات أولية، بحسب بوابة الأهرام."},
  {"t": "note", "x": "التوقعات كما نقلتها المصري اليوم والعربية وبوابة الأهرام عن الهيئة العامة للأرصاد الجوية، والمواعيد تقديرية وقابلة للتحديث وتعلن الهيئة تفاصيلها تباعًا. صورة المقال لكورنيش الإسكندرية من ويكيميديا كومنز، وليست من حالة الطقس المتوقعة."}
 ]
})

posts.append({
 "slug": "netflix-world-cup-rights-2030-2034",
 "title": "نتفليكس تشتري حقوق كأس العالم للرجال 2030 و2034 في أمريكا بـ4 مليارات دولار",
 "kicker": "كرة عالمية", "category": "sport", "published": "2026-12-12T09:32:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "نتفليكس تفوز بحقوق البث الأمريكية لبطولتي كأس العالم 2030 و2034 بعد منافسة مع فوكس وأمازون، بقيمة تقترب من 4 مليارات دولار وبفارق 700 مليون عن العرض التالي، وفوكس تحذر من إخفاء البطولة خلف جدار اشتراك.",
 "tags": ["نتفليكس", "كأس العالم", "الفيفا"],
 "image": "/static/img/netflix-world-cup-rights.webp",
 "image_alt": "مبنى مقر شركة نتفليكس في لوس أنجلوس ولوحة باسم الشركة على المدخل",
 "image_credit": "تصوير: Coolcaesar / ويكيميديا كومنز — رخصة CC BY-SA 3.0",
 "sources": [
  {"name": "فارايتي", "url": "https://variety.com/2026/tv/news/netflix-fifa-world-cup-streaming-rights-2030-2034-1236972516/"},
  {"name": "نيويورك بوست", "url": "https://nypost.com/2026/12/11/business/netflix-wins-rights-to-fifa-world-cup-as-rival-says-deal-puts-us-soccer-momentum-in-jeopardy/"}],
 "blocks": [
  {"t": "p", "x": "فازت نتفليكس بحقوق البث الإعلامي في الولايات المتحدة لبطولتي كأس العالم للرجال 2030 و2034، بعد منافسة مع فوكس وأمازون، بحسب فارايتي ونيويورك بوست. وقال مصدر لفارايتي إن قيمة الصفقة تقترب من 4 مليارات دولار، وأفاد مصدر لنيويورك بوست بأنها بين 3.75 و4 مليارات، وأن نتفليكس تفوقت على العرض التالي بفارق 700 مليون دولار."},
  {"t": "p", "x": "ولم تعلق نتفليكس ولا الفيفا على الصفقة، بحسب فارايتي، التي نقلت عن مصادر إعلامية الخبر قبل إعلان رسمي."},
  {"t": "h2", "x": "لماذا أثارت اعتراض فوكس"},
  {"t": "p", "x": "بحسب نيويورك بوست، هذه أول مرة يضطر فيها المشاهد في الولايات المتحدة إلى الدفع لمشاهدة مباريات البطولة. وقالت فوكس سبورتس في بيان نقلته فارايتي: «نشعر بخيبة أمل إزاء القرار… هذه الزخم أصبح في خطر. عندما تخفي اللعبة الجميلة خلف جدار اشتراك، فإنك تقلّص إمكانية الوصول بشكل كبير وتجعل الحدث العالمي أكثر تكلفة للمستهلك الأمريكي»."},
  {"t": "h2", "x": "أرقام الصفقة"},
  {"t": "ul", "items": [
    "بطولة 2030 تستضيفها المغرب والبرتغال وإسبانيا، مع ثلاث مباريات مئوية في الأرجنتين وباراغواي وأوروغواي بمناسبة مرور 100 عام على أول كأس عالم",
    "بطولة 2034 تستضيفها السعودية",
    "كل المباريات متاحة لكل فئات الاشتراك في الولايات المتحدة، مع مشاهدات مجانية عبر شراكات مع الحانات والمطاعم وأماكن المشاهدة العامة",
    "نتفليكس تملك بالفعل حقوق كأس العالم للسيدات 2027 و2031 في الولايات المتحدة وكندا"
  ]},
  {"t": "h2", "x": "وماذا عن مصر والمنطقة"},
  {"t": "p", "x": "الصفقة تخص الحقوق الإعلامية في الولايات المتحدة فقط، ولا تتعلق بحقوق البث في مصر أو المنطقة العربية، التي تُباع بشكل منفصل لكل سوق."},
  {"t": "note", "x": "التفاصيل من فارايتي ونيويورك بوست نقلًا عن مصادر مطلعة، ونتفليكس والفيفا لم تعلنا الصفقة رسميًا ولم تعلقا عليها. صورة المقال لمقر نتفليكس في لوس أنجلوس من ويكيميديا كومنز."}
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
  "slug": "egypt-weather-depression-dec12",
  "file": "/static/img/egypt-weather-depression-dec12.webp",
  "what": "Alexandria corniche on the Mediterranean, clear day (archive photo of the area the forecast covers, not of the coming weather)",
  "source_page": "https://commons.wikimedia.org/wiki/File:Egypt,_Alexandria,_The_Corniche_of_Alexandria,_Mediterranean_Sea.jpg",
  "source_file": "https://upload.wikimedia.org/wikipedia/commons/ (Special:FilePath, width 1600)",
  "owner": "Vyacheslav Argenberg",
  "licence": "CC BY 4.0",
  "retrieved": "2026-12-12",
  "credit_line": "تصوير: Vyacheslav Argenberg / ويكيميديا كومنز — رخصة CC BY 4.0",
  "reuse_basis": "CC BY 4.0 via Wikimedia Commons: reuse allowed, including commercial use, with credit to the photographer and the licence. Credit and licence shown under the picture.",
  "changes": "Cropped to 16:9 and resized to 1200x675, converted to WebP, plus a 1200x630 JPEG for link previews. Nothing added or removed; no watermark cropped out."
 },
 {
  "slug": "netflix-world-cup-rights-2030-2034",
  "file": "/static/img/netflix-world-cup-rights.webp",
  "what": "Netflix headquarters building with the Netflix sign, Los Angeles",
  "source_page": "https://commons.wikimedia.org/wiki/File:Netflix_headquarters.jpg",
  "source_file": "https://upload.wikimedia.org/wikipedia/commons/9/9d/Netflix_headquarters.jpg",
  "owner": "Coolcaesar",
  "licence": "CC BY-SA 3.0",
  "retrieved": "2026-12-12",
  "credit_line": "تصوير: Coolcaesar / ويكيميديا كومنز — رخصة CC BY-SA 3.0",
  "reuse_basis": "CC BY-SA 3.0 via Wikimedia Commons: reuse allowed, including commercial use, with credit to the photographer and the licence, adaptations shared under the same licence. Credit and licence shown under the picture.",
  "changes": "Cropped to 16:9 and resized to 1200x675, converted to WebP, plus a 1200x630 JPEG for link previews. Nothing added or removed; the Netflix sign is part of the building, not added."
 }
]
for e in new:
    if e["slug"] not in have:
        log.append(e)
with open(logp, "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
print("image log entries:", len(log))
