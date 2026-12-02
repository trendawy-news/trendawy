#!/usr/bin/env python3
"""Pull Google Trends (Egypt) and build a ranked queue of story candidates.
Free, no API key. Writes data/trends.json (for the ticker) and data/queue.json (work queue)."""
import json, pathlib, re, sys, urllib.request, datetime
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).parent
DATA = ROOT / "data"; DATA.mkdir(exist_ok=True)
NS = {"ht": "https://trends.google.com/trending/rss"}
FEED = "https://trends.google.com/trending/rss?geo=EG"

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (TrendawyBot/0.1)"})
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.read()

def traffic_value(s):
    m = re.search(r"(\d[\d,]*)", s or "")
    return int(m.group(1).replace(",", "")) if m else 0

def load_published():
    out = []
    for f in (ROOT / "content" / "posts").glob("*.json"):
        p = json.loads(f.read_text(encoding="utf-8"))
        out.append(p["title"])
    return out

def overlap(a, b):
    ta = set(re.findall(r"\w+", a.lower())); tb = set(re.findall(r"\w+", b.lower()))
    if not ta or not tb: return 0
    return len(ta & tb) / max(1, min(len(ta), len(tb)))

def main():
    root = ET.fromstring(fetch(FEED))
    now = datetime.datetime.now(datetime.timezone.utc)
    published = load_published()
    trends, queue = [], []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        if not title: continue
        traffic = it.findtext("ht:approx_traffic", default="", namespaces=NS)
        pub = it.findtext("pubDate") or ""
        news = []
        for ni in it.findall("ht:news_item", NS):
            news.append({
                "title": ni.findtext("ht:news_item_title", default="", namespaces=NS),
                "url": ni.findtext("ht:news_item_url", default="", namespaces=NS),
                "source": ni.findtext("ht:news_item_source", default="", namespaces=NS),
            })
        try:
            ts = datetime.datetime.strptime(pub, "%a, %d %b %Y %H:%M:%S %z")
        except ValueError:
            ts = now
        age_h = max(0.0, (now - ts).total_seconds() / 3600)
        score = traffic_value(traffic) * (1 + 0.35 * len(news)) / (1 + age_h / 12)
        rec = {"title": title, "traffic": traffic, "score": round(score, 1),
               "published": ts.isoformat(), "news": news}
        trends.append(rec)
        if any(overlap(title, t) > 0.6 for t in published):
            continue
        if not news:
            continue
        rec["status"] = "needs_draft"
        rec["brief"] = news[0]["title"]
        queue.append(rec)
    trends.sort(key=lambda r: r["score"], reverse=True)
    queue.sort(key=lambda r: r["score"], reverse=True)
    # preserve editorial state across refreshes
    try:
        prev = json.loads((DATA / "queue.json").read_text(encoding="utf-8"))
    except Exception:
        prev = []
    prev_state = {r["title"]: (r.get("status"), r.get("post"), r.get("skip_reason")) for r in prev}
    for r in queue:
        st = prev_state.get(r["title"])
        if st and st[0] in ("published", "skipped"):
            r["status"] = st[0]
            if st[1]:
                r["post"] = st[1]
            if st[2]:
                r["skip_reason"] = st[2]
    (DATA / "trends.json").write_text(json.dumps(trends[:12], ensure_ascii=False, indent=1), encoding="utf-8")
    (DATA / "queue.json").write_text(json.dumps(queue, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(trends)} trends, {len(queue)} queued for drafting")
    for r in queue[:6]:
        print(f'  {r["traffic"]:>7}  {r["title"]}  <- {r["news"][0]["source"]}')

if __name__ == "__main__":
    main()
