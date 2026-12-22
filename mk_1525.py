import json, os

posts = []

posts.append({
    "slug": "saqqara-tremor-construction-dec22",
    "title": "هزة بقوة 1.5 درجة في سقارة صباح الثلاثاء.. معهد الفلك: أعمال إنشائية وليست زلزالًا",
    "kicker": "مصر",
    "category": "trends",
    "published": "2026-12-22T15:25:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "سكان في القاهرة والجيزة تحدثوا صباح الثلاثاء عن اهتزاز وأصوات، ومحطات الشبكة القومية للزلازل سجلت هزة بقوة 1.5 درجة في نطاق سقارة الساعة 8:15 صباحًا. رئيس معهد البحوث الفلكية والجيوفيزيقية قال إن مصدرها أعمال إنشائية في المنطقة وليست نشاطًا زلزاليًا طبيعيًا، وإنه لم تُسجل خسائر في الأرواح أو الممتلكات.",
    "tags": ["سقارة", "هزة أرضية", "معهد البحوث الفلكية", "القاهرة", "الزلازل"],
    "image": "/static/img/saqqara-tremor-dec22.webp",
    "image_alt": "منطقة آثار سقارة بالجيزة في صورة واسعة تظهر الطريق بين الأحجار الأثرية",
    "image_credit": "تصوير: Vyacheslav Argenberg / ويكيميديا كومنز، رخصة CC BY 4.0",
    "sources": [
        {"name": "العربية.نت", "url": "https://www.alarabiya.net/arab-and-world/egypt/2026/12/22/%D9%87%D8%B2%D8%A9-%D8%A7%D8%B1%D8%B6%D9%8A%D8%A9-%D8%A8%D9%85%D9%86%D8%B7%D9%82%D8%A9-%D8%B3%D9%82%D8%A7%D8%B1%D8%A9-%D8%A7%D9%84%D8%A7%D8%AB%D8%B1%D9%8A%D8%A9-%D9%85%D8%B3%D8%A4%D9%88%D9%84-%D9%85%D8%B5%D8%B1%D9%8A-%D9%8A%D9%83%D8%B4%D9%81-%D8%A7%D8%B3%D8%A8%D8%A7%D8%A8%D9%87%D8%A7"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/22/%D8%B1%D8%A6%D9%8A%D8%B3-%D9%85%D8%B9%D9%87%D8%AF-%D8%A7%D9%84%D9%81%D9%84%D9%83-%D9%8A%D9%83%D8%B4%D9%81-%D8%AD%D9%82%D9%8A%D9%82%D8%A9-%D8%AD%D8%AF%D9%88%D8%AB-%D9%87%D8%B2%D8%A9-%D8%A3%D8%B1%D8%B6%D9%8A%D8%A9-%D9%81%D9%89-%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9/7664702"},
        {"name": "صدى البلد", "url": "https://www.elbalad.news/7227618"},
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4445189"},
    ],
    "blocks": [
        {"t": "p", "x": "تحدث عدد من سكان القاهرة والجيزة صباح الثلاثاء عن اهتزاز خفيف وأصوات غريبة، وتداولت حسابات على مواقع التواصل أن الأمر قد يكون هزة أرضية. وبعد تلقي البلاغات، راجعت محطات الشبكة القومية لرصد الزلازل بياناتها، وظهر أن الاهتزاز سُجل في نطاق منطقة سقارة الأثرية الساعة 8:15 صباحًا."},
        {"t": "h2", "x": "المعهد: أعمال إنشائية لا نشاط زلزالي"},
        {"t": "p", "x": "الدكتور باسم نبوي، رئيس المعهد القومي للبحوث الفلكية والجيوفيزيقية، قال في تصريحات لـ«العربية.نت» إن الهزة مرتبطة بأعمال إنشائية تُنفَّذ في المنطقة، وليست ناتجة عن نشاط زلزالي طبيعي. وأضاف أن قوة الهزة بلغت 1.5 درجة على مقياس ريختر، وهي درجة ضعيفة للغاية لا يشعر بها الإنسان عادة، وإن كان من الممكن سماع أصوات مصاحبة لها، وهو ما يفسر ما أبلغ عنه بعض المواطنين."},
        {"t": "ul", "items": [
            "التوقيت: 8:15 صباح الثلاثاء 22 ديسمبر 2026.",
            "المكان: نطاق منطقة سقارة الأثرية، محافظة الجيزة.",
            "القوة المسجلة: 1.5 درجة على مقياس ريختر.",
            "المصدر وفق المعهد: أعمال إنشائية في المنطقة، لا نشاط زلزالي طبيعي.",
        ]},
        {"t": "p", "x": "نبوي طمأن المواطنين، مؤكدًا أنه لم تُسجل خسائر في الأرواح أو الممتلكات، وأن الأوضاع في المنطقة مستقرة، وأن المتابعة مستمرة عبر محطات الشبكة القومية المنتشرة في الجمهورية لرصد أي نشاط وتحليل بياناته."},
        {"t": "h2", "x": "لماذا شعر بها بعض الناس؟"},
        {"t": "p", "x": "بحسب ما نقله المعهد في بيانه الذي أوردته صدى البلد، فإن الهزة بهذه القوة لا يمكن أن يشعر بها الأشخاص، لكن قد تصاحبها أصوات ناتجة عن الأعمال الإنشائية، وهو ما قد يفسر البلاغات. ولم يصدر حتى الآن أي بيان عن الجهة المسؤولة عن الأعمال الإنشائية في المنطقة."},
        {"t": "note", "x": "الأرقام والتوقيت وتفسير المصدر من تصريحات رئيس معهد البحوث الفلكية والجيوفيزيقية باسم نبوي لـ«العربية.نت» وبيان المعهد المنقول في صدى البلد، إضافة إلى اليوم السابع والمصري اليوم، الثلاثاء 22 ديسمبر 2026. الصورة لمنطقة آثار سقارة من ويكيميديا كومنز برخصة CC BY 4.0، ولا تظهر أي أثر للهزة."},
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
    "slug": "saqqara-tremor-construction-dec22",
    "file": "saqqara-tremor-dec22.webp",
    "what": "Wide view of the Saqqara archaeological complex in Giza, showing the excavated ground between stone ruins",
    "source_page": "https://commons.wikimedia.org/wiki/File:Saqqara_archaeological_complex,_Ancient_Egypt.jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/5/52/Saqqara_archaeological_complex%2C_Ancient_Egypt.jpg",
    "owner": "Vyacheslav Argenberg",
    "licence": "CC BY 4.0",
    "retrieved": "2026-12-22",
    "credit_line": "تصوير: Vyacheslav Argenberg / ويكيميديا كومنز، رخصة CC BY 4.0",
    "reuse_basis": "Free licence (CC BY 4.0, own work). A different Saqqara frame from the one used in the morning cache story, so the two pieces of the day do not repeat the same picture.",
    "changes": "Cropped from the 3072x2048 original to a 1200x675 landscape band and converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
