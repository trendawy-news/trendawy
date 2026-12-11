from PIL import Image, ImageDraw
import json, os

def webp(src, dst):
    im = Image.open(src).convert("RGB"); w, h = im.size; tr = 1200/675
    if w/h > tr:
        nw = int(h*tr); im = im.crop(((w-nw)//2, 0, (w-nw)//2+nw, h))
    else:
        nh = int(w/tr); im = im.crop((0, (h-nh)//2, w, (h-nh)//2+nh))
    im.resize((1200, 675), Image.LANCZOS).save(dst, "WEBP", quality=82, method=6)
    print(dst, os.path.getsize(dst))

webp("/downloads/img-wright.png", "static/img/marmoush-wright.webp")
webp("/downloads/img-abla.png", "static/img/abla-kamel-return.webp")

# reel stills
land = Image.open("/downloads/img-wright.png").convert("RGB")
w, h = land.size; tr = 1200/675
nh = int(w/tr); land = land.crop((0, (h-nh)//2, w, (h-nh)//2+nh)).resize((1200, 675), Image.LANCZOS)
land.save("/downloads/reel-marmoush-landscape.jpg", "JPEG", quality=90)
print("landscape", os.path.getsize("/downloads/reel-marmoush-landscape.jpg"))

ver = Image.open("/downloads/img-reel-marmoush.png").convert("RGB").resize((1080, 1920), Image.LANCZOS)
grad = Image.new("L", (1, 1920), 0)
for y in range(1920):
    if y >= int(1920*0.62):
        grad.putpixel((0, y), int(150 * (y - int(1920*0.62)) / (1920 - int(1920*0.62))))
grad = grad.resize((1080, 1920))
black = Image.new("RGB", (1080, 1920), (4, 6, 10))
ver = Image.composite(black, ver, grad.point(lambda v: v))
ver.save("/downloads/reel-marmoush-vertical.jpg", "JPEG", quality=90)
print("vertical", os.path.getsize("/downloads/reel-marmoush-vertical.jpg"))

posts = []

posts.append({
 "slug": "marmoush-wright-criticism-dec11",
 "title": "إيان رايت يهاجم مرموش: «لم يقدّم ما يكفي».. ودكة أرسنال تكشف مكانته في توتنهام",
 "kicker": "كرة", "category": "sport", "published": "2026-12-11T13:20:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "أسطورة إنجلترا إيان رايت يقول إن جلوس مرموش على مقاعد البدلاء أمام أرسنال «علامة كبيرة» على أن الأمور لا تسير معه، في وقت يملك فيه اللاعب هدفًا واحدًا هذا الموسم مع توتنهام.",
 "tags": ["عمر مرموش", "توتنهام", "إيان رايت"],
 "image": "/static/img/marmoush-wright.webp",
 "image_alt": "لاعب جالس وحيدًا على مقاعد البدلاء في ملعب مضاء ليلًا ورأسه منخفض، صورة توضيحية",
 "image_credit": "صورة توضيحية من إنشاء ترنداوي",
 "sources": [
  {"name": "TeamTalk", "url": "https://www.teamtalk.com/tottenham-hotspur/ian-wright-omar-marmoush-doesnt-have-roberto-de-zerbi-spurs"},
  {"name": "يلاكورة", "url": "https://www.yallakora.com/epl/3033/news/577414/"},
  {"name": "Roundtable", "url": "https://roundtable.io/sports/soccer/premier-league/tottenham/news/ian-wright-has-noticed-that-roberto-de-zerbis-50m-tottenham-signing-has-really-struggled-this-season"}],
 "blocks": [
  {"t": "p", "x": "قال إيان رايت، مهاجم أرسنال وإنجلترا السابق، إن عمر مرموش يعاني مع توتنهام، وإن اعتماد المدرب روبرتو دي زيربي على لوكا ويليامز-بارنيت في مركز الجناح الأيسر بدلًا منه «علامة كبيرة» على أن الأمور لا تسير لصالح اللاعب، بحسب TeamTalk ويلاكورة."},
  {"t": "quote", "x": "أعتقد أن مرموش يعاني، ولهذا فإن البدء بلوكا أمامه علامة كبيرة على أن الأمر لا يحدث بالنسبة لمرموش. كنت أعتقد أنه سيمنحه أكثر من ذلك. رأيته يلعب في المقدمة، في قلب الملعب، لكنه لم يقدّم ما يكفي"},
  {"t": "p", "x": "جاءت تصريحات رايت في بودكاست Stick to Football، ونقلها موقع TeamTalk في 10 ديسمبر، وأعادت يلاكورة نشرها صباح اليوم التالي."},
  {"t": "h2", "x": "دقيقة واحدة في الديربي"},
  {"t": "p", "x": "بدأ ويليامز-بارنيت في الجناح الأيسر في المباراتين الأخيرتين، ومن بينهما ديربي شمال لندن أمام أرسنال الذي انتهى 1-1، بينما بدأ مرموش في مركز المهاجم أمام فولهام قبلها، واكتفى بدقيقة واحدة ضد أرسنال، بحسب التقريرين."},
  {"t": "h2", "x": "الأرقام التي يتحدث عنها رايت"},
  {"t": "ul", "items": [
    "هدف واحد وصناعة هدف واحد في 13 مباراة بالدوري هذا الموسم",
    "841 دقيقة لعب في البريميرليج مع توتنهام",
    "سولانكي ومرموش معًا: ثلاثة أهداف فقط في الدوري هذا الموسم",
    "توتنهام: خمسة انتصارات في آخر ثماني مباريات بعد ست مباريات بلا فوز، والمركز العاشر"
  ]},
  {"t": "p", "x": "وبحسب TeamTalk، يلعب مرموش مع توتنهام على سبيل الإعارة تتحول إلى بيع نهائي في الصيف المقبل مقابل مبلغ أساسي يبلغ 50 مليون جنيه إسترليني، وهو رقم لا يعكسه مردوده الحالي حتى الآن."},
  {"t": "p", "x": "وفي المقابل، قال جاري نيفيل إنه يتوقع أن ينتهي توتنهام بين الأربعة أو الخمسة الأوائل، وإن المجموعة الهجومية التي تضم مرموش وسافينيو وويليامز-بارنيت وسولانكي وماديسون وقدوس وكولوسيفسكي ستوزع الأهداف بينها بدلًا من الاعتماد على هداف واحد."},
  {"t": "note", "x": "التصريحات والأرقام كما وردت في TeamTalk في 10 ديسمبر 2026، ونقلتها يلاكورة في 11 ديسمبر، مع تقرير Roundtable عن الموسم. تصريح رايت منقول عن النسخة الإنجليزية في TeamTalk، والصياغة العربية بحسب يلاكورة."}
 ]
})

posts.append({
 "slug": "abla-kamel-return-dec11",
 "title": "جمال العدل عن عبلة كامل: عرضت عليها مسلسل أطفال.. قالت «سيبني أفكر» ثم اعتذرت",
 "kicker": "فن", "category": "art", "published": "2026-12-11T13:22:00+02:00",
 "author": "فريق ترنداوي", "hero": False,
 "summary": "المنتج جمال العدل يكشف أنه عرض على عبلة كامل مسلسلًا للأطفال لإعادتها إلى التمثيل، وأنها طلبت وقتًا للتفكير ثم اعتذرت، ويؤكد أنه لا يزال يتمنى العمل معها.",
 "tags": ["عبلة كامل", "جمال العدل", "الدراما المصرية"],
 "image": "/static/img/abla-kamel-return.webp",
 "image_alt": "صالون مصري قديم بديكور تسعينيات وأريكة مكسوة ومسجل تلفزيون قديم ونور ذهبي من النافذة، صورة توضيحية",
 "image_credit": "صورة توضيحية من إنشاء ترنداوي",
 "sources": [
  {"name": "المصري اليوم", "url": "https://www.almasryalyoum.com/news/details/4434488"},
  {"name": "موقع العاصمة", "url": "https://elasimah.com/228392"},
  {"name": "الخليج", "url": "https://www.alkhaleej.ae/2026-11-06/%D9%85%D9%86%D9%88%D8%B9%D8%A7%D8%AA/%D8%B3%D9%8A%D9%86%D9%85%D8%A7-%D9%88%D9%81%D9%86%D9%88%D9%86/%D9%87%D9%84-%D8%AA%D8%B9%D9%88%D8%AF-%D8%B9%D8%A8%D9%84%D8%A9-%D9%83%D8%A7%D9%85%D9%84-%D9%84%D9%84%D8%AA%D9%85%D8%AB%D9%8A%D9%84-%D8%AC%D9%85%D8%A7%D9%84-%D8%A7%D9%84%D8%B9%D8%AF%D9%84-%D9%8A%D9%83%D8%B4%D9%81-%D8%AA%D9%81%D8%A7%D8%B5%D9%8A%D9%84-%D8%B9%D8%B1%D8%B6%D9%87-%D8%A7%D9%84%D8%A3%D8%AE%D9%8A%D8%B1"}],
 "blocks": [
  {"t": "p", "x": "كشف المنتج جمال العدل أنه حاول إقناع الفنانة عبلة كامل بالعودة إلى التمثيل بعد سنوات من الغياب، بعرض مشاركتها في مسلسل مخصص للأطفال، بحسب المصري اليوم وموقع العاصمة."},
  {"t": "quote", "x": "حاولت أقنع عبلة كامل ترجع للتمثيل وعرضت عليها مسلسل للأطفال، وبعد ما قالتلي سيبني أفكر اعتذرت للأسف عن العمل، ولسه نفسي أشتغل معاها تاني"},
  {"t": "p", "x": "وبحسب المصري اليوم، لم تتخذ عبلة كامل قرارها بشكل فوري وطلبت مهلة للتفكير، ثم عادت واعتذرت عن المشاركة دون الكشف عن الأسباب."},
  {"t": "h2", "x": "آخر ظهور وآخر أعمالها"},
  {"t": "p", "x": "كان آخر ظهور درامي لعبلة كامل في الجزء الخامس من مسلسل «سلسال الدم» عام 2018، بشخصية «نصرة»، وبعده ابتعدت عن التمثيل، قبل أن تعود إلى الشاشة في إعلان لشركة فودافون عُرض في رمضان 2026 برفقة منة شلبي وياسمين عبد العزيز."},
  {"t": "p", "x": "ومن أبرز أعمالها «لن أعيش في جلباب أبي» و«حديث الصباح والمساء» و«ريا وسكينة» و«سلسال الدم»، وأفلام «اللمبي» و«كلم ماما» و«خالتي فرنسا»."},
  {"t": "note", "x": "التصريحات نفسها نُشرت في نوفمبر الماضي عقب ندوة صحفية بحسب الخليج، وأعادت وسائل الإعلام تداولها في 10 و11 ديسمبر 2026 مع حديث عن عيد ميلادها، وهو ما فسّر عودة اسمها إلى قائمة الأكثر بحثًا. لا يوجد إعلان رسمي من الفنانة أو من نقابة المهن التمثيلية عن عودتها."}
 ]
})

os.makedirs("content/posts", exist_ok=True)
for post in posts:
    p = "content/posts/%s.json" % post["slug"]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=2)
    print("wrote", p)
