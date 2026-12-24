import json, os
from PIL import Image

im = Image.open("/tmp/mostafa.jpg").convert("RGB")
w, h = im.size
band = int(w * 675 / 1200)
top = 200
box = (0, top, w, top + band)
im.crop(box).resize((1200, 675), Image.LANCZOS).save("static/img/mostafa-mohamed-dec24.webp", "WEBP", quality=85, method=6)
im.crop(box).resize((1200, 675), Image.LANCZOS).save("/tmp/mostafa-mohamed-dec24.jpg", "JPEG", quality=90)
print("img ok", w, h, "band", band, "top", top)

post = {
    "slug": "mostafa-mohamed-konyaspor-exit-dec24",
    "title": "قونيا سبور يعلن رحيل مصطفى محمد.. وبيراميدز ينفي التفاوض معه",
    "kicker": "كرة القدم",
    "category": "sport",
    "published": "2026-12-24T09:35:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "نادي قونيا سبور التركي أعلن في بيان رسمي عدم استمرار المهاجم المصري مصطفى محمد مع الفريق، ضمن قرار شمل ثلاثة لاعبين بعد تقييم فني وإداري. الوجهة المقبلة لم تُحسم: بوابة الأهرام قالت إنه اقترب من بيراميدز، ومصدر داخل بيراميدز نفى للمصري اليوم وجود أي مفاوضات، والوطن سبورت نقل عن مصدر مقرب من اللاعب أنه وقّع اتفاقًا مبدئيًا مع اتحاد طرابلس الليبي قبل أيام. المؤكد رسميًا هو بيان قونيا سبور فقط.",
    "tags": ["مصطفى محمد", "قونيا سبور", "بيراميدز", "اتحاد طرابلس", "الدوري المصري"],
    "image": "/static/img/mostafa-mohamed-dec24.webp",
    "image_alt": "مصطفى محمد بقميص منتخب مصر في كأس الأمم الأفريقية 2021",
    "image_credit": "تصوير: Fabrice.NGON (قصّ: SonoGrazy) / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "يلاكورة", "url": "https://www.yallakora.com/turkish-super-lig/3039/news/579198/%d9%81%d9%8a-%d8%a8%d9%8a%d8%a7%d9%86-%d8%b1%d8%b3%d9%85%d9%8a-%d9%83%d9%88%d9%86%d9%8a%d8%a7-%d8%b3%d8%a8%d9%88%d8%b1-%d9%8a%d8%b9%d9%84%d9%86-%d8%b9%d8%af%d9%85-%d8%a7%d8%b3%d8%aa%d9%85%d8%b1%d8%a7%d8%b1-%d9%85%d8%b5%d8%b7%d9%81%d9%89-%d9%85%d8%ad%d9%85%d8%af"},
        {"name": "بوابة الأهرام", "url": "https://gate.ahram.org.eg/News/6038517.aspx"},
        {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4446455"},
        {"name": "الوطن سبورت", "url": "https://sport.elwatannews.com/ar/1/1/1324733/%D8%B1%D8%BA%D9%85-%D8%AA%D9%88%D9%82%D9%8A%D8%B9%D9%87-%D9%84%D9%84%D8%A7%D8%AA%D8%AD%D8%A7%D8%AF-%D8%A7%D9%84%D9%84%D9%8A%D8%A8%D9%8A-%D9%88%D8%B1%D8%B7%D8%A9-%D9%84%D9%85%D8%B5%D8%B7%D9%81%D9%89-%D9%85%D8%AD%D9%85%D8%AF-%D8%A8%D8%B9%D8%AF-%D8%A5%D8%B9%D9%84%D8%A7%D9%86-%D9%83%D9%88%D9%86%D9%8A%D8%A7-%D8%B3%D8%A8%D9%88%D8%B1-%D8%B1%D8%AD%D9%8A%D9%84%D9%87-%D8%B9%D9%86-%D8%A7%D9%84%D9%81%D8%B1%D9%8A%D9%82-%D8%AE%D8%A7%D8%B5"},
        {"name": "صدى البلد", "url": "https://www.elbalad.news/7229335"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلن نادي قونيا سبور التركي، في بيان رسمي نشره عبر حساباته الأربعاء 23 ديسمبر، عدم استمرار المهاجم المصري مصطفى محمد مع الفريق، في قرار شمل ثلاثة لاعبين دفعة واحدة بعد تقييم فني وإداري أجراه مجلس الإدارة والجهاز الفني."},
        {"t": "p", "x": "ونقلت يلاكورة عن البيان: «بناءً على التقييمات التي أجراها مجلس الإدارة والجهاز الفني، قررنا إبلاغ مصطفى محمد وإبريما كوليه وديوغو جونكالفيس برغبتنا في الانفصال عنهم». وأضاف النادي أنه لم يتوصل لاتفاق على تمديد عقود ثلاثة لاعبين آخرين هم بهادر هان جونجوردو ودنيز إرتاش وإيفرين إرين أيدين."},
        {"t": "h2", "x": "الوجهة المقبلة: ثلاث روايات متضاربة"},
        {"t": "p", "x": "بوابة الأهرام نقلت مساء الأربعاء أن مصطفى محمد اقترب من العودة للدوري المصري من بوابة بيراميدز، وأن قرار قونيا سبور غيّر اتجاه الصفقة من استعارة مقابل 700 ألف دولار مع بند شراء، إلى انتقال حر في الميركاتو الشتوي إذا اتفق الطرفان على المقابل المادي."},
        {"t": "p", "x": "لكن مصدرًا داخل نادي بيراميدز قال للمصري اليوم، في تصريحات خاصة مساء الأربعاء، إن مصطفى محمد «غير مطروح على الإطلاق ضمن حسابات النادي خلال الفترة الحالية، ولا توجد أي مفاوضات أو تحركات للتعاقد معه»."},
        {"t": "p", "x": "وفي اتجاه ثالث، نقل الوطن سبورت عن مصدر مقرب من اللاعب أنه وقّع عقدًا مبدئيًا مع اتحاد طرابلس الليبي قبل أيام، وأنه يميل حاليًا إلى العودة للملاعب المصرية ويرحب بفكرة الانتقال إلى بيراميدز، مع أمله في إنهاء المفاوضات مع النادي الليبي بشكل ودي."},
        {"t": "p", "x": "ونقل صدى البلد عن الصحفي التركي خليل يلماز، في تصريحات تلفزيونية، أن الانتقال إلى الدوري الليبي غير وارد حاليًا، وأن اللاعب يريد مواصلة مسيرته في دوري أوروبي بدلًا من العودة إلى المنطقة العربية."},
        {"t": "h2", "x": "اللي مؤكد حتى الآن"},
        {"t": "p", "x": "المؤكد رسميًا هو بيان قونيا سبور وحده: النادي أنهى تعاونه مع اللاعب. أما الوجهة، فلا يوجد إعلان رسمي من بيراميدز ولا من اتحاد طرابلس ولا من مصطفى محمد نفسه، وكل الروايات المنشورة مصدرها مصادر مجهولة أو تصريحات تلفزيونية، وبعضها ينفي بعضه. لهذا لا ننشر أي وجهة كأنها اتفاق."},
        {"t": "note", "x": "البيان الرسمي كما نقلته يلاكورة، وموقع اليوم السابع. روايات الوجهة من بوابة الأهرام والمصري اليوم والوطن سبورت وصدى البلد، جميعها 23 ديسمبر 2026. الصورة لمصطفى محمد مع منتخب مصر في كأس الأمم الأفريقية 2021، تصوير Fabrice.NGON وقصّ SonoGrazy، من ويكيميديا كومنز برخصة CC BY-SA 4.0."},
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
    "file": "mostafa-mohamed-dec24.webp",
    "what": "Egypt forward Mostafa Mohamed during the 2021 Africa Cup of Nations",
    "source_page": "https://commons.wikimedia.org/wiki/File:Mostafa_Mohamed.jpg",
    "source_file": "https://commons.wikimedia.org/wiki/Special:FilePath/Mostafa%20Mohamed.jpg?width=1400",
    "owner": "Fabrice.NGON (original), SonoGrazy (crop)",
    "licence": "CC BY-SA 4.0",
    "retrieved": "2026-12-24",
    "credit_line": "تصوير: Fabrice.NGON (قصّ: SonoGrazy) / ويكيميديا كومنز، رخصة CC BY-SA 4.0",
    "reuse_basis": "Free licence (CC BY-SA 4.0). The photograph is of the article's subject himself in the Egypt shirt, so it identifies him without ambiguity; no free club-level photograph of him exists on Commons.",
    "changes": "Cropped from the 1094x1131 original to a 1200x675 landscape band and converted to WebP, with a slight upscale. Nothing added or removed, no watermark present.",
})
json.dump(log, open("content/image-log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("image-log entries:", len(log))
