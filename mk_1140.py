import json, os
from PIL import Image

im = Image.open("/tmp/zam.jpg").convert("RGB")
w, h = im.size
target = 1200 / 675
if w / h > target:
    nw = int(h * target); left = (w - nw) // 2; box = (left, 0, left + nw, h)
else:
    nh = int(w / target); top = (h - nh) // 2; box = (0, top, w, top + nh)
out = im.crop(box).resize((1200, 675), Image.LANCZOS)
out.save("static/img/zamalek-referees-dec24.webp", "WEBP", quality=88, method=6)
out.save("/tmp/zamalek-referees-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, box)

post = {
    "slug": "zamalek-referees-demands-dec24",
    "title": "الزمالك يطالب اتحاد الكرة بإعادة تشكيل لجنة الحكام.. واستبعاد الحكم محمد الغازي",
    "kicker": "كرة القدم",
    "category": "sport",
    "published": "2026-12-24T11:40:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "بعد فوزه 1-0 على طلائع الجيش بركلة جزاء، أصدر الزمالك بيانًا رسميًا قال فيه إن لجنة الحكام «فقدت شرعيتها المهنية»، وتقدم بخمسة مطالب لاتحاد الكرة أبرزها إعادة تشكيل اللجنة بكفاءات مستقلة، وفتح تحقيق شامل في أدائها، وعدم إسناد أي مباراة للحكم محمد الغازي، ومراجعة الحالات التي تضرر منها الفريق ومنها إنذار شيكو بانزا وطرد المدرب معتمد جمال، وإعلان معايير اختيار حكام الساحة والفيديو.",
    "tags": ["الزمالك", "لجنة الحكام", "اتحاد الكرة", "محمد الغازي", "الدوري المصري"],
    "image": "/static/img/zamalek-referees-dec24.webp",
    "image_alt": "جماهير الزمالك في مدرجات استاد القاهرة الدولي",
    "image_credit": "تصوير: AbdelRahman 503 / ويكيميديا كومنز، رخصة CC0",
    "sources": [
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4446868"},
        {"name": "يلاكورة", "url": "https://www.yallakora.com/news/579302/%d8%a3%d8%a8%d8%b1%d8%b2%d9%87%d8%a7-%d8%a5%d8%a8%d8%b9%d8%a7%d8%af-%d8%a7%d9%84%d8%ba%d8%a7%d8%b2%d9%8a-%d9%88%d8%a5%d8%b9%d8%a7%d8%af%d8%a9-%d8%aa%d8%b4%d9%83%d9%8a%d9%84-%d9%84%d8%ac%d9%86%d8%a9-%d8%a7%d9%84%d8%ad%d9%83%d8%a7%d9%85-%d8%a7%d9%84%d8%b2%d9%85%d8%a7%d9%84%d9%83-%d9%8a%d8%b9%d9%84%d9%86-5-%d9%85%d8%b7%d8%a7%d9%84%d8%a8-%d9%84%d8%a7%d8%aa%d8%ad%d8%a7%d8%af-%d8%a7%d9%84%d9%83%d8%b1%d8%a9"},
        {"name": "الشرق رياضة", "url": "https://sports.asharq.com/football/126667/%D8%B1%D8%BA%D9%85-%D8%A7%D9%84%D9%81%D9%88%D8%B2-%D8%A8%D8%B1%D9%83%D9%84%D8%A9-%D8%A7%D9%84%D8%AC%D8%B2%D8%A7%D8%A1"},
        {"name": "الاتحاد المصري لكرة القدم", "url": "https://efa.com.eg/ar/%D8%A7%D9%84%D8%A3%D8%AE%D8%A8%D8%A7%D8%B1/%D8%A7%D8%AA%D8%AD%D8%A7%D8%AF-%D8%A7%D9%84%D9%83%D8%B1%D8%A9-%D9%8A-%D8%AD%D9%8A%D9%84-%D9%85%D8%AD%D9%85%D8%AF-%D8%A7%D9%84%D8%B5%D8%A8%D8%A7%D8%AD%D9%8A-%D8%A5%D9%84%D9%89-%D9%84%D8%AC%D9%86%D8%A9-%D8%A7%D9%84%D8%A7%D9%86%D8%B6%D8%A8%D8%A7%D8%B7/"},
    ],
    "blocks": [
        {"t": "p", "x": "أصدر نادي الزمالك بيانًا رسميًا مساء الأربعاء، بعد ساعات من فوزه 1-0 على طلائع الجيش في الدوري الممتاز بركلة جزاء، أعلن فيه استياءه من التحكيم في المباراة وعلى مدار الموسم، وتقدم بخمسة مطالب إلى الاتحاد المصري لكرة القدم."},
        {"t": "p", "x": "المباراة نفسها شهدت احتكامًا متكررًا لتقنية الفيديو: ركلة الجزاء جاءت في الشوط الأول بعد تدخل الـVAR بداعي خطأ ضد محمود بنتايك، وسط احتجاجات لاعبي طلائع الجيش، ثم تعرض مهاجم الزمالك أحمد شريف للطرد بالإنذار الثاني. وفي الشوط الثاني حصل شيكو بانزا على إنذار هو الثالث له في الموسم، ما يعني غيابه عن مواجهة بيراميدز في الجولة المقبلة، ونال المدرب معتمد جمال بطاقة حمراء مباشرة."},
        {"t": "h2", "x": "المطالب الخمسة"},
        {"t": "ul", "items": [
            "إعادة تشكيل لجنة الحكام الرئيسية بكفاءات مستقلة تحظى بالثقة، وتضمن إدارة المنظومة وفق معايير مهنية موحدة ومعلنة.",
            "فتح تحقيق عاجل وشامل في أداء لجنة الحكام، وفي التصريحات المتضاربة بين أعضائها.",
            "عدم إسناد أي مباراة للحكم محمد الغازي، ومحاسبة كل من يثبت تسببه في حرمان النادي من حقوقه.",
            "مراجعة جميع الحالات التحكيمية التي تضرر منها الزمالك، وفي مقدمتها إنذار شيكو بانزا في مباراة اليوم وطرد المدير الفني معتمد جمال، وإعلان الأساس الفني والقانوني للقرار ونتائج المراجعة.",
            "إعلان معايير اختيار حكام الساحة وتقنية الفيديو، وتوضيح أسباب التباين في التعامل مع اعتراضات الأندية.",
        ]},
        {"t": "h2", "x": "ماذا قال البيان؟"},
        {"t": "p", "x": "البيان، الذي نشرته المصري اليوم ويلاكورة بنصه، قال إن النادي تضرر من «الأخطاء التحكيمية المتكررة، والتي تصل إلى حد التعمد في مبارياته هذا الموسم»، وإن «لجنة الحكام الحالية فقدت شرعيتها المهنية، ولم تعد تحظى بالثقة اللازمة لإدارة المنظومة»."},
        {"t": "p", "x": "وأشار البيان إلى أزمة مباراة الزمالك والمصري قبل جولتين، وإلى تصريحات محمد الصباحي، عضو لجنة الحكام ومسؤول ملف الـVAR، ثم إلى «ازدواجية المعايير» في التعامل مع الاعتراضات، وإلى أحداث مباراة القمة هذا الموسم وعدم نشر تحليل الحالات التحكيمية التي تضرر منها النادي."},
        {"t": "p", "x": "ولم يكن الزمالك هو الطرف الوحيد في هذا الملف: محمد الصباحي كان قد صرّح عن واقعة مباراة المصري، وأعلن اتحاد الكرة في بيان على موقعه الرسمي إحالة محمد الصباحي إلى لجنة الانضباط. وحتى وقت نشر هذا التقرير لم يعلن اتحاد الكرة ردًا رسميًا على مطالب الزمالك الخمسة."},
        {"t": "p", "x": "بهذه النتيجة حافظ الزمالك على المركز الثالث بفارق 8 نقاط عن بيراميدز المتصدر، قبل مواجهتهما في الجولة المقبلة التي سيغيب عنها شيكو بانزا."},
        {"t": "note", "x": "نص البيان والمطالب الخمسة من المصري اليوم ويلاكورة، ونتيجة المباراة وتفاصيل البطاقات من الشرق رياضة، جميعها 23 و24 ديسمبر 2026. الصورة لجماهير الزمالك في مدرجات استاد القاهرة الدولي، تصوير AbdelRahman 503، من ويكيميديا كومنز برخصة CC0."},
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
    "file": "zamalek-referees-dec24.webp",
    "what": "Zamalek supporters in the stands of Cairo International Stadium during a match",
    "source_page": "https://commons.wikimedia.org/wiki/File:Zamalek_SC_supporters_at_Cairo_International_Stadium_2026.jpg",
    "source_file": "https://upload.wikimedia.org/wikipedia/commons/e/e2/Zamalek_SC_supporters_at_Cairo_International_Stadium_2026.jpg",
    "owner": "AbdelRahman 503",
    "licence": "CC0",
    "retrieved": "2026-12-24",
    "credit_line": "تصوير: AbdelRahman 503 / ويكيميديا كومنز، رخصة CC0",
    "reuse_basis": "CC0 public-domain dedication. Real photograph of the club's supporters, used because the story is about the club's official grievance rather than a specific player; no free photograph of the referee or the match in question exists.",
    "changes": "Cropped to a 1200x675 landscape frame and upscaled from the 686x386 original, then converted to WebP. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
