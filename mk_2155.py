from PIL import Image
import json, os

def webp(src, dst):
    im = Image.open(src).convert("RGB"); w, h = im.size; tr = 1200/675
    if w/h > tr:
        nw = int(h*tr); im = im.crop(((w-nw)//2, 0, (w-nw)//2+nw, h))
    else:
        nh = int(w/tr); im = im.crop((0, (h-nh)//2, w, (h-nh)//2+nh))
    im.resize((1200, 675), Image.LANCZOS).save(dst, "WEBP", quality=84, method=6)
    print(dst, os.path.getsize(dst))

webp("/downloads/etihad.jpg", "static/img/city-chelsea-3-3.webp")

posts = []

posts.append({
    "slug": "man-city-chelsea-3-3-dec12",
    "title": "6 أهداف في الاتحاد.. سيتي وتشيلسي 3-3 وكولويل يعادل في مرماه",
    "kicker": "الدوري الإنجليزي",
    "category": "sport",
    "published": "2026-12-12T21:55:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "مانشستر سيتي وتشيلسي تعادلا 3-3 في ملعب الاتحاد بعد مباراة تبادل فيها الفريقان التقدم، وتعادل سيتي في الدقيقة 84 بهدف خطأ سجله ليفي كولويل في مرماه بعد أن كان قد سجل هدف تشيلسي الأول.",
    "tags": ["مانشستر سيتي", "تشيلسي", "الدوري الإنجليزي"],
    "image": "/static/img/city-chelsea-3-3.webp",
    "image_alt": "ملعب الاتحاد معقل مانشستر سيتي من الجو",
    "image_credit": "تصوير: Arne Müseler / ويكيميديا كومنز — رخصة CC BY-SA 3.0 de",
    "sources": [
        {"name": "BBC Sport", "url": "https://www.bbc.com/sport/football/live/cq7025dp5nj2t"},
        {"name": "FilGoal", "url": "https://www.filgoal.com/matches/england-premier-league"},
    ],
    "blocks": [
        {"t": "p", "x": "انتهت مباراة مانشستر سيتي وتشيلسي على ملعب الاتحاد بالتعادل 3-3، في مباراة تبادل فيها الفريقان التقدم أربع مرات، وسجل فيها ليفي كولويل هدف تشيلسي الأول في الدقيقة 20 ثم سجل في مرماه هدف التعادل لسيتي في الدقيقة 84."},
        {"t": "h2", "x": "أهداف المباراة"},
        {"t": "ul", "items": [
            "الدقيقة 20: ليفي كولويل يفتتح التسجيل لتشيلسي بمساعدة بيدرو نيتو (الشوط الأول 0-1).",
            "الدقيقة 52: إيرلينج هالاند يتعادل لسيتي بمساعدة جيريمي دوكو.",
            "الدقيقة 62: إبراهيم ندايي يمنح سيتي التقدم 2-1 بمساعدة إليوت أندرسون.",
            "الدقيقة 74: مورجان روجرز يتعادل لتشيلسي 2-2 بمساعدة بيدرو نيتو.",
            "الدقيقة 78: كول بالمر يمنح تشيلسي التقدم 3-2.",
            "الدقيقة 84: كولويل يسجل في مرماه ليعود سيتي إلى التعادل 3-3.",
        ]},
        {"t": "p", "x": "بهذه النتيجة يفرّط كل فريق في نقطتين كانتا في متناوله: تشيلسي تقدّم في الشوط الأول ومرة أخرى قبل ست دقائق من النهاية، وسيتي عاد في الشوط الثاني مرتين، آخرها من هدف في مرماه."},
        {"t": "p", "x": "وفي المباراة الأخرى التي أُقيمت في التوقيت نفسه تقريبًا، تعادل ليفربول مع ليدز يونايتد بدون أهداف على ملعب أنفيلد."},
        {"t": "note", "x": "النتيجة وأهداف المباراة ودقائقها من صفحة المباراة على BBC Sport، وتأكيد النتيجة النهائية من فيلجول. الصورة لملعب الاتحاد من ويكيميديا كومنز برخصة CC BY-SA 3.0 de."},
    ],
})

os.makedirs("content/posts", exist_ok=True)
for post in posts:
    p = "content/posts/%s.json" % post["slug"]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=2)
    print("wrote", p)
