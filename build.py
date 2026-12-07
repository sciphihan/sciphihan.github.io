#!/usr/bin/env python3
"""Build the static site (English at the root, German under de/).
Page text lives in content/*.html (EN) and content/de/*.html (DE).
Run: python3 build.py   Preview: python3 -m http.server 8000"""
import pathlib, html

ROOT = pathlib.Path(__file__).parent
# Where reviewers send feedback (GitHub Issues; needs a GitHub account. Email alternative: mailto:team@sciphihan.de)
FEEDBACK_URL = "https://github.com/sciphihan/sciphihan.github.io/issues/new"

TEAM = [("Amir Latifi", "Amir_Latifi.jpg"), ("Anni Bukowski", "Anni_Bukowski.jpg"),
        ("Johannes Baer", "Johannes_Baer.jpg"), ("Kristina Malzahn", "Kristina_Malzahn.jpg"),
        ("Seung Hoon Hahm", "Seung_Hoon-Hahm.jpg"),
        ("Paulina Oppermann", "Paulina_Oppermann_.jpg")]

# page key -> filename (same in both languages)
FILES = {"home": "index.html", "call": "call-for-abstracts.html", "programme": "programme.html",
         "faq": "faq.html", "team": "team.html", "imprint": "imprint.html", "privacy": "privacy.html"}
NAV_KEYS = ["home", "call", "programme", "faq", "team", "imprint"]

L = {
 "en": dict(
  bldg="Building 1150", prefix="", other="de", other_label="Deutsch", html_lang="en",
  nav={"home": "Home", "call": "Call for Abstracts", "programme": "Programme", "faq": "Q&A",
       "team": "Team", "imprint": "Contact / Imprint"},
  titles={"home": "Home", "call": "Call for Abstracts", "programme": "Programme",
          "faq": "Q&A / Helpful Infos", "team": "Team", "imprint": "Contact / Imprint", "privacy": "Privacy Policy"},
  draft="Draft preview – ", feedback="send us your feedback",
  desc="Sci|Phi|Han Student Conference on science and philosophy, Leibniz University Hannover.",
  logo_alt="Institute of Philosophy, Leibniz University Hannover",
  inst="Institute of Philosophy", imprint="Contact / Imprint", privacy="Privacy Policy",
  emblem="Sci|Phi|Han emblem", conf="Conference", date="Hannover, 2027 – dates to be announced",
  cta="Call for Abstracts", loc="Location", city="Hannover, Germany",
  uni="Gottfried Wilhelm Leibniz University", dept="Institute of Philosophy",
  tagline="Science and Philosophy – Shared History, Diverging Paths?",
  intro="The first edition of the SciPhiHan Student Conference explores the relationship between science and philosophy, their history and their future direction – brought forward by Bachelor and Master students.",
  more="Read the full call for abstracts →",
  programme="The programme will be announced soon. Check back here for the schedule.",
  team_h="The SciPhiHan Team"),
 "de": dict(
  bldg="Gebäude 1150", prefix="de/", other="en", other_label="English", html_lang="de",
  nav={"home": "Start", "call": "Call for Abstracts", "programme": "Programm", "faq": "Q&A",
       "team": "Team", "imprint": "Kontakt / Impressum"},
  titles={"home": "Start", "call": "Call for Abstracts", "programme": "Programm",
          "faq": "Q&A / Hilfreiche Infos", "team": "Team", "imprint": "Impressum / Kontakt", "privacy": "Datenschutzerklärung"},
  draft="Entwurfsvorschau – ", feedback="gebt uns Feedback",
  desc="Sci|Phi|Han Studierendenkonferenz zu Wissenschaft und Philosophie, Leibniz Universität Hannover.",
  logo_alt="Institut für Philosophie, Leibniz Universität Hannover",
  inst="Institut für Philosophie", imprint="Kontakt / Impressum", privacy="Datenschutzerklärung",
  emblem="Sci|Phi|Han-Emblem", conf="Konferenz", date="Hannover, 2027 – Termine folgen",
  cta="Call for Abstracts", loc="Veranstaltungsort", city="Hannover, Deutschland",
  uni="Gottfried Wilhelm Leibniz Universität",  dept="Institut für Philosophie",
  tagline="Wissenschaft und Philosophie – gemeinsame Geschichte, getrennte Wege?",
  intro="Die erste SciPhiHan Studierendenkonferenz untersucht das Verhältnis von Wissenschaft und Philosophie, ihre Geschichte und ihre zukünftige Ausrichtung – eingebracht von Bachelor- und Masterstudierenden.",
  more="Den vollständigen Call for Abstracts lesen →",
  programme="Das Programm wird in Kürze bekanntgegeben. Schaut bald wieder vorbei.",
  team_h="Das SciPhiHan-Team"),
}

def layout(lang, key, title, body):
    t = L[lang]; up = "../" if lang == "de" else ""
    fname = FILES[key]
    # the language prefix is added to nav links via a path relative to the current page
    nav = "".join(f'<a href="{FILES[k]}"{" aria-current=page" if k == key else ""}>{t["nav"][k]}</a>' for k in NAV_KEYS)
    o = L[t["other"]]
    other_href = ("../" if lang == "de" else "de/") + fname
    return f"""<!doctype html>
<html lang="{t['html_lang']}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Sci|Phi|Han</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="alternate" hreflang="{t['other']}" href="{other_href}">
<link rel="icon" href="{up}assets/img/home-logo-icon.png">
<link rel="stylesheet" href="{up}assets/style.css">
</head><body>
<div class="draft">{t['draft']}<a href="{FEEDBACK_URL}">{t['feedback']}</a></div>
<header class="site"><div class="wrap">
<a class="brand" href="index.html"><img src="{up}assets/img/home-logo-icon.png" alt="" width="36" height="36">Sci|Phi|Han</a>
<nav>{nav}<a class="lang" href="{other_href}" lang="{t['other']}" hreflang="{t['other']}">{t["other_label"]}</a></nav></div></header>
<main>{body}</main>
<footer class="site"><div class="wrap">
<img src="{up}assets/img/Logo_IPhil-128.png" alt="{html.escape(t['logo_alt'])}" width="64" height="64">
<p>{t['inst']} · Im Moore 23 · 30167 Hannover ({t['bldg']}) · <a href="mailto:team@sciphihan.de">team@sciphihan.de</a><br>
<a href="{FILES['imprint']}">{t['imprint']}</a> · <a href="{FILES['privacy']}">{t['privacy']}</a></p>
</div></footer></body></html>"""

def content(lang, name):
    p = ROOT / "content" / ("de" if lang == "de" else "") / f"{name}.html"
    return p.read_text(encoding="utf8")

def prose(title, inner):
    return f'<article class="wrap prose"><h1>{title}</h1>{inner}</article>'

def bodies(lang):
    t = L[lang]; up = "../" if lang == "de" else ""
    cards = "".join(f'<figure><img src="{up}assets/team/{f}" alt="{n}" loading="lazy"><figcaption>{n}</figcaption></figure>' for n, f in TEAM)
    home = f"""
<section class="hero"><div class="wrap">
<img src="{up}assets/img/home-logo-2.png" alt="{t['emblem']}" class="emblem">
<h1><span class="grad">Sci|Phi|Han</span><small>{t['conf']}</small></h1>
<p class="date">{t['date']}</p>
<p><a class="btn" href="{FILES['call']}">{t['cta']}</a></p>
</div></section>
<section class="band" style="background-image:linear-gradient(rgba(249,250,254,.88),rgba(249,250,254,.88)),url({up}assets/img/home-location-bg_1.jpg)">
<div class="wrap"><h2>{t['loc']}</h2><hr>
<p><strong>{t['city']}</strong><br>{t['uni']}<br>{t['dept']}<br>Im Moore 23<br>30167 Hannover ({t['bldg']})</p></div></section>
<section class="wrap prose"><h2>{t['tagline']}</h2>
<p>{t['intro']}</p>
<p><a href="{FILES['call']}">{t['more']}</a></p></section>"""
    ti = t["titles"]
    return {
        "home": (ti["home"], home),
        "call": (ti["call"], prose(ti["call"] if lang == "en" else "Call for Abstracts", content(lang, "call"))),
        "programme": (ti["programme"], prose(ti["programme"], f"<p>{t['programme']}</p>")),
        "faq": (ti["faq"], prose(ti["faq"].replace("&", "&amp;"), content(lang, "faq"))),
        "team": (ti["team"], f'<article class="wrap prose"><h1>{t["team_h"]}</h1><div class="team">{cards}</div></article>'),
        "imprint": (ti["imprint"], prose(ti["imprint"], content(lang, "imprint"))),
        "privacy": (ti["privacy"], prose(ti["privacy"], content(lang, "privacy"))),
    }

(ROOT / "de").mkdir(exist_ok=True)
n = 0
for lang in L:
    for key, (title, body) in bodies(lang).items():
        out = ROOT / L[lang]["prefix"] / FILES[key]
        out.write_text(layout(lang, key, title, body), encoding="utf8"); n += 1
print(f"built {n} pages")
