"""Guard against a frozen front page.

Run before reporting a shift done: python3 scripts/freshness.py
Exits 1 with a message if out/index.html is older than today or if the lead
story is not the newest published post.
"""
import datetime, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CAIRO = datetime.timezone(datetime.timedelta(hours=2))
today = datetime.datetime.now(CAIRO).date()

idx = (ROOT / "out" / "index.html").read_text(encoding="utf-8")
m = re.search(r'data-build="([^"]+)"', idx)
built = m.group(1) if m else None

posts = []
for f in (ROOT / "content" / "posts").glob("*.json"):
    d = json.loads(f.read_text(encoding="utf-8"))
    posts.append((datetime.datetime.fromisoformat(d["published"]).astimezone(CAIRO), d["slug"]))
posts.sort(reverse=True)
newest_dt, newest_slug = posts[0]

lead = re.search(r'<h1 class="lead-title"><a href="/article/([^"]+)"', idx)
lead_slug = lead.group(1) if lead else None

problems = []
if built is None:
    problems.append("out/index.html has no build date marker")
if lead_slug != newest_slug:
    problems.append(f"lead is {lead_slug}, newest post is {newest_slug}")
if built:
    months = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
    want = f"{today.day} {months[today.month-1]} {today.year}"
    if built != want:
        problems.append(f"page built {built}, today is {want} - rebuild and push")

if problems:
    print("STALE:", "; ".join(problems))
    sys.exit(1)
print(f"fresh: built {built}, lead {lead_slug} (published {newest_dt:%Y-%m-%d %H:%M})")
