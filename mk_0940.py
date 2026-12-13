from PIL import Image
import json, os

src = "/downloads/salah_can.jpg"
im = Image.open(src).convert("RGB")
w, h = im.size
# 16:9 band from the portrait, keeping the face and the shirt number
band_h = int(w * 675 / 1200)
top = 170
if top + band_h > h:
    top = h - band_h
im = im.crop((0, top, w, top + band_h))
im.resize((1200, 675), Image.LANCZOS).save("static/img/salah-injury.webp", "WEBP", quality=84, method=6)
print("static/img/salah-injury.webp", os.path.getsize("static/img/salah-injury.webp"))

posts = []

posts.append({
    "slug": "salah-injury-fenerbahce-dec13",
    "title": "صلاح يبدأ برنامجًا علاجيًا قبل قمة فنربخشة.. وموقفه من المشاركة لم يُحسم",
    "kicker": "كورة",
    "category": "sport",
    "published": "2026-12-13T09:40:00+02:00",
    "author": "فريق ترنداوي",
    "hero": False,
    "summary": "طرابزون سبور أعلن في بيان طبي رسمي أن محمد صلاح تعرض لشد في عضلة الفخذ الأيسر أمام يابلونك التشيكي وبدأ برنامجه العلاجي فورًا، وتقارير الأحد تتحدث عن تحسن حالته، ومشاركته في مواجهة فنربخشة مساء اليوم مرتبطة بجاهزيته.",
    "tags": ["محمد صلاح", "طرابزون سبور", "الدوري التركي"],
    "image": "/static/img/salah-injury.webp",
    "image_alt": "محمد صلاح بقميص منتخب مصر رقم 10 في نهائي كأس أمم أفريقيا 2021",
    "image_credit": "تصوير: HazemGM / ويكيميديا كومنز — رخصة CC BY-SA 4.0",
    "sources": [
        {"name": "CNN بالعربية", "url": "https://arabic.cnn.com/sport/article/2026/12/11/mohamed-salah-trabzonspor-fenerbahce-match"},
        {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/12/%D8%AA%D8%B7%D9%88%D8%B1-%D9%85%D9%81%D8%A7%D8%AC%D8%A6-%D9%81%D9%89-%D8%A5%D8%B5%D8%A7%D8%A8%D8%A9-%D9%85%D8%AD%D9%85%D8%AF-%D8%B5%D9%84%D8%A7%D8%AD-%D9%82%D8%A8%D9%84-%D9%85%D9%88%D9%82%D8%B9%D8%A9-%D8%B7%D8%B1%D8%A7%D8%A8%D8%B2%D9%88%D9%86-%D8%B3%D8%A8%D9%88%D8%B1/7652925"},
    ],
    "blocks": [
        {"t": "p", "x": "أعلن نادي طرابزون سبور، في بيان طبي رسمي على لسان رئيس لجنته الطبية البروفيسور أحمد بشير، أن محمد صلاح تعرض لشد في عضلة الفخذ الأيسر خلال مباراة الفريق أمام يابلونك التشيكي في دوري المؤتمر الأوروبي، وأن الجهاز الفني استبدله كإجراء احترازي لتجنب تفاقم الإصابة، وبدأ اللاعب برنامجه العلاجي فورًا."},
        {"t": "p", "x": "وذكرت تقارير يوم السبت أن حالة صلاح شهدت تحسنًا بعد العلاج، وأن الجهاز الطبي في النادي يواصل العمل لتجهيزه، فيما تبقى مشاركته في مواجهة فنربخشة مرتبطة بمدى استجابته للعلاج واكتمال جاهزيته البدنية، بحسب ما نقلته اليوم السابع."},
        {"t": "h2", "x": "المباراة"},
        {"t": "ul", "items": [
            "فنربخشة ضد طرابزون سبور، مساء اليوم الأحد، على ملعب شكري سراج أوغلو في إسطنبول، في الجولة 15 من الدوري التركي.",
            "موعدها السادسة مساءً بتوقيت القاهرة.",
            "طرابزون سبور الثاني برصيد 34 نقطة من 14 مباراة، بفارق نقطة واحدة عن غلطة سراي المتصدر (35 نقطة).",
            "فنربخشة الخامس برصيد 24 نقطة.",
        ]},
        {"t": "note", "x": "بيان الإصابة من النادي عبر CNN بالعربية، ومستجدات الحالة والمواعيد والترتيب من اليوم السابع. لا نضيف تفاصيل طبية أو توقعات بشأن مشاركته لم يعلنها النادي. الصورة لمحمد صلاح بقميص منتخب مصر من ويكيميديا كومنز برخصة CC BY-SA 4.0."},
    ],
})

os.makedirs("content/posts", exist_ok=True)
for post in posts:
    p = "content/posts/%s.json" % post["slug"]
    with open(p, "w", encoding="utf-8") as f:
        json.dump(post, f, ensure_ascii=False, indent=2)
    print("wrote", p)
