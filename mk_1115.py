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

# hh_a.jpg is already the 16:9 crop that keeps his face (top band of the portrait original)
webp("/downloads/hh_a.jpg", "static/img/haissem-hassan-celtic.webp")

posts = []

posts.append({
 "slug": "haissem-hassan-celtic-bench-dec12",
 "title": "هيثم حسن على مقاعد البدلاء للمباراة السادسة على التوالي.. وتقارير بريطانية: الرحيل أصبح الأقرب",
 "kicker": "كرة عالمية", "category": "sport", "published": "2026-12-12T11:35:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "الجناح المصري لم يشارك في فوز سيلتيك على أومونيا نيقوسيا 3-2 في الدوري الأوروبي رغم خمسة تغييرات في الشوط الثاني، وشبكة Football Insider تعده من أبرز الخاسرين، وتقارير تتحدث عن أن رحيله في يناير قد يكون الحل لجميع الأطراف.",
 "tags": ["هيثم حسن", "سيلتيك", "منتخب مصر"],
 "image": "/static/img/haissem-hassan-celtic.webp",
 "image_alt": "هيثم حسن بقميص منتخب مصر رقم 12 في مباراة الأرجنتين ومصر في كأس العالم 2026",
 "image_credit": "تصوير: Bryan Berlin / ويكيميديا كومنز — رخصة CC BY-SA 4.0",
 "sources": [
  {"name": "في الجول", "url": "https://www.filgoal.com/articles/543854"},
  {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/11/%D8%B4%D8%A8%D9%83%D8%A9-%D8%A8%D8%B1%D9%8A%D8%B7%D8%A7%D9%86%D9%8A%D8%A9-%D8%A3%D8%B2%D9%85%D8%A9-%D9%87%D9%8A%D8%AB%D9%85-%D8%AD%D8%B3%D9%86-%D9%81%D9%89-%D8%B3%D9%8A%D9%84%D8%AA%D9%8A%D9%83-%D8%AA%D8%AA%D8%B5%D8%A7%D8%B9%D8%AF-%D9%88%D8%A7%D9%84%D8%B1%D8%AD%D9%8A%D9%84-%D8%A7%D9%84%D8%AD%D9%84/7651270"},
  {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4435102"}],
 "blocks": [
  {"t": "p", "x": "غاب الدولي المصري هيثم حسن عن المشاركة مع سيلتيك للمباراة السادسة على التوالي، بعدما بقي على مقاعد البدلاء في فوز الفريق على أومونيا نيقوسيا 3-2 مساء الخميس في الجولة السادسة من الدوري الأوروبي، بحسب في الجول."},
  {"t": "p", "x": "سجل ثلاثية سيلتيك كاميليو دوران ويانج هيونج جان وكاسبر هوغ، وأحرز ثنائية أومونيا موامير تانكوفيتش وإيواندرو. ورفع سيلتيك رصيده إلى 9 نقاط في المركز 17، وتجمد رصيد أومونيا عند 6 نقاط في المركز 28."},
  {"t": "h2", "x": "خمسة تغييرات دون أن يشارك"},
  {"t": "p", "x": "وذكرت شبكة Football Insider البريطانية أن المدرب مارتن أونيل أجرى خمسة تغييرات في الشوط الثاني دون أن يستعين باللاعب المصري، الذي تابع المباراة من مقاعد البدلاء حتى صافرة النهاية، وأنه كان من أبرز الخاسرين رغم الفوز، بحسب اليوم السابع والمصري اليوم."},
  {"t": "h2", "x": "ملف الرحيل يعود إلى الطاولة"},
  {"t": "p", "x": "أعاد غياب هيثم حسن فتح ملف مستقبله مع سيلتيك، وسط تكهنات بإمكانية رحيله في فترة الانتقالات المقبلة. وترى تقارير بريطانية أن استمرار الوضع الحالي قد يجعل الرحيل خيارًا مطروحًا أمام جميع الأطراف، في ظل حاجة الفريق لعناصر تضيف فنيًا في النصف الثاني من الموسم، بحسب اليوم السابع."},
  {"t": "p", "x": "ولم يصدر عن سيلتيك أو عن اللاعب أي قرار رسمي بشأن الانتقالات، ويبقى الموقف مرهونًا بموقف الجهاز الفني وإدارة النادي خلال الفترة المقبلة."},
  {"t": "note", "x": "التفاصيل من في الجول واليوم السابع والمصري اليوم نقلًا عن شبكة Football Insider. لا قرار رسمي من سيلتيك بشأن مستقبل اللاعب. صورة المقال لهيثم حسن مع منتخب مصر في مباراة الأرجنتين ومصر في كأس العالم 2026 من ويكيميديا كومنز."}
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
  "slug": "haissem-hassan-celtic-bench-dec12",
  "file": "/static/img/haissem-hassan-celtic.webp",
  "what": "Haissem Hassan in the Egypt shirt (number 12) during Argentina v Egypt, 2026 World Cup",
  "source_page": "https://commons.wikimedia.org/wiki/File:Haissem_Hassan_Argentina_v_Egypt_7_July_2026-122.jpg",
  "source_file": "https://upload.wikimedia.org/wikipedia/commons/ (Special:FilePath, width 1600)",
  "owner": "Bryan Berlin",
  "licence": "CC BY-SA 4.0",
  "retrieved": "2026-12-12",
  "credit_line": "تصوير: Bryan Berlin / ويكيميديا كومنز — رخصة CC BY-SA 4.0",
  "reuse_basis": "CC BY-SA 4.0 via Wikimedia Commons: reuse allowed, including commercial use, with credit to the photographer and the licence, adaptations shared under the same licence. Credit and licence shown under the picture.",
  "changes": "Cropped from the portrait original to a 16:9 band keeping his face and the Egypt shirt, resized to 1200x675, converted to WebP, plus a 1200x630 JPEG for link previews. Nothing added or removed; no watermark cropped out."
 }
]
for e in new:
    if e["slug"] not in have:
        log.append(e)
with open(logp, "w", encoding="utf-8") as f:
    json.dump(log, f, ensure_ascii=False, indent=1)
print("image log entries:", len(log))
