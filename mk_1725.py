import json, os

posts = []

posts.append({
    "slug": "cairo-airport-departure-fee-30-dollars-jan2027",
    "title": "30 دولارًا عن كل راكب يغادر مطار القاهرة بدءًا من أول يناير.. و35 دولارًا من 2030",
    "kicker": "طيران",
    "category": "economy",
    "published": "2026-12-22T17:25:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "نشرت الوقائع المصرية قرار وزارة الطيران المدني رقم 1040 لسنة 2026 بتحصيل 30 دولارًا من كل راكب يغادر على رحلات الخطوط المنتظمة والشارتر مقابل الخدمات في ميناء القاهرة الجوي، اعتبارًا من 1 يناير 2027 وحتى 31 ديسمبر 2029، على أن يرتفع المقابل إلى 35 دولارًا من 1 يناير 2030. التحصيل بالدولار أو ما يعادله بسعر بيع البنك المركزي يوم المغادرة.",
    "tags": ["مطار القاهرة", "رسوم المغادرة", "الطيران المدني", "المسافرون", "الوقائع المصرية"],
    "image": "/static/img/cairo-airport-fee-dec22.webp",
    "image_alt": "واجهة مبنى 3 بمطار القاهرة الدولي والمسافرون أمامها بعربات الحقائب والسيارات",
    "image_credit": "تصوير: Roland Unger / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "sources": [
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4445435"},
        {"name": "المصدر", "url": "https://www.almasdar.com/177314"},
        {"name": "القاهرة 24", "url": "https://www.cairo24.com/2552240"},
        {"name": "خبرني", "url": "https://www.khaberni.com/news/878704-%D9%85%D8%B9-%D8%A8%D8%AF%D8%A1-%D8%A7%D9%84%D8%B9%D8%A7%D9%85-%D8%A7%D9%84%D8%AC%D8%AF%D9%8A%D8%AF--%D9%85%D8%B5%D8%B1-%D8%AA%D9%81%D8%B1%D8%B6-%D8%B1%D8%B3%D9%88%D9%85%D8%A7-%D8%AC%D8%AF%D9%8A%D8%AF%D8%A9-%D8%B9%D9%84%D9%89-%D9%85%D8%BA%D8%A7%D8%AF%D8%B1%D9%8A-%D8%A7%D9%84%D8%A8%D9%84%D8%A7%D8%AF"},
    ],
    "blocks": [
        {"t": "p", "x": "نشرت الوقائع المصرية في العدد 285 تابع «أ» الصادر يوم 21 ديسمبر 2026 قرار وزارة الطيران المدني رقم 1040 لسنة 2026، الصادر في 31 أغسطس من العام نفسه، بتحصيل مقابل خدمات من كل راكب يغادر مصر بطريق الجو من ميناء القاهرة الجوي. ويعمل بالقرار من أول يناير 2027."},
        {"t": "h2", "x": "الأرقام في القرار"},
        {"t": "ul", "items": [
            "30 دولارًا أمريكيًا عن كل راكب مغادر على رحلات الخطوط الجوية المنتظمة ورحلات الطائرات الشارتر، من 1 يناير 2027 حتى 31 ديسمبر 2029.",
            "35 دولارًا أمريكيًا عن كل راكب على النوع نفسه من الرحلات، اعتبارًا من 1 يناير 2030.",
            "التحصيل بالدولار الأمريكي أو ما يعادله من العملات الأجنبية أو المحلية، وفق سعر البيع المعلن من البنك المركزي المصري يوم المغادرة.",
            "يُلغى كل حكم يخالف القرار أو يتعارض معه.",
        ]},
        {"t": "h2", "x": "ما الذي تغيّر؟"},
        {"t": "p", "x": "القرار السابق المنظم لهذه الرسوم هو قرار وزارة الطيران المدني رقم 221 لسنة 2019، وكان ينص على 25 دولارًا عن كل راكب مغادر على رحلات الخطوط المنتظمة والشارتر، و5 دولارات عن كل راكب على الرحلات الداخلية، مقابل الخدمات في الموانئ والمطارات المصرية. القرار الجديد يرفع مقابل ميناء القاهرة الجوي إلى 30 دولارًا، ويحدد موعدًا لزيادة تالية إلى 35 دولارًا في 2030، وهو ما لم يكن في القرار القديم."},
        {"t": "h2", "x": "من يسددها وكيف؟"},
        {"t": "p", "x": "القرار يتحدث عن مقابل عن الخدمات التي تؤدى للراكب في ميناء القاهرة الجوي، ويُحصَّل من كل راكب مغادر على رحلات الخطوط المنتظمة والشارتر. ولم يحدد نص القرار المنشور آلية التحصيل، ولا ما إذا كانت تُضمَّن في سعر التذكرة أم تُحصَّل في المطار بشكل منفصل، كما أنه يتعلق بميناء القاهرة الجوي ولم يتضمن نصًا عن باقي المطارات المصرية."},
        {"t": "note", "x": "نص القرار وفئاته ومواعيد سريانه من القرار رقم 1040 لسنة 2026 كما نشره المصدر نقلًا عن الوقائع المصرية العدد 285 تابع «أ» الصادر 21 ديسمبر 2026، ومن المصري اليوم والقاهرة 24 وخبرني، الثلاثاء 22 ديسمبر 2026. القرار القديم رقم 221 لسنة 2019 مذكور بنصه المنشور. الصورة لواجهة مبنى 3 بمطار القاهرة من ويكيميديا كومنز برخصة CC BY-SA 3.0، ولا تظهر فيها أي بيانات عن الرسوم."},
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
    "slug": "cairo-airport-departure-fee-30-dollars-jan2027",
    "file": "cairo-airport-fee-dec22.webp",
    "what": "Facade of Terminal 3 at Cairo International Airport with travellers, luggage carts and cars outside",
    "source_page": "https://commons.wikimedia.org/wiki/File:CairoIntlAirportTerminal3.jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/b/bd/CairoIntlAirportTerminal3.jpg",
    "owner": "Roland Unger",
    "licence": "CC BY-SA 3.0",
    "retrieved": "2026-12-22",
    "credit_line": "تصوير: Roland Unger / ويكيميديا كومنز، رخصة CC BY-SA 3.0",
    "reuse_basis": "Free licence (CC BY-SA 3.0, own work); a real photograph of the airport the story is about.",
    "changes": "Cropped from the 1800x1200 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
