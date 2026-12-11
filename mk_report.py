import json, glob

rows = []
for f in glob.glob('/home/sandbox/trendawy/content/posts/*.json'):
    d = json.load(open(f, encoding='utf-8'))
    if (d.get('published') or '').startswith('2026-12-10'):
        rows.append((d['published'], d['title'], d['slug']))
rows.sort()

lines = []
lines.append("End-of-day report for 10 December. 21 posts today, 157 on the site.")
lines.append("")
for p, t, s in rows:
    lines.append("%s %s" % (p[11:16], t))
    lines.append("https://trendawy.pages.dev/article/%s.html" % s)
lines.append("")
lines.append("Images: every hero is an original generated image, credited صورة توضيحية من إنشاء ترنداوي.")
lines.append("")
lines.append("Corrections today: none. (The Giza fares post was corrected and reported this morning at 11:21.)")
lines.append("")
lines.append("Skipped, with reasons:")
lines.append("- أمين عمر (5000+): third item on the same referee story; posted twice already today.")
lines.append("- نادي ليفربول (1000+): transfer speculation only.")
lines.append("- مسيحية (1000+): religious and political. Out of scope.")
lines.append("- بي بي سي عربي (200+): UK visa ban on Eritreans, world politics. Out of scope.")
lines.append("- شريهان (200+): birthday photo session, nothing beyond pictures we cannot use.")
lines.append("- إعفاء موبايلات القادمين من الخارج (200+): 90 days in the official FAQ vs a 120-day extension reported in March. Would not publish a how-to with an unsettled number.")
lines.append("- أحمد العوضي (200+): Ramadan drama talk, thin.")
lines.append("- Algerian and European fixtures with no Egyptian angle, and the pyramids fc duplicate of the Pyramids match.")
lines.append("")
lines.append("Traffic: no numbers tonight. Cloudflare Web Analytics sits behind a sign-in and the browser profile is not signed in on cloudflare.com, so the dashboard bounced me to the login page. Same wall as last night. If you want a nightly traffic line, the browser needs to be signed into Cloudflare once, then I can read it every evening.")
lines.append("Google: a site:trendawy.pages.dev query returns nothing for our domain, which matches the known state from this morning's read (sitemap couldn't be fetched, homepage unknown to Google). The 10:00 read and the 10:05 sitemap live test run tomorrow as planned.")
lines.append("")
lines.append("Instagram: paused per your 8 December instruction, so nothing posted and nothing carried tonight.")
lines.append("")
lines.append("Two things worth knowing: Salah came off at half-time in Trabzonspor's 2-0 win; the Turkish press call it precautionary after fatigue, nothing serious. And the dollar closed 13 piasters higher at 54.29, the move I posted at 21:15.")
lines.append("")
lines.append("Next: 11 December 09:00 shift, then the Search Console read at 10:00 and the sitemap live test at 10:05.")

open('/tmp/daily.txt', 'w', encoding='utf-8').write("\n".join(lines) + "\n")
print(len(rows), "posts in report")
