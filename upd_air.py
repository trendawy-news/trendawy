import json

p = "content/posts/air-quality-warning-dec23.json"
post = json.load(open(p, encoding="utf-8"))

note = {
    "t": "note",
    "x": "تحديث الخميس 24 ديسمبر: تحذير الوزارة ما زال قائمًا اليوم، بعدما سجّلت القاهرة مساء أمس المركز الثاني في قائمة أكثر مدن العالم تلوثًا على الترتيب اللحظي لمنصة IQAir، بمؤشر جودة هواء بلغ 270 نقطة، وهو مستوى يصنف «غير صحي جدًا»، ووصلت إلى المركز الأول ظهرًا قبل أن تتراجع للمركز الثاني. وقال الدكتور محمد علي فهيم، رئيس مركز معلومات تغير المناخ بمركز البحوث الزراعية، إن ظاهرة الانقلاب الحراري ستستمر حتى اليوم الخميس، ويتوقع أن تشتد مقارنة بالأربعاء، مع نشاط رياح جنوبية وضعف التهوية. ومن المتوقع أن تبلغ الحرارة في القاهرة الكبرى 28 درجة اليوم، وهي ذروة الارتفاع المؤقت، قبل أن تنخفض إلى 24 درجة غدًا الجمعة و20 درجة الأحد، بحسب هيئة الأرصاد. التحذير يشمل المساء والصباح الباكر، والفئات الأكثر عرضة هم كبار السن والأطفال ومرضى الجهاز التنفسي والحساسية.",
}

if not (post["blocks"] and post["blocks"][0].get("t") == "note" and post["blocks"][0]["x"].startswith("تحديث")):
    post["blocks"].insert(0, note)

post["summary"] = (
    "وزارة التنمية المحلية والبيئة حذّرت من تراجع جودة الهواء يومي 23 و24 ديسمبر بسبب ضعف التهوية وتراكم الملوثات قرب سطح الأرض، "
    "وفي تحديث 24 ديسمبر سجّلت القاهرة المركز الثاني عالميًا في التلوث على الترتيب اللحظي لمنصة IQAir بمؤشر 270 نقطة، "
    "وتوقع رئيس مركز معلومات تغير المناخ استمرار الانقلاب الحراري واشتداده اليوم، مع حرارة تصل إلى 28 درجة في القاهرة ثم انخفاض تدريجي."
)

have = {s["url"] for s in post["sources"]}
for s in [
    {"name": "اليوم السابع", "url": "https://www.youm7.com/story/2026/12/23/%D8%A7%D9%84%D9%82%D8%A7%D9%87%D8%B1%D8%A9-%D8%AA%D8%B3%D8%AC%D9%84-%D8%A7%D9%84%D9%8A%D9%88%D9%85-%D8%A7%D9%84%D9%85%D8%B1%D9%83%D8%B2-%D8%A7%D9%84%D8%AB%D8%A7%D9%86%D9%8A-%D8%A8%D9%8A%D9%86-%D8%A3%D9%83%D8%AB%D8%B1-%D9%85%D8%AF%D9%86-%D8%A7%D9%84%D8%B9%D8%A7%D9%84%D9%85-%D8%AA%D9%84%D9%88%D8%AB%D8%A7/7666498"},
    {"name": "Ahram Online", "url": "https://english.ahram.org.eg/News/586547.aspx"},
    {"name": "Egypt Today", "url": "https://www.egypttoday.com/Article/1/151284/Egyptians-urged-to-exercise-caution-as-thermal-inversion-traps-pollutants"},
]:
    if s["url"] not in have:
        post["sources"].append(s)

json.dump(post, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("updated", p, "blocks", len(post["blocks"]), "sources", len(post["sources"]))
