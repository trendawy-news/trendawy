#!/usr/bin/env python3
"""Static site generator for ترنداوي. No dependencies."""
import json
import re, html, pathlib, shutil, datetime, re, sys
from urllib.parse import quote as qt

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "out"
CFG = {
    "name": "ترنداوي",
    "tagline": "اللي الناس بتتكلم عنه، بمصادره",
    "base": "https://trendawy.pages.dev",
    "lang": "ar",
    "email": "hello@trendawy.com",
}
CATS = {
    "sport":   {"name": "كورة",      "c1": "#1b2430", "c2": "#40261f", "accent": "#ff5a3c"},
    "art":     {"name": "فن",        "c1": "#2a1b33", "c2": "#3d2340", "accent": "#c07bff"},
    "economy": {"name": "اقتصاد",    "c1": "#10261f", "c2": "#1d3a2c", "accent": "#43d19e"},
    "tech":    {"name": "تكنولوجيا", "c1": "#101d33", "c2": "#1b2f52", "accent": "#63a4ff"},
    "trends":  {"name": "ترندات",    "c1": "#2a1608", "c2": "#3f2410", "accent": "#ffb020"},
}
AR_MONTHS = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
CAIRO = datetime.timezone(datetime.timedelta(hours=2))

def esc(s): return html.escape(str(s), quote=True)

def parse_dt(s): return datetime.datetime.fromisoformat(s).astimezone(CAIRO)

def ar_date(dt): return f"{dt.day} {AR_MONTHS[dt.month-1]} {dt.year}"

def ar_time(dt):
    h = dt.hour % 12 or 12
    ampm = "ص" if dt.hour < 12 else "م"
    return f"{h}:{dt.minute:02d} {ampm}"

def stamp(dt):
    return f"{ar_date(dt)}، {ar_time(dt)}"

def rel(dt, now):
    diff = (now - dt).total_seconds()
    if diff < 3600:
        m = max(1, int(diff // 60)); return f"قبل {m} دقيقة"
    if diff < 86400:
        h = int(diff // 3600); return f"قبل {h} ساعة" if h > 1 else "قبل ساعة"
    if diff < 172800: return "أمس"
    d = int(diff // 86400); return f"قبل {d} أيام"

def load_posts():
    posts = []
    for f in sorted((ROOT / "content" / "posts").glob("*.json")):
        p = json.loads(f.read_text(encoding="utf-8"))
        p["dt"] = parse_dt(p["published"])
        body_words = sum(len(str(b.get("x","")).split()) + sum(len(str(i).split()) for i in b.get("items", [])) for b in p["blocks"])
        p["read"] = max(1, round(body_words / 180))
        posts.append(p)
    posts.sort(key=lambda p: p["dt"], reverse=True)
    return posts

# Editorial scope: the trend strip never surfaces politics, security, crime,
# domestic-violence or medical-advice topics, which this site does not cover.
OUT_OF_SCOPE = [
    # politics and security
    "انتخابات", "برلمان", "رئاسة", "رئاسي", "حكومة", "وزير", "وزراء", "سفير",
    "الخارجية", "الحوثي", "إيران", "إسرائيل", "غزة", "الضفة", "حرب", "هجوم",
    "هجمات", "تفجير", "إرهاب", "إرهابي", "استهداف", "صواريخ", "مسيّرة", "غارات",
    "عقوبات", "مظاهرات", "احتجاجات", "انقلاب", "تسريب", "اختراق", "قرصنة",
    "احتيال", "ضريبة", "ضرائب", "جمارك", "انفجار", "اغتيال", "سياسي", "سياسية",
    # crime and courts
    "جريمة", "جنائي", "قتل", "مقتل", "محكمة", "محاكمة", "حبس", "نيابة",
    "اعتقال", "تحرش", "اغتصاب", "تعذيب", "مخدرات", "انتحار", "عنف أسري",
    # medical advice
    "دواء", "علاج", "فيتامين", "حمية", "أعراض", "نصائح طبية", "إرشادات طبية",
]


def in_scope_trend(t):
    """A trend is in scope unless its keyword or any of its headlines reads as
    politics, security, crime or medical advice."""
    parts = [str(t.get("title", ""))]
    for n in t.get("news") or []:
        parts.append(str(n.get("title", "")))
    text = " ".join(parts)
    return not any(w in text for w in OUT_OF_SCOPE)


def load_trends():
    f = ROOT / "data" / "trends.json"
    if f.exists():
        trends = json.loads(f.read_text(encoding="utf-8"))
        return [t for t in trends if in_scope_trend(t)]
    return []

def cover(p, cls="cover", eager=False):
    c = CATS[p["category"]]
    img = p.get("image")
    if img:
        inner = (f'<img src="{esc(img)}" alt="{esc(p.get("image_alt",""))}" '
                 f'loading="{"eager" if eager else "lazy"}" decoding="async" width="1200" height="675">')
    else:
        inner = (f'<span class="cover-cat">{esc(c["name"])}</span>'
                 f'<span class="cover-mark">{esc(CFG["name"])}</span>')
    return (f'<div class="{cls}" style="--c1:{c["c1"]};--c2:{c["c2"]};--accent:{c["accent"]}">'
            f'{inner}</div>')

def chip(p):
    c = CATS[p["category"]]
    return f'<a class="chip" style="--accent:{c["accent"]}" href="/category/{p["category"]}.html">{esc(c["name"])}</a>'

def head(title, desc, canonical, extra="", og_image=None, og_title=None, og_type="website"):
    ogt = og_title if og_title else title
    ogimg = og_image if og_image else CFG["base"] + "/static/og-default.jpg"
    return f'''<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{CFG["base"]}{canonical}">
<meta name="google-site-verification" content="1sTBoAhXSh2XFjfjFvHQQxM1R_0UhxCC2Y4VDhHNyhg">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{esc(CFG["name"])}">
<meta property="og:title" content="{esc(ogt)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{CFG["base"]}{canonical}">
<meta property="og:image" content="{esc(ogimg)}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{esc(ogt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(ogt)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{esc(ogimg)}">
<link rel="alternate" type="application/rss+xml" title="{esc(CFG["name"])}" href="/rss.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/static/style.css">
{extra}
</head>
<body>'''

def header(active=""):
    now = datetime.datetime.now(CAIRO)
    navs = [("الرئيسية", "/index.html")] + [(CATS[k]["name"], f"/category/{k}.html") for k in CATS]
    items = "".join(
        f'<a class="nav-link{" active" if href == active else ""}" href="{href}">{esc(label)}</a>'
        for label, href in navs)
    trends = load_trends()
    ar = re.compile(r"[\u0600-\u06FF]")
    ar_trends = [t for t in trends if ar.search(str(t.get("title", "")))]
    ticker = "".join(f'<span class="tick"><b>{esc(t["title"])}</b><i>{esc(t.get("traffic",""))}</i></span>' for t in (ar_trends or trends)[:10])
    ticker_html = (f'<div class="ticker"><div class="wrap ticker-inner"><span class="ticker-label">ترند دلوقتي</span>'
                   f'<div class="ticker-track">{ticker}{ticker}</div></div></div>') if ticker else ""
    return f'''<header class="site-head">
  <div class="topbar"><div class="wrap"><span data-today data-build="{ar_date(now)}">{ar_date(now)}</span><span class="topbar-note">محتوى أصلي بمصادر معلنة</span></div></div>
  <div class="wrap masthead">
    <a class="brand" href="/"><span class="brand-name">{esc(CFG["name"])}</span><span class="brand-dot"></span></a>
    <p class="tagline">{esc(CFG["tagline"])}</p>
    <form class="search" action="/" method="get"><input type="search" name="q" placeholder="ابحث في الموقع" aria-label="بحث"><button type="submit" aria-label="بحث">⌕</button></form>
  </div>
  <nav class="nav"><div class="wrap">{items}</div></nav>
  {ticker_html}
</header>'''

def footer():
    return f'''<footer class="site-foot">
  <div class="wrap foot-grid">
    <div>
      <div class="brand foot-brand"><span class="brand-name">{esc(CFG["name"])}</span><span class="brand-dot"></span></div>
      <p class="foot-note">{esc(CFG["tagline"])}. نكتب كل خبر بصياغتنا، ونذكر مصدره بالرابط.</p>
    </div>
    <div><h4>الموقع</h4><a href="/about.html">من نحن</a><a href="/editorial.html">سياسة النشر</a><a href="/privacy.html">الخصوصية</a><a href="/contact.html">اتصل بنا</a></div>
    <div><h4>الأقسام</h4>{"".join(f'<a href="/category/{k}.html">{esc(v["name"])}</a>' for k,v in CATS.items())}</div>
  </div>
  <div class="wrap foot-base"><span>© {datetime.datetime.now(CAIRO).year} {esc(CFG["name"])}. جميع الحقوق محفوظة.</span><span>الموقع تجريبي حاليًا وقيد البناء.</span></div>
</footer>
<script src="/static/app.js"></script>
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "d8de73fde7c44f77873c90afe0004cfb"}}'></script>
</body></html>'''

def card(p, now, size="md"):
    return f'''<article class="card card-{size}">
  <a class="card-link" href="/article/{p["slug"]}.html">{cover(p)}</a>
  <div class="card-body">
    {chip(p)}
    <h3 class="card-title"><a href="/article/{p["slug"]}.html">{esc(p["title"])}</a></h3>
    <p class="card-sum">{esc(p["summary"])}</p>
    <div class="meta"><span>{stamp(p["dt"])}</span><span class="dot"></span><span>{p["read"]} دقائق قراءة</span></div>
  </div>
</article>'''

def build_index(posts, now):
    trends = load_trends()
    hero = posts[0]  # newest post leads the homepage
    rest = [p for p in posts if p is not hero]
    top = rest[:2]; latest = rest[2:] or rest
    side = "".join(
        f'<li><a href="#">{esc(t["title"])}</a><span>{esc(t.get("traffic",""))}</span></li>' for t in trends[:8])
    body = f'''{head(CFG["name"] + " | " + CFG["tagline"], "ترندات السوشيال ميديا وأخبار الفن والكورة والاقتصاد في مصر، بصياغة أصلية ومصادر معلنة.", "/")}
{header("/index.html")}
<main class="wrap">
  <section class="hero">
    <article class="lead">
      <a href="/article/{hero["slug"]}.html">{cover(hero, "cover cover-lead", eager=True)}</a>
      {chip(hero)}
      <h1 class="lead-title"><a href="/article/{hero["slug"]}.html">{esc(hero["title"])}</a></h1>
      <p class="lead-sum">{esc(hero["summary"])}</p>
      <div class="meta"><span>{esc(hero["author"])}</span><span class="dot"></span><span>{stamp(hero["dt"])}</span><span class="dot"></span><span>{hero["read"]} دقائق</span></div>
    </article>
    <div class="hero-side">{"".join(card(p, now, "sm") for p in top)}</div>
  </section>
  <div class="cols">
    <section class="latest">
      <h2 class="sec-title"><span>أحدث الأخبار</span><a href="/rss.xml">RSS</a></h2>
      {"".join(card(p, now) for p in latest)}
    </section>
    <aside class="rail">
      <div class="box">
        <h3 class="box-title">الأكثر ترندًا الآن</h3>
        <ol class="trend-list">{side}</ol>
        <p class="box-note">مأخوذة من قائمة بحث جوجل في مصر، ويتم تحديثها تلقائيًا.</p>
      </div>
      <div class="box box-dark">
        <h3 class="box-title">كيف نكتب؟</h3>
        <p>كل خبر يمر على مراجعة بشرية: نتأكد من المصدر، نضيف السياق، ونذكر الرابط الأصلي. لا نسخ ولا إعادة نشر آلية.</p>
        <a class="box-link" href="/editorial.html">سياسة النشر ←</a>
      </div>
    </aside>
  </div>
</main>
{footer()}'''
    (OUT / "index.html").write_text(body, encoding="utf-8")

def build_article(p, posts, now):
    c = CATS[p["category"]]
    related = [x for x in posts if x["slug"] != p["slug"] and x["category"] == p["category"]][:2]
    if len(related) < 2:
        related += [x for x in posts if x["slug"] != p["slug"] and x not in related][:2-len(related)]
    blocks = []
    for b in p["blocks"]:
        if b["t"] == "p": blocks.append(f'<p>{esc(b["x"])}</p>')
        elif b["t"] == "h2": blocks.append(f'<h2>{esc(b["x"])}</h2>')
        elif b["t"] == "ul": blocks.append("<ul>" + "".join(f"<li>{esc(i)}</li>" for i in b["items"]) + "</ul>")
        elif b["t"] == "quote": blocks.append(f'<blockquote>{esc(b["x"])}</blockquote>')
        elif b["t"] == "note": blocks.append(f'<p class="note">{esc(b["x"])}</p>')
        elif b["t"] == "link": blocks.append(f'<p class="inline-link"><a href="{esc(b["url"])}" rel="nofollow noopener" target="_blank">{esc(b["x"])}</a></p>')
    sources = "".join(f'<li><a href="{esc(s["url"])}" rel="nofollow noopener" target="_blank">{esc(s["name"])}</a></li>' for s in p.get("sources", []))
    tags = "".join(f'<a class="tag" href="/">{esc(t)}</a>' for t in p.get("tags", []))
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "NewsArticle",
        "headline": p["title"], "description": p["summary"],
        "datePublished": p["dt"].isoformat(), "dateModified": p["dt"].isoformat(),
        "inLanguage": "ar", "articleSection": c["name"],
        "author": {"@type": "Organization", "name": CFG["name"]},
        "publisher": {"@type": "Organization", "name": CFG["name"]},
        "mainEntityOfPage": f'{CFG["base"]}/article/{p["slug"]}.html',
    }, ensure_ascii=False)
    body = f'''{head(p["title"] + " | " + CFG["name"], p["summary"], f'/article/{p["slug"]}.html', f'<script type="application/ld+json">{ld}</script>', og_image=(CFG["base"] + "/og/" + p["slug"] + ".jpg" if p.get("image") else None), og_title=p["title"], og_type="article")}
{header(f'/category/{p["category"]}.html')}
<main class="wrap article-wrap">
  <article class="article">
    <nav class="crumbs"><a href="/">الرئيسية</a><span>/</span><a href="/category/{p["category"]}.html">{esc(c["name"])}</a></nav>
    {chip(p)}
    <h1 class="article-title">{esc(p["title"])}</h1>
    <p class="article-sum">{esc(p["summary"])}</p>
    <div class="meta meta-article"><span>{esc(p["author"])}</span><span class="dot"></span><span>{ar_date(p["dt"])} - {ar_time(p["dt"])}</span><span class="dot"></span><span>{p["read"]} دقائق قراءة</span></div>
    {cover(p, "cover cover-article")}
    {f'<p class="credit">{esc(p["image_credit"])}</p>' if p.get("image_credit") else ""}
    <div class="article-body">{"".join(blocks)}</div>
    <div class="sources"><h3>المصادر</h3><ul>{sources}</ul><p class="src-note">ننسب المعلومات إلى مصادرها، والصياغة هنا من تحرير {esc(CFG["name"])}.</p></div>
    <div class="tags">{tags}</div>
    <div class="share"><span>شارك:</span><a href="https://wa.me/?text={esc(qt(p["title"] + " " + CFG["base"] + "/article/" + p["slug"], safe=""))}" target="_blank" rel="noopener">واتساب</a><a href="https://twitter.com/intent/tweet?text={esc(qt(p["title"], safe=""))}&url={esc(qt(CFG["base"] + "/article/" + p["slug"], safe=""))}" target="_blank" rel="noopener">X</a><a href="https://www.facebook.com/sharer/sharer.php?u={esc(qt(CFG["base"] + "/article/" + p["slug"], safe=""))}" target="_blank" rel="noopener">فيسبوك</a></div>
  </article>
  <aside class="rail article-rail">
    <div class="box"><h3 class="box-title">اقرأ كمان</h3>{"".join(f'<a class="rail-item" href="/article/{r["slug"]}.html"><b>{esc(r["title"])}</b><span>{rel(r["dt"], now)}</span></a>' for r in related)}</div>
    <div class="box box-dark"><h3 class="box-title">عندك معلومة؟</h3><p>لو عندك تفاصيل أو تصحيح لهذا الخبر، ابعتلنا.</p><a class="box-link" href="/contact.html">تواصل معنا ←</a></div>
  </aside>
</main>
{footer()}'''
    (OUT / "article").mkdir(exist_ok=True)
    (OUT / "article" / f'{p["slug"]}.html').write_text(body, encoding="utf-8")

def build_category(key, posts, now):
    c = CATS[key]
    items = [p for p in posts if p["category"] == key]
    body = f'''{head(c["name"] + " | " + CFG["name"], f'أخبار وترندات {c["name"]} بصياغة أصلية ومصادر معلنة.', f'/category/{key}.html')}
{header(f'/category/{key}.html')}
<main class="wrap">
  <h1 class="page-title">{esc(c["name"])}</h1>
  <p class="page-sub">{len(items)} خبر في هذا القسم</p>
  <section class="grid">{"".join(card(p, now) for p in items) or "<p>لا توجد أخبار بعد.</p>"}</section>
</main>
{footer()}'''
    (OUT / "category").mkdir(exist_ok=True)
    (OUT / "category" / f"{key}.html").write_text(body, encoding="utf-8")

PAGES = {
 "about": ("من نحن", "ترنداوي موقع مصري يتابع الترندات وأخبار الفن والكورة والاقتصاد، ويكتبها بصياغة أصلية مع ذكر المصادر.", [
   ("فكرة الموقع", "الناس بتتكلم كل يوم عن عشرات الحاجات: مباراة، مسلسل، سعر ذهب، فيديو منتشر. ترنداوي يجمع اللي بيتكلم عنه الناس فعلًا في مصر، ويكتب عنه خبرًا قصيرًا واضحًا يفهم منه القارئ الحكاية من أولها."),
   ("ما لا نفعله", "لا ننسخ نصًا من موقع آخر، ولا نعيد نشر بيانات صحفية كما هي، ولا ننشر خبرًا من مصدر واحد غير موثوق. كل خبر يمر على مراجعة بشرية قبل النشر."),
   ("من نحن", "الموقع يبنيه ويحرره فريق صغير، ومحتواه تجريبي في هذه المرحلة."),
 ]),
 "editorial": ("سياسة النشر", "قواعد التحرير والمراجعة والمصادر في ترنداوي.", [
   ("المصادر", "كل خبر يُنشر هنا يستند إلى مصدر واحد على الأقل يمكن التحقق منه، ونضع رابط المصدر في نهاية الخبر. عندما يكون الخبر غير مؤكد، نقول ذلك صراحة بدلًا من تقديمه كحقيقة."),
   ("المراجعة", "لا يُنشر أي خبر آليًا دون مراجعة. نتحقق من الأسماء والأرقام والتواريخ، ونضيف السياق الذي يجعل الخبر مفهومًا لمن لم يتابع الحدث."),
   ("التصحيح", "لو أخطأنا، نصحح الخبر ونذكر أن التصحيح حدث. يمكن إرسال التصحيحات عبر صفحة «اتصل بنا»."),
   ("المحتوى الممنوع", "لا ننشر خطاب كراهية أو محتوى جنسيًا أو محتوى يقتحم خصوصية الأفراد، ولا ننشر اتهامات جزائية دون سند. نتجنب في هذه المرحلة الموضوعات السياسية والأمنية."),
   ("الإعلانات", "قد يحتوي الموقع على إعلانات. الإعلانات تظهر بعلامة واضحة ومنفصلة عن المحتوى، ولا نسمح بإعلانات تتخفى في شكل أخبار."),
 ]),
 "privacy": ("الخصوصية", "كيف يتعامل ترنداوي مع بيانات الزوار وملفات تعريف الارتباط.", [
   ("ما نجمعه", "نجمع إحصاءات مجهولة عن الزيارات: الصفحات المقروءة، ونوع الجهاز، والمصدر. لا نطلب تسجيلًا ولا نجمع بيانات شخصية إلا إذا راسلتنا بنفسك."),
   ("الكوكيز والإعلانات", "قد يستخدم الموقع أو شركاؤه ملفات تعريف الارتباط لعرض إعلانات مناسبة ولقياس الأداء. يمكنك تعطيل الكوكيز من إعدادات المتصفح، وقد يتأثر بعض المحتوى بذلك."),
   ("خدمات الطرف الثالث", "نستخدم خدمات إحصاءات ومحتوى خارجية، ولكل خدمة سياسة خصوصية مستقلة. روابط المصادر تنقلك إلى مواقع أخرى لا نتحكم في سياساتها."),
   ("التواصل", f"لأي سؤال عن الخصوصية راسلنا على {CFG['email']}."),
 ]),
 "contact": ("اتصل بنا", "للتصحيحات والمعلومات والاستفسارات.", [
   ("راسلنا", f"البريد: {CFG['email']}. نرد عادة خلال يوم عمل."),
   ("تصحيح خبر", "اذكر رابط الخبر وما تراه غير صحيح، وأرفق مصدرًا إن أمكن. نراجع كل طلب."),
   ("اقتراح ترند", "لو شفت حاجة الناس بتتكلم عنها ومحتاجة تفسير، ابعتلنا الرابط."),
 ]),
}

def build_pages(now):
    for slug, (title, desc, sections) in PAGES.items():
        body_html = "".join(f"<h2>{esc(h)}</h2><p>{esc(x)}</p>" for h, x in sections)
        body = f'''{head(title + " | " + CFG["name"], desc, f"/{slug}.html")}
{header("")}
<main class="wrap narrow">
  <h1 class="page-title">{esc(title)}</h1>
  <div class="article-body static-body">{body_html}</div>
</main>
{footer()}'''
        (OUT / f"{slug}.html").write_text(body, encoding="utf-8")

def build_feeds(posts):
    items = "".join(f'''<item><title>{esc(p["title"])}</title><link>{CFG["base"]}/article/{p["slug"]}</link>
<guid>{CFG["base"]}/article/{p["slug"]}</guid><pubDate>{p["dt"].strftime("%a, %d %b %Y %H:%M:%S %z")}</pubDate>
<description>{esc(p["summary"])}</description></item>''' for p in posts)
    rss = f'''<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel>
<title>{esc(CFG["name"])}</title><link>{CFG["base"]}</link><language>ar</language>
<description>{esc(CFG["tagline"])}</description>{items}</channel></rss>'''
    (OUT / "rss.xml").write_text(rss, encoding="utf-8")

    today = datetime.datetime.now(CAIRO).date().isoformat()
    entries = [("/", today)]
    entries += [(f'/article/{p["slug"]}', p["dt"].date().isoformat()) for p in posts]
    entries += [(f"/category/{k}", today) for k in CATS]
    entries += [(f"/{pg}", today) for pg in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    for u, lm in entries:
        sm += f'<url><loc>{CFG["base"] + u}</loc><lastmod>{lm}</lastmod></url>'
    sm += "</urlset>"
    (OUT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (OUT / "3c1617088ed4ca3c50fa570894d5bb20.txt").write_text("3c1617088ed4ca3c50fa570894d5bb20", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {CFG['base']}/sitemap.xml\n", encoding="utf-8")


def build_404(now):
    body = f'''{head("الصفحة غير موجودة | " + CFG["name"], "الصفحة التي تبحث عنها غير موجودة على ترنداوي.", "/404.html", extra='<meta name="robots" content="noindex">')}
{header("")}
<main class="wrap narrow">
  <h1 class="page-title">الصفحة غير موجودة</h1>
  <div class="article-body static-body">
    <p>الرابط الذي فتحته لم يعد موجودًا، أو أنه لم يكن صحيحًا من الأصل. يمكن أن يكون الخبر قد نُقل إلى رابط آخر، أو أن هناك خطأ في الكتابة.</p>
    <p>من هنا تقدر تكمل: <a href="/">الرئيسية</a> فيها آخر الأخبار، أو تختار القسم من الأقسام في أعلى الصفحة.</p>
  </div>
</main>
{footer()}'''
    (OUT / "404.html").write_text(body, encoding="utf-8")


def build_og_images(posts):
    """Share-preview JPEGs: 1200x630, centre-cropped from each post image. WhatsApp and
    Facebook crawlers drop WebP previews, so og:image must be JPEG."""
    from PIL import Image
    ogdir = OUT / "og"
    ogdir.mkdir(exist_ok=True)
    def make(src, dst):
        try:
            im = Image.open(src).convert("RGB")
        except Exception:
            return
        w, h = im.size
        tr = 1200 / 630
        if w / h > tr:
            nw = int(h * tr); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
        else:
            nh = int(w / tr); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
        im.resize((1200, 630), Image.LANCZOS).save(dst, "JPEG", quality=88, optimize=True)
    make(ROOT / "static" / "og-default.webp", OUT / "static" / "og-default.jpg")
    for p in posts:
        if not p.get("image"):
            continue
        src = ROOT / p["image"].lstrip("/")
        if src.exists():
            make(src, ogdir / (p["slug"] + ".jpg"))


def clean_urls():
    """Rewrite emitted HTML to canonical clean URLs (no .html), matching Cloudflare Pages routing."""
    for f in OUT.rglob("*.html"):
        t = f.read_text(encoding="utf-8")
        t2 = (t.replace('"/index.html"', '"/"')
               .replace('href="/index.html"', 'href="/"')
               .replace('.html"', '"'))
        if t2 != t:
            f.write_text(t2, encoding="utf-8")

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copytree(ROOT / "static", OUT / "static")
    posts = load_posts()
    build_og_images(posts)
    now = datetime.datetime.now(CAIRO)
    build_index(posts, now)
    for p in posts: build_article(p, posts, now)
    for k in CATS: build_category(k, posts, now)
    build_pages(now)
    build_feeds(posts)
    build_404(now)
    clean_urls()
    print(f"built {len(posts)} posts, {len(list(OUT.rglob('*.html')))} html files -> {OUT}")

if __name__ == "__main__":
    main()
