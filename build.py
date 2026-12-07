#!/usr/bin/env python3
"""Build the static site: wraps content/*.html in a shared layout and writes *.html here.
Run: python3 build.py   Preview: python3 -m http.server 8000"""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
# Where reviewers send feedback. Swap for the GitHub Issues URL once the repo exists,
# (GitHub Issues; needs a GitHub account. Email alternative: mailto:team@sciphihan.de)
FEEDBACK_URL = "https://github.com/sciphihan/sciphihan.github.io/issues/new"

NAV = [("index.html", "Home"), ("call-for-abstracts.html", "Call for Abstracts"),
       ("programme.html", "Programme"), ("faq.html", "Q&A"), ("team.html", "Team"),
       ("imprint.html", "Contact / Imprint")]

TEAM = [("Amir Latifi", "Amir_Latifi.jpg"), ("Anni Bukowski", "Anni_Bukowski.jpg"),
        ("Johannes Baer", "Johannes_Baer.jpg"), ("Kristina Malzahn", "Kristina_Malzahn.jpg"),
        ("Seung Hoon Hahm", "Seung_Hoon-Hahm.jpg"),
        ("Paulina Oppermann", "Paulina_Oppermann_.jpg")]

def page(fname, title, body, hero=False):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Sci|Phi|Han Conference</title>
<meta name="description" content="Sci|Phi|Han Student Conference on science and philosophy, Leibniz University Hannover.">
<link rel="icon" href="assets/img/home-logo-icon.png">
<link rel="stylesheet" href="assets/style.css">
</head><body>
<div class="draft">Draft preview – <a href="{FEEDBACK_URL}">send us your feedback</a></div>
<header class="site"><div class="wrap">
<a class="brand" href="index.html"><img src="assets/img/home-logo-icon.png" alt="" width="36" height="36">Sci|Phi|Han</a>
<nav>{nav}</nav></div></header>
<main>{body}</main>
<footer class="site"><div class="wrap">
<img src="assets/img/Logo_IPhil.png" alt="Institute of Philosophy, Leibniz University Hannover" height="48">
<p>Institute of Philosophy · Lange Laube 6 · 30159 Hannover · <a href="mailto:team@sciphihan.de">team@sciphihan.de</a><br>
<a href="imprint.html">Contact / Imprint</a> · <a href="privacy.html">Privacy Policy</a></p>
</div></footer></body></html>"""

def content(name):
    return (ROOT / "content" / f"{name}.html").read_text(encoding="utf8")

def prose(title, inner):
    return f'<article class="wrap prose"><h1>{title}</h1>{inner}</article>'

pages = {}

pages["index.html"] = ("Home", """
<section class="hero"><div class="wrap">
<img src="assets/img/home-logo-2.png" alt="Sci|Phi|Han emblem" class="emblem">
<h1><span class="grad">Sci|Phi|Han</span><small>Conference</small></h1>
<p class="date">Hannover, 25.|26.07.2025</p>
<p><a class="btn" href="call-for-abstracts.html">Call for Abstracts</a></p>
</div></section>
<section class="band" style="background-image:linear-gradient(rgba(249,250,254,.88),rgba(249,250,254,.88)),url(assets/img/home-location-bg_1.jpg)">
<div class="wrap"><h2>Location</h2><hr>
<p><strong>Hannover, Germany</strong><br>Gottfried Wilhelm Leibniz University<br>
Institute of Philosophy<br>Lange Laube 6</p></div></section>
<section class="wrap prose"><h2>Science and Philosophy – Shared History, Diverging Paths?</h2>
<p>The first edition of the SciPhiHan Student Conference explores the relationship between science and philosophy, their history and their future direction – brought forward by Bachelor and Master students.</p>
<p><a href="call-for-abstracts.html">Read the full call for abstracts →</a></p></section>""")

pages["call-for-abstracts.html"] = ("Call for Abstracts", prose("Call for Abstracts", content("call")))

pages["programme.html"] = ("Programme", prose("Programme", "<p>The programme will be announced soon. Check back here for the schedule.</p>"))

pages["faq.html"] = ("Q&A / Helpful Infos", prose("Q&amp;A / Helpful Infos", content("faq")))

cards = "".join(f'<figure><img src="assets/team/{f}" alt="{n}" loading="lazy"><figcaption>{n}</figcaption></figure>' for n, f in TEAM)
pages["team.html"] = ("Team", f'<article class="wrap prose"><h1>The SciPhiHan Team</h1><div class="team">{cards}</div></article>')

pages["imprint.html"] = ("Contact / Imprint", prose("Contact / Imprint", content("imprint")))
pages["privacy.html"] = ("Privacy Policy", prose("Privacy Policy", content("privacy")))

for fname, (title, body) in pages.items():
    (ROOT / fname).write_text(page(fname, title, body), encoding="utf8")
print("built", ", ".join(pages))
