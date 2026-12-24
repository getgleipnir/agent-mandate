#!/usr/bin/env python3
"""Builds the redesigned home page ("one wire runs through the page").

Run from website/:  python3 _src/build_wire.py && python3 _src/build_site.py
Shared copy comes from build_wire.T, new copy from X below. Only languages that
have an entry in X get the new page, the others keep the page from build_wire.py.
Styles: public/assets/site.css. Scripts: public/assets/site.js, film.js.
"""
import json
from urllib.parse import quote

from build_wire import BASE, LABEL, LANGS, MAIL, PATHS, PUB, T, e

X = {}

X["de"] = dict(
    nav=[("why", "Warum"), ("how", "Ablauf"), ("list", "Beispiel"), ("start", "Mitmachen"), ("about", "Über uns"), ("faq", "Fragen")],
    menu="Menü",
    h1="Die Roboterzelle, die Schaltschränke verdrahtet",
    lead="Sie soll beide Enden eines Drahts anschließen, ihn in den Kanal legen und jeden Anschluss prüfen.",
    sim="Simulation. Gezeigt ist ein Arm von Franka.",
    why_h="So sehen 500 Drähte aus.",
    why_p="So viele stecken in einem durchschnittlichen Schaltschrank. Sie anzuschließen dauert rund 54 Stunden, etwa die Hälfte der gesamten Fertigungszeit.",
    wire="Draht", of="von", hour="Stunde",
    why_label="500 Drähte, die nacheinander zwischen Kanal und Klemmleiste angeschlossen werden",
    how_h="Draht für Draht, von der Ablage bis zur Prüfung",
    lapse_h="Und dann der nächste.",
    lapse_p="Eine kleine Platte mit 129 Drähten, Reihe für Reihe.",
    close_h="Drei Stellen, an denen es schwierig wird",
    close=[("pushin", "Push-in-Klemme", "Die Hülse muss die Öffnung treffen. Damit fängt die erste Zelle an."),
           ("screw", "Schraubklemme am Schütz", "Zwei Bewegungen zugleich: den Draht halten und die Schraube anziehen."),
           ("duct", "Verdrahtungskanal", "Der Draht ist biegsam und muss trotzdem dort liegen bleiben, wo er hingehört.")],
    list_h="Eine Verbindungsliste genügt",
    list_p="Welcher Draht geht von wo nach wo: Mehr Daten braucht der erste Test nicht. Tippen Sie auf eine Zeile, dann wird dieser Draht gelegt.",
    list_cols=["Draht", "von", "nach", "Länge"],
    list_note="Vereinfachtes Beispiel, keine Kundendaten. Die Länge ist aus dem gezeichneten Weg gerechnet.",
    list_label="Montageplatte von oben mit Netzteil, Steuerung, Relais und Klemmleiste",
    play="Weiterlegen", pause="Anhalten", reset="Platte leeren", laid="gelegt",
    foot_h="Zuerst haben wir Elektrikern zugesehen",
    foot_p="Bevor wir einen Roboter bauen, haben wir Elektriker bei der Arbeit gefilmt, aus ihrer eigenen Sicht. So wissen wir, was die Hände dabei wirklich tun.",
    foot_n=[("12 Stunden", "eigenes Videomaterial"), ("10.479", "beschriftete Arbeitsschritte")],
    start_h="Wir suchen Betriebe für die ersten Tests",
    start_p="Der erste Test mit Ihren Klemmleisten ist kostenlos. Wir wollen lernen, ob es mit Ihren Teilen funktioniert.",
    start=[("Zuerst ein Gespräch", "20 Minuten darüber, wie bei Ihnen verdrahtet wird: Mengen, Daten, was Sie schon probiert haben."),
           ("Dann eine Musterleiste", "Sie schicken uns eine Klemmleiste und Drähte. Wir beginnen mit Push-in-Klemmen und einem Querschnitt."),
           ("Dann das Ergebnis", "Sie bekommen die Messwerte: Steckkraft, Zeit pro Draht und wie viele Drähte ohne Eingriff saßen.")],
    road_h="Wo wir stehen",
    about_h="Gleipnir baut in Wien eine Zelle für genau diese Arbeit",
    about_p="Ivan Voloshyn hat Gleipnir 2026 gegründet. Wir arbeiten an einer Sache: einer Roboterzelle, die Schaltschränke verdrahtet.",
    name_h="Woher der Name kommt",
    name_p="Gleipnir ist in der nordischen Sage das Band, das den Wolf Fenrir hält. Es ist dünn wie Seide und reißt trotzdem nicht.",
    faq_h="Häufige Fragen",
    end_h="Wie viele Drähte stecken Sie pro Woche?",
    mail="E-Mail schreiben", tz="Gleipnir e.U., Wien",
)

X["en"] = dict(
    nav=[("why", "Why"), ("how", "How it works"), ("list", "Example"), ("start", "Take part"), ("about", "About"), ("faq", "Questions")],
    menu="Menu",
    h1="The robot cell that wires control cabinets",
    lead="It is meant to connect both ends of a wire, lay it into the duct and check every connection.",
    sim="Simulation. The arm shown is a Franka.",
    why_h="This is what 500 wires look like.",
    why_p="That is how many sit in an average control cabinet. Connecting them takes around 54 hours, about half of the total build time.",
    wire="Wire", of="of", hour="Hour",
    why_label="500 wires being connected one after another between a duct and a terminal strip",
    how_h="Wire by wire, from the tray to the pull test",
    lapse_h="And then the next one.",
    lapse_p="A small panel with 129 wires, row by row.",
    close_h="Three places where it gets difficult",
    close=[("pushin", "Push-in terminal", "The ferrule has to meet the opening. This is where the first cell starts."),
           ("screw", "Screw terminal on a contactor", "Two movements at once: hold the wire and tighten the screw."),
           ("duct", "Wire duct", "The wire bends, and still has to stay where it belongs.")],
    list_h="A connection list is enough",
    list_p="Which wire goes from where to where: the first test needs no other data. Tap a row and that wire is laid.",
    list_cols=["Wire", "from", "to", "Length"],
    list_note="Simplified example, no customer data. The length is calculated from the route drawn here.",
    list_label="Mounting plate from above with power supply, controller, relays and terminal strip",
    play="Keep laying", pause="Pause", reset="Clear the plate", laid="laid",
    foot_h="First we watched electricians",
    foot_p="Before building a robot, we filmed electricians at work, from their own eyes. That is how we know what the hands really do.",
    foot_n=[("12 hours", "of our own footage"), ("10,479", "labelled work steps")],
    start_h="We are looking for shops for the first tests",
    start_p="The first test with your terminal strips is free. We want to learn whether it works with your parts.",
    start=[("First a conversation", "20 minutes about how wiring works in your shop: volumes, data, what you have already tried."),
           ("Then a sample strip", "You send us a terminal strip and wires. We start with push-in terminals and one wire size."),
           ("Then the result", "You get the measurements: insertion force, time per wire and how many wires went in without help.")],
    road_h="Where we are",
    about_h="In Vienna, Gleipnir is building a cell for exactly this work",
    about_p="Ivan Voloshyn founded Gleipnir in 2026. We work on one thing: a robot cell that wires control cabinets.",
    name_h="Where the name comes from",
    name_p="In Norse myth, Gleipnir is the ribbon that holds the wolf Fenrir. It is as thin as silk and still does not break.",
    faq_h="Common questions",
    end_h="How many wires do you insert per week?",
    mail="Write an email", tz="Gleipnir e.U., Vienna",
)

LOGO = ('<svg viewBox="0 0 34 30" aria-hidden="true"><g fill="none" stroke="#F26A1B" stroke-linecap="round">'
        '<path d="M3 23 C 9 5, 16 30, 21 13 S 31 8, 31 8" stroke-width="3"/>'
        '<path d="M3 27 C 9 11, 16 34, 21 18 S 31 13, 31 13" stroke-opacity=".5" stroke-width="1.8"/></g></svg>')

# One feed-through terminal block, seen from above: two wire openings with their release slots.
BLOCK = ('<svg class="block" viewBox="0 0 60 220" aria-hidden="true"><use href="#tb"/></svg>')
DEFS = """<svg width="0" height="0" class="defs" aria-hidden="true"><defs>
<linearGradient id="g-body" x1="0" x2="1"><stop offset="0" stop-color="#F4F5F2"/><stop offset=".12" stop-color="#E4E6E2"/><stop offset=".9" stop-color="#D6D9D4"/><stop offset="1" stop-color="#A9ADA8"/></linearGradient>
<radialGradient id="g-hole" cx=".5" cy=".38" r=".62"><stop offset="0" stop-color="#15181A"/><stop offset=".62" stop-color="#2B2F31"/><stop offset="1" stop-color="#8E938F"/></radialGradient>
<g id="tb"><rect x="1" y="1" width="58" height="218" rx="3" fill="url(#g-body)"/>
<rect x="8" y="88" width="44" height="44" rx="2" fill="#FBFBF9" stroke="#B9BDB8"/>
<circle cx="30" cy="30" r="17" fill="url(#g-hole)"/><rect x="17" y="56" width="26" height="20" rx="2" fill="#F26A1B"/><rect x="22" y="64" width="16" height="4" fill="#8A3506"/>
<circle cx="30" cy="190" r="17" fill="url(#g-hole)"/><rect x="17" y="144" width="26" height="20" rx="2" fill="#F26A1B"/><rect x="22" y="152" width="16" height="4" fill="#8A3506"/></g>
</defs></svg>"""


def duct(side):
    """A wire duct across the whole page. The long wire changes sides inside it."""
    return '<div class="duct" data-duct="%s" aria-hidden="true"><canvas></canvas></div>' % side


def page(lang, canonical_path):
    t, x = T[lang], X[lang]
    mail = "mailto:%s?subject=%s" % (MAIL, quote(t["subject"]))
    canon = BASE + canonical_path
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, "/" if l == "en" else PATHS[l]) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s/">' % BASE
    langs = "".join('<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (PATHS[l], l, l, ' aria-current="page"' if l == lang else "", LABEL[l]) for l in ["de", "en", "cs", "sk"])
    nav = "".join('<a href="#%s">%s</a>' % (i, e(n)) for i, n in x["nav"])
    vl = "de" if lang == "de" else "en"
    facts = "".join("<li><h3>%s</h3><p>%s</p></li>" % (e(h), e(p)) for h, p in t["facts"])
    steps = "".join("<li><h3>%s</h3><p>%s</p></li>" % (e(h), e(p)) for _, h, p in t["steps"])
    close = "".join(
        '<figure class="shot shot-%s"><video muted loop playsinline preload="none" poster="/assets/media/sim_%s.jpg" data-src="/assets/media/sim_%s.mp4" aria-label="%s: %s"></video>'
        "<figcaption><b>%s</b> %s</figcaption></figure>" % (n, n, n, e(t["pill"]), e(h), e(h), e(p)) for n, h, p in x["close"])
    clips = "".join('<figure><video muted loop playsinline preload="none" poster="/assets/media/clip_%d.jpg" data-src="/assets/media/clip_%d.mp4" aria-label="%s"></video><figcaption>%s</figcaption></figure>' % (n, n, e(c), e(c)) for n, c in zip([1, 3, 5], t["caps"]))
    nums = "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (e(d), e(n)) for n, d in x["foot_n"])
    start = "".join("<li><h3>%s</h3><p>%s</p></li>" % (e(h), e(p)) for h, p in x["start"])
    road = "".join('<li%s>%s<div><span class="when">%s</span><h3>%s</h3><p>%s</p></div></li>' % (' class="now"' if i == 0 else "", BLOCK, e(w), e(h), e(p)) for i, (w, h, p, _) in enumerate(t["rungs"]))
    about = "".join("<div><h3>%s</h3><p>%s</p></div>" % (e(h), e(p)) for h, p in t["about"][1:] + [(x["name_h"], x["name_p"])])
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in t["faq"])
    cols = "".join("<th scope=\"col\">%s</th>" % e(c) for c in x["list_cols"])
    ui = {k: x[k] for k in ("play", "pause", "laid", "wire", "of", "hour")}
    ui["lang"] = lang
    org = {"@context": "https://schema.org", "@type": "Organization", "name": "Gleipnir", "url": BASE + "/", "logo": BASE + "/assets/icons/icon-512.png", "email": MAIL,
           "description": T["en"]["desc"], "disambiguatingDescription": "Gleipnir (getgleipnir.com) is a Vienna-based startup."}
    faqld = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#101314">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Gleipnir"><meta property="og:url" content="{canon}"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:image" content="{BASE}/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<link rel="preload" href="/assets/fonts/barlow-semi-condensed-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
<script src="/assets/film.js" defer></script>
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faqld, ensure_ascii=False)}</script>
</head>
<body data-ui="{e(json.dumps(ui, ensure_ascii=False))}">
<a class="skip" href="#main">{e(t['skip'])}</a>
{DEFS}
<header class="top" id="top">
  <div class="wrap">
    <a class="brand" href="{PATHS[lang]}">{LOGO}Gleipnir</a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <nav class="langs" aria-label="Language">{langs}</nav>
    <a class="btn btn-sm" href="{mail}">{e(t['cta1'])}</a>
    <details class="menu"><summary>{e(x['menu'])}</summary><div>{nav}<a href="{mail}">{e(t['cta1'])}</a></div></details>
  </div>
</header>

<main id="main">
<section class="hero">
  <div class="hero-media"><video muted loop playsinline preload="none" poster="/assets/media/sim_hero.jpg" aria-hidden="true" data-src="/assets/media/sim_hero.mp4"></video></div>
  <div class="wrap">
    <h1>{e(x['h1'])}</h1>
    <p class="lead">{e(x['lead'])}</p>
    <div class="cta"><a class="btn" href="{mail}">{e(t['cta1'])}</a><a class="link" href="#how">{e(t['cta2'])}</a></div>
    <p class="status">{e(t['status'])}</p>
  </div>
  <p class="simnote">{e(x['sim'])}</p>
</section>

<section class="why" id="why">
  <div class="wrap why-top">
    <h2>{e(x['why_h'])}</h2>
    <p class="lede">{e(x['why_p'])}</p>
  </div>
  <div class="curtain" role="img" aria-label="{e(x['why_label'])}"><canvas></canvas></div>
  <div class="wrap why-count"><p class="count"><span id="n-wire">{e(x['wire'])} 500 {e(x['of'])} 500</span><span id="n-hour">{e(x['hour'])} 54 {e(x['of'])} 54</span></p><p class="fine">{e(t['source'])}</p></div>
  <div class="wrap"><ul class="facts">{facts}</ul></div>
</section>

<section class="how" id="how">
  <div class="wrap"><h2>{e(x['how_h'])}</h2></div>
  <div class="film" id="film"><div class="film-in">
    <canvas role="img" aria-label="{e(t['sim_label'])}"></canvas>
    <video class="film-plain" controls muted playsinline preload="none" poster="/assets/media/sim_main_{vl}.jpg" aria-label="{e(t['sim_label'])}" src="/assets/media/sim_main_{vl}.mp4"></video>
    <div class="wrap film-text"><ol class="steps">{steps}</ol><div class="film-bar" aria-hidden="true"><i></i><i></i><i></i><i></i></div></div>
    <span class="film-tag">{e(t['pill'])}</span>
  </div></div>
  <div class="wrap lapse">
    <div><h2>{e(x['lapse_h'])}</h2><p class="lede">{e(x['lapse_p'])}</p></div>
    <figure><video muted loop playsinline preload="none" poster="/assets/media/sim_lapse_{vl}.jpg" aria-label="{e(t['lapse_label'])}" data-src="/assets/media/sim_lapse_{vl}.mp4"></video></figure>
    <p class="fine">{e(t['lapse_note'])}</p>
  </div>
  <div class="wrap close"><h2>{e(x['close_h'])}</h2>{close}<p class="fine">{e(t['sim_note'])}</p></div>
</section>

<div class="run" id="run">
<svg class="long" aria-hidden="true"><path class="l0"/><path class="l1"/><path class="l2"/></svg>
{duct('in')}
<section class="list" id="list">
  <div class="wrap list-grid">
    <div class="list-text"><h2>{e(x['list_h'])}</h2><p class="lede">{e(x['list_p'])}</p></div>
    <div class="plate" role="img" aria-label="{e(x['list_label'])}"><svg id="plate" viewBox="0 0 600 600" aria-hidden="true"></svg></div>
    <div class="list-side">
      <div class="scroller" tabindex="0" role="region" aria-label="{e(x['list_h'])}"><table><thead><tr>{cols}</tr></thead><tbody id="rows"></tbody></table></div>
      <div class="ctl"><button type="button" class="btn btn-sm" id="play">{e(x['play'])}</button><button type="button" class="link" id="reset">{e(x['reset'])}</button><span id="laid" class="fine"></span></div>
      <p class="fine">{e(x['list_note'])}</p>
    </div>
  </div>
</section>
{duct('left')}
<section class="start" id="start">
  <div class="wrap start-grid"><div><h2>{e(x['start_h'])}</h2><p class="lede">{e(x['start_p'])}</p><a class="btn" href="{mail}">{e(t['cta1'])}</a></div><ol>{start}</ol></div>
  <div class="wrap"><h2 class="h-road">{e(x['road_h'])}</h2></div>
  <div class="rail"><ol class="wrap">{road}</ol></div>
</section>
{duct('right')}
<section class="foot-age" id="footage">
  <div class="wrap fgrid"><div><h2>{e(x['foot_h'])}</h2><p class="lede">{e(x['foot_p'])}</p><dl>{nums}</dl><a class="link" href="/data/">{e(t['f_link'])}</a></div><div class="clips">{clips}</div></div>
</section>
<section class="about" id="about">
  <div class="wrap"><h2>{e(x['about_h'])}</h2><p class="lede">{e(x['about_p'])}</p><div class="about-grid">{about}</div></div>
</section>
{duct('left')}
<section class="faq" id="faq"><div class="wrap faq-grid"><h2>{e(x['faq_h'])}</h2><div>{faq}</div></div></section>
<section class="end" id="contact">
  <div class="wrap"><h2>{e(x['end_h'])}</h2><p class="lede">{e(t['c_p'])}</p><div class="cta"><a class="btn" href="{mail}">{e(x['mail'])}</a><span class="addr">{MAIL}</span></div></div>
  <div class="strip" id="strip" aria-hidden="true"><canvas></canvas></div>
</section>
</div>
</main>
<footer class="foot"><div class="wrap"><span>© 2026 {e(x['tz'])}</span><nav aria-label="Footer"><a href="/data/">{e(t['foot'][0])}</a><a href="/imprint">{e(t['foot'][1])}</a><a href="/privacy">{e(t['foot'][2])}</a></nav></div></footer>
</body>
</html>
"""


def main():
    for l in X:
        (PUB / l / "index.html").write_text(page(l, "/" if l == "en" else PATHS[l]), encoding="utf-8")
    if "en" in X:
        (PUB / "index.html").write_text(page("en", "/"), encoding="utf-8")
    print("new page:", ", ".join(X))


if __name__ == "__main__":
    main()
