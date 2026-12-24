#!/usr/bin/env python3
"""Builds the wiring-robot home page in four languages plus wire.css.

Run from website/:  python3 _src/build_wire.py
Writes public/index.html (en), public/en|de|cs|sk/index.html, public/assets/wire.css.
"""
from pathlib import Path
from urllib.parse import quote
import html, json

PUB = Path(__file__).resolve().parent.parent / "public"
BASE = "https://getgleipnir.com"
MAIL = "ivan.voloshyn@getgleipnir.com"
LANGS = ["en", "de", "cs", "sk"]
LABEL = {"en": "EN", "de": "DE", "cs": "CZ", "sk": "SK"}
PATHS = {"en": "/en/", "de": "/de/", "cs": "/cs/", "sk": "/sk/"}

T = {}

T["en"] = dict(
    title="Gleipnir: the robot cell that wires control cabinets",
    desc="We are building a robot cell that wires control cabinets: both ends of the wire, laid into the duct and checked. We are looking for pilot shops for the first tests in 2027.",
    skip="Skip to content",
    nav=["Problem", "How it works", "Scope", "About", "Roadmap", "FAQ"],
    btn="Talk to us", subject="Wiring conversation",
    hud="ONE WIRE, BOTH ENDS<br>ARM SHOWN: <b>FRANKA</b>",
    kicker="Robot cell for control cabinet wiring",
    h1="The robot cell<br>that wires<br><span class=\"hv\">control cabinets</span>",
    lead="About half of the build time of a control cabinet goes into wiring. We are building a robot cell for this work. It should connect both ends of a wire, lay it into the duct and check it.",
    status="Status, December 2026: test bench in progress. We are looking for pilot shops for the first tests in 2027.",
    cta1="Talk to us", cta2="How it should work",
    marquee=["terminal blocks", "push-in", "ferrules", "terminal strips", "small series", "batch size 1", "connection list", "circuit diagram as PDF", "DIN rail", "pull test", "wire by wire"],
    p_k="Why wiring", p_h="Half of the cabinet is <em>wiring by hand.</em>",
    stats=[("500", "", "wires in an average control cabinet"), ("54", "h", "of wiring per cabinet"), ("49", "%", "of the total build time"), ("~6.5", "min", "per wire, calculated from the two figures")],
    source="Source: ISW, University of Stuttgart, study “Schaltschrankbau 4.0”, 2017. Time per wire is our own calculation.",
    facts=[("Every cabinet is different", "Small series and one-offs. Classic automation needs repetition, so the work stays manual."),
           ("Existing machines are built for large shops", "Wire processing machines and wiring robots exist. They are sized and priced for high volumes."),
           ("Data often arrives as a PDF", "Many solutions expect complete 3D data. We start with a simple connection list.")],
    h_k="How it should work", h_h="A panel on the table, <em>wire by wire.</em>",
    h_l="This is how the cell is meant to work, shown in a simulation: one wire, both ends, laid into the duct.",
    bar="cell_01 / one wire / both ends", pill="simulation", sim_label="Simulation: a robot arm connects one wire at both ends and lays it into the cable duct",
    sim_note="Simulation, not a recording of a real robot. The arm shown is a Franka. The movement of the wire is calculated and has not been checked against a real wire yet. The video shows the goal. The first cell starts with push-in terminals.",
    sim_caps=["push-in terminal", "screw terminal on a contactor", "laying the wire into the duct"],
    lapse_bar="time-lapse / whole panel", lapse_label="Time-lapse simulation: the arm wires a whole small panel, 129 wires, row by row",
    lapse_note="Time-lapse simulation of a whole small panel with 129 wires. The movement of the arm is simplified and only the last wire is calculated. The length of the video says nothing about the real build time.",
    steps=[("01 / LOAD", "You place the panel", "The populated mounting plate or DIN rail, prepared wires in the tray, and a list: which wire goes from where to where."),
           ("02 / CONNECT", "The robot connects", "It picks a wire, finds the terminal with a camera and connects the first end. Force is measured every time."),
           ("03 / LAY", "It lays the wire", "The wire goes into the duct and along to the second terminal. Then the second end is connected."),
           ("04 / CHECK", "Every wire is checked", "A short pull test at each end. Unusual wires and the final test stay with your electrician.")],
    s_k="Where we start", s_h="One thing first, <em>done reliably.</em>",
    plans=[("Scope", "Terminal strips", "Push-in terminal blocks, one wire size, strip lying flat on the table."),
           ("What we need from you", "20 minutes", "A conversation about how wiring works in your shop: volumes, data, what you have already tried. Later, a sample strip and wires."),
           ("What it costs you", "Nothing", "The first test is free. We want to learn whether it works with your parts.")],
    f_k="Where we come from", f_h="We learned the work from the people <em>who do it.</em>",
    f_l="Before building a robot, we filmed electricians at work, from their own eyes. This is our own footage: preparing and connecting wires by hand.",
    caps=["strip wire ends", "prepare wires", "connect wires to terminals"],
    f_link="For robot teams: this footage is available as training data",
    a_k="About us", a_h="We are from Vienna and we build <em>the wiring cell.</em>",
    about=[("Who we are", "Gleipnir was founded in Vienna in 2026 by Ivan Voloshyn. We work on one thing: a robot cell that wires control cabinets."),
           ("Why wiring", "Panel shops keep telling us the same: every cabinet is different, and there are not enough people to wire them. Ordinary automation does not fit this work."),
           ("What we have so far", "More than 12 hours of our own footage of electrical work, labelled in over 10,000 steps. A simulation of the whole wire. The test bench is being set up."),
           ("Who we talk to", "Panel shops, robot manufacturers and research institutes in Austria, Germany and Switzerland. What we hear there decides what the cell learns first.")],
    r_k="Roadmap", r_h="From a test bench to a cell <em>in your shop.</em>",
    rungs=[("Now", "Test bench", "One terminal type, one wire size. We measure insertion force, time per wire and success rate.", "in progress"),
           ("Next", "First test with a shop", "Your terminal strips and your wires on our bench. Target: nine out of ten wires inserted without a human.", "looking for partners"),
           ("Then", "A cell in the shop", "Both ends and the duct, starting with simple panels. Rented by the month instead of a machine purchase.", "planned"),
           ("Goal", "The whole cabinet", "All common terminals and wire sizes, including wire preparation.", "vision")],
    q_k="FAQ", q_h="Common questions.",
    faq=[("How can I take part?", "We are building the test bench and looking for pilot shops. It starts with a short conversation. The first test with your parts is free."),
         ("Which terminals and wires?", "We start with push-in terminal blocks and one wire size with ferrules. More types follow once the first one runs reliably."),
         ("Do I need Eplan or 3D data?", "Not for the first test. A connection list (wire, terminal) is enough. Tell us what your data looks like today, even if it is a PDF."),
         ("Does it replace my electricians?", "No. The robot is meant to take over the repetitive wires. Everything unusual and the final test stay with skilled people."),
         ("How is it different from existing wiring machines?", "Existing systems are built for higher volumes. We aim at small series: a compact cell, a simple connection list, monthly rent."),
         ("Who is behind Gleipnir?", "Ivan Voloshyn, founder, Vienna. Gleipnir started by filming electricians at work for robot training. We still offer that footage."),
         ("Where are you based?", "Vienna, Austria. First shops: Austria, Germany, Czech Republic, Slovakia.")],
    c_h="How many wires<br>do you insert <span>per week?</span>", c_p="Write us two lines. We reply within a day.", c_btn="Write to us",
    foot=["Training data", "Imprint", "Privacy"],
)

T["de"] = dict(
    title="Gleipnir: die Roboterzelle, die Schaltschränke verdrahtet",
    desc="Wir entwickeln eine Roboterzelle, die Schaltschränke verdrahtet: beide Drahtenden, im Kanal verlegt und geprüft. Wir suchen Pilotbetriebe für die ersten Tests 2027.",
    skip="Zum Inhalt",
    nav=["Problem", "Ablauf", "Umfang", "Über uns", "Fahrplan", "FAQ"],
    btn="Gespräch", subject="Gespräch Verdrahtung",
    hud="EIN DRAHT, BEIDE ENDEN<br>GEZEIGTER ARM: <b>FRANKA</b>",
    kicker="Roboterzelle für die Schaltschrankverdrahtung",
    h1="Die Roboterzelle,<br>die <span class=\"hv\">Schaltschränke</span><br>verdrahtet",
    lead="Rund die Hälfte der Fertigungszeit eines Schaltschranks entfällt auf das Verdrahten. Wir entwickeln eine Roboterzelle für diese Arbeit. Sie soll beide Enden eines Drahts anschließen, ihn in den Kanal legen und prüfen.",
    status="Stand Dezember 2026: Prüfstand im Aufbau. Wir suchen Pilotbetriebe für die ersten Tests 2027.",
    cta1="Gespräch vereinbaren", cta2="So soll es funktionieren",
    marquee=["Reihenklemmen", "Push-in", "Aderendhülsen", "Klemmleisten", "Kleinserie", "Losgröße 1", "Verbindungsliste", "Stromlaufplan als PDF", "Tragschiene", "Auszugsprüfung", "Draht für Draht"],
    p_k="Warum Verdrahtung", p_h="Der halbe Schaltschrank ist <em>Handverdrahtung.</em>",
    stats=[("500", "", "Drähte in einem durchschnittlichen Schaltschrank"), ("54", "h", "Verdrahtungszeit pro Schrank"), ("49", "%", "der gesamten Fertigungszeit"), ("~6,5", "min", "pro Draht, aus beiden Werten gerechnet")],
    source="Quelle: ISW, Universität Stuttgart, Studie „Schaltschrankbau 4.0“, 2017. Zeit pro Draht: eigene Rechnung.",
    facts=[("Jeder Schrank ist anders", "Kleinserie und Losgröße 1. Klassische Automatisierung braucht Wiederholung, deshalb bleibt die Arbeit Handarbeit."),
           ("Vorhandene Maschinen sind für große Betriebe gebaut", "Drahtkonfektionierung und Verdrahtungsroboter gibt es. Ausgelegt und bepreist sind sie für hohe Stückzahlen."),
           ("Daten kommen oft als PDF", "Viele Lösungen setzen vollständige 3D-Daten voraus. Wir beginnen mit einer einfachen Verbindungsliste.")],
    h_k="So soll es funktionieren", h_h="Eine Platte auf dem Tisch, <em>Draht für Draht.</em>",
    h_l="So soll die Zelle arbeiten, hier als Simulation: ein Draht, beide Enden, verlegt im Kanal.",
    bar="zelle_01 / ein Draht / beide Enden", pill="Simulation", sim_label="Simulation: Ein Roboterarm schließt einen Draht an beiden Enden an und legt ihn in den Verdrahtungskanal",
    sim_note="Simulation, keine Aufnahme eines echten Roboters. Gezeigt ist ein Arm von Franka. Die Bewegung des Drahts ist berechnet und noch nicht mit einem echten Draht abgeglichen. Das Video zeigt das Ziel. Die erste Zelle beginnt mit Push-in-Klemmen.",
    sim_caps=["Push-in-Klemme", "Schraubklemme am Schütz", "Draht in den Kanal legen"],
    lapse_bar="Zeitraffer / ganze Platte", lapse_label="Simulation im Zeitraffer: Der Arm verdrahtet eine ganze kleine Platte mit 129 Drähten, Reihe für Reihe",
    lapse_note="Simulation im Zeitraffer: eine ganze kleine Platte mit 129 Drähten. Die Bewegung des Arms ist vereinfacht, berechnet ist nur der letzte Draht. Die Länge des Videos sagt nichts über die echte Bauzeit.",
    steps=[("01 / EINLEGEN", "Sie legen die Platte ein", "Bestückte Montageplatte oder Tragschiene, vorbereitete Drähte in der Ablage, dazu eine Liste: welcher Draht von wo nach wo."),
           ("02 / ANSCHLIESSEN", "Der Roboter schließt an", "Er greift einen Draht, findet die Klemme per Kamera und schließt das erste Ende an. Die Kraft wird jedes Mal gemessen."),
           ("03 / VERLEGEN", "Er verlegt den Draht", "Der Draht kommt in den Kanal und läuft bis zur zweiten Klemme. Dort wird das zweite Ende angeschlossen."),
           ("04 / PRÜFEN", "Jeder Draht wird geprüft", "Kurze Auszugsprüfung an beiden Enden. Ungewöhnliche Drähte und die Endprüfung bleiben bei Ihrer Fachkraft.")],
    s_k="Womit wir anfangen", s_h="Erst eine Sache, <em>dafür zuverlässig.</em>",
    plans=[("Umfang", "Klemmleisten", "Push-in-Reihenklemmen, ein Querschnitt, Leiste flach auf dem Tisch."),
           ("Was wir von Ihnen brauchen", "20 Minuten", "Ein Gespräch darüber, wie bei Ihnen verdrahtet wird: Mengen, Daten, was Sie schon probiert haben. Später eine Musterleiste und Drähte."),
           ("Was es Sie kostet", "Nichts", "Der erste Test ist kostenlos. Wir wollen lernen, ob es mit Ihren Teilen funktioniert.")],
    f_k="Woher wir kommen", f_h="Wir haben die Arbeit bei denen gelernt, <em>die sie machen.</em>",
    f_l="Bevor wir einen Roboter bauen, haben wir Elektriker bei der Arbeit gefilmt, aus ihrer eigenen Sicht. Das ist unser eigenes Material: Drähte von Hand vorbereiten und anschließen.",
    caps=["Aderenden abisolieren", "Drähte vorbereiten", "Drähte an Klemmen anschließen"],
    f_link="Für Robotik-Teams: Dieses Material gibt es als Trainingsdaten",
    a_k="Über uns", a_h="Wir sind aus Wien und bauen <em>die Verdrahtungszelle.</em>",
    about=[("Wer wir sind", "Gleipnir wurde 2026 von Ivan Voloshyn in Wien gegründet. Wir arbeiten an einer Sache: einer Roboterzelle, die Schaltschränke verdrahtet."),
           ("Warum Verdrahtung", "Schaltschrankbauer sagen uns immer wieder dasselbe: Jeder Schrank ist anders, und es fehlen Leute zum Verdrahten. Klassische Automatisierung passt hier nicht."),
           ("Was wir schon haben", "Über 12 Stunden eigenes Videomaterial von Elektroarbeiten, beschriftet in mehr als 10.000 Schritten. Eine Simulation des ganzen Drahts. Der Prüfstand ist im Aufbau."),
           ("Mit wem wir sprechen", "Mit Schaltschrankbauern, Roboterherstellern und Forschungsinstituten in Österreich, Deutschland und der Schweiz. Was wir dort hören, entscheidet, was die Zelle zuerst lernt.")],
    r_k="Fahrplan", r_h="Vom Prüfstand zur Zelle <em>in Ihrer Werkstatt.</em>",
    rungs=[("Jetzt", "Prüfstand", "Ein Klemmentyp, ein Querschnitt. Wir messen Steckkraft, Zeit pro Draht und Erfolgsquote.", "im Aufbau"),
           ("Als Nächstes", "Erster Test mit einem Betrieb", "Ihre Klemmleisten und Ihre Drähte auf unserem Prüfstand. Ziel: neun von zehn Drähten ohne Eingriff gesteckt.", "Partner gesucht"),
           ("Danach", "Zelle im Betrieb", "Beide Enden und der Kanal, zuerst bei einfachen Platten. Monatliche Miete statt Maschinenkauf.", "geplant"),
           ("Ziel", "Der ganze Schrank", "Alle gängigen Klemmen und Querschnitte, samt Drahtkonfektionierung.", "Vision")],
    q_k="FAQ", q_h="Häufige Fragen.",
    faq=[("Wie kann ich mitmachen?", "Wir bauen den Prüfstand auf und suchen Pilotbetriebe. Am Anfang steht ein kurzes Gespräch. Der erste Test mit Ihren Teilen ist kostenlos."),
         ("Welche Klemmen und Drähte?", "Wir beginnen mit Push-in-Reihenklemmen und einem Querschnitt mit Aderendhülse. Weitere Typen folgen, sobald der erste zuverlässig läuft."),
         ("Brauche ich Eplan oder 3D-Daten?", "Für den ersten Test nicht. Eine Verbindungsliste (Draht, Klemme) genügt. Sagen Sie uns, wie Ihre Daten heute aussehen, auch wenn es ein PDF ist."),
         ("Ersetzt das meine Fachkräfte?", "Nein. Der Roboter soll die Drähte übernehmen, die sich wiederholen. Alles Ungewöhnliche und die Endprüfung bleiben bei Fachkräften."),
         ("Was ist anders als bei vorhandenen Verdrahtungsanlagen?", "Vorhandene Anlagen sind für höhere Stückzahlen gebaut. Wir zielen auf Kleinserien: eine kompakte Zelle, eine einfache Verbindungsliste, monatliche Miete."),
         ("Wer steht hinter Gleipnir?", "Ivan Voloshyn, Gründer, Wien. Gleipnir hat damit begonnen, Elektriker bei der Arbeit für das Robotertraining zu filmen. Dieses Material bieten wir weiterhin an."),
         ("Wo sind Sie?", "Wien, Österreich. Erste Betriebe: Österreich, Deutschland, Tschechien, Slowakei.")],
    c_h="Wie viele Drähte<br>stecken Sie <span>pro Woche?</span>", c_p="Schreiben Sie uns zwei Zeilen. Wir antworten innerhalb eines Tages.", c_btn="Schreiben Sie uns",
    foot=["Trainingsdaten", "Impressum", "Datenschutz"],
)

T["cs"] = dict(
    title="Gleipnir: robotická buňka, která zapojuje rozváděče",
    desc="Vyvíjíme robotickou buňku, která zapojuje rozváděče: oba konce vodiče, uložení do žlabu a kontrola. Hledáme pilotní dílny pro první testy v roce 2027.",
    skip="Přejít na obsah",
    nav=["Problém", "Postup", "Rozsah", "O nás", "Plán", "FAQ"],
    btn="Rozhovor", subject="Rozhovor o zapojování",
    hud="JEDEN VODIČ, OBA KONCE<br>ZOBRAZENÉ RAMENO: <b>FRANKA</b>",
    kicker="Robotická buňka na zapojování rozváděčů",
    h1="Robotická buňka,<br>která zapojuje<br><span class=\"hv\">rozváděče</span>",
    lead="Při výrobě rozváděče připadá zhruba polovina času na zapojování. Vyvíjíme robotickou buňku právě pro tuto práci. Má připojit oba konce vodiče, uložit ho do žlabu a zkontrolovat.",
    status="Stav v prosinci 2026: stavíme zkušební stanoviště. Hledáme pilotní dílny pro první testy v roce 2027.",
    cta1="Domluvit rozhovor", cta2="Jak to má fungovat",
    marquee=["řadové svorky", "push-in", "dutinky", "svorkovnice", "malé série", "kusová výroba", "seznam spojů", "schéma v PDF", "DIN lišta", "zkouška tahem", "vodič po vodiči"],
    p_k="Proč zapojování", p_h="Polovina rozváděče je <em>ruční zapojování.</em>",
    stats=[("500", "", "vodičů v průměrném rozváděči"), ("54", "h", "zapojování na jeden rozváděč"), ("49", "%", "celkového času výroby"), ("~6,5", "min", "na vodič, spočítáno z obou údajů")],
    source="Zdroj: ISW, Univerzita Stuttgart, studie „Schaltschrankbau 4.0“, 2017. Čas na vodič: vlastní výpočet.",
    facts=[("Každý rozváděč je jiný", "Malé série a kusová výroba. Klasická automatizace potřebuje opakování, proto práce zůstává ruční."),
           ("Dostupné stroje jsou stavěné pro velké výrobce", "Stroje na přípravu vodičů i zapojovací roboty existují. Velikostí i cenou jsou určené pro velké objemy."),
           ("Data často přicházejí jako PDF", "Mnoho řešení vyžaduje kompletní 3D data. My začínáme s jednoduchým seznamem spojů.")],
    h_k="Jak to má fungovat", h_h="Deska na stole, <em>vodič po vodiči.</em>",
    h_l="Takto má buňka pracovat, zde jako simulace: jeden vodič, oba konce, uložený do žlabu.",
    bar="bunka_01 / jeden vodič / oba konce", pill="simulace", sim_label="Simulace: rameno robota připojí jeden vodič na obou koncích a uloží ho do žlabu",
    sim_note="Simulace, ne záznam skutečného robota. Zobrazené rameno je Franka. Pohyb vodiče je vypočítaný a zatím není ověřený se skutečným vodičem. Video ukazuje cíl. První buňka začíná se svorkami push-in.",
    sim_caps=["svorka push-in", "šroubová svorka na stykači", "uložení vodiče do žlabu"],
    lapse_bar="časosběr / celá deska", lapse_label="Časosběrná simulace: rameno zapojí celou malou desku se 129 vodiči, řadu po řadě",
    lapse_note="Časosběrná simulace celé malé desky se 129 vodiči. Pohyb ramene je zjednodušený a vypočítaný je jen poslední vodič. Délka videa neříká nic o skutečné době výroby.",
    steps=[("01 / VLOŽIT", "Vložíte desku", "Osazená montážní deska nebo DIN lišta, připravené vodiče v zásobníku a seznam: který vodič odkud kam."),
           ("02 / PŘIPOJIT", "Robot připojí", "Uchopí vodič, kamerou najde svorku a připojí první konec. Sílu měří pokaždé."),
           ("03 / ULOŽIT", "Uloží vodič", "Vodič jde do žlabu a vede k druhé svorce. Tam robot připojí druhý konec."),
           ("04 / ZKONTROLOVAT", "Každý vodič se kontroluje", "Krátká zkouška tahem na obou koncích. Neobvyklé vodiče a závěrečná zkouška zůstávají na vašem elektrikáři.")],
    s_k="Čím začínáme", s_h="Nejdřív jedna věc, <em>zato spolehlivě.</em>",
    plans=[("Rozsah", "Svorkovnice", "Svorky push-in, jeden průřez, lišta naplocho na stole."),
           ("Co od vás potřebujeme", "20 minut", "Rozhovor o tom, jak u vás zapojování probíhá: objemy, data, co jste už zkoušeli. Později vzorovou lištu a vodiče."),
           ("Co vás to stojí", "Nic", "První test je zdarma. Chceme zjistit, jestli to funguje s vašimi díly.")],
    f_k="Odkud přicházíme", f_h="Práci jsme se učili od těch, <em>kdo ji dělají.</em>",
    f_l="Než jsme začali stavět robota, natáčeli jsme elektrikáře při práci, z jejich vlastního pohledu. Toto jsou naše vlastní záběry: ruční příprava a připojování vodičů.",
    caps=["odizolování konců vodičů", "příprava vodičů", "připojení vodičů do svorek"],
    f_link="Pro robotické týmy: tyto záběry nabízíme jako trénovací data",
    a_k="O nás", a_h="Jsme z Vídně a stavíme <em>zapojovací buňku.</em>",
    about=[("Kdo jsme", "Gleipnir založil v roce 2026 ve Vídni Ivan Voloshyn. Děláme jednu věc: robotickou buňku, která zapojuje rozváděče."),
           ("Proč zapojování", "Výrobci rozváděčů nám opakují totéž: každý rozváděč je jiný a chybí lidé, kteří by je zapojovali. Běžná automatizace se na tuto práci nehodí."),
           ("Co už máme", "Více než 12 hodin vlastních záběrů elektrikářské práce, popsaných ve více než 10 000 krocích. Simulaci celého vodiče. Zkušební stanoviště právě stavíme."),
           ("S kým mluvíme", "S výrobci rozváděčů, výrobci robotů a výzkumnými ústavy v Rakousku, Německu a Švýcarsku. Podle toho, co tam slyšíme, se rozhoduje, co se buňka naučí nejdřív.")],
    r_k="Plán", r_h="Od zkušebního stanoviště k buňce <em>ve vaší dílně.</em>",
    rungs=[("Teď", "Zkušební stanoviště", "Jeden typ svorky, jeden průřez. Měříme zasouvací sílu, čas na vodič a úspěšnost.", "stavíme"),
           ("Dále", "První test s dílnou", "Vaše svorkovnice a vaše vodiče na našem stanovišti. Cíl: devět z deseti vodičů zasunuto bez zásahu člověka.", "hledáme partnery"),
           ("Potom", "Buňka v dílně", "Oba konce i žlab, nejdřív u jednoduchých desek. Měsíční pronájem místo nákupu stroje.", "plánováno"),
           ("Cíl", "Celý rozváděč", "Všechny běžné svorky a průřezy, včetně přípravy vodičů.", "vize")],
    q_k="FAQ", q_h="Časté otázky.",
    faq=[("Jak se můžu zapojit?", "Stavíme zkušební stanoviště a hledáme pilotní dílny. Na začátku je krátký rozhovor. První test s vašimi díly je zdarma."),
         ("Jaké svorky a vodiče?", "Začínáme se svorkami push-in a jedním průřezem s dutinkou. Další typy přidáme, až první poběží spolehlivě."),
         ("Potřebuji Eplan nebo 3D data?", "Pro první test ne. Stačí seznam spojů (vodič, svorka). Napište nám, jak vaše data vypadají dnes, i když je to PDF."),
         ("Nahradí to moje elektrikáře?", "Ne. Robot má převzít vodiče, které se opakují. Vše neobvyklé a závěrečná zkouška zůstává na odbornících."),
         ("Čím se to liší od dostupných zapojovacích strojů?", "Dostupná zařízení jsou stavěná pro větší objemy. My míříme na malé série: kompaktní buňka, jednoduchý seznam spojů, měsíční pronájem."),
         ("Kdo stojí za Gleipnirem?", "Ivan Voloshyn, zakladatel, Vídeň. Gleipnir začal natáčením elektrikářů při práci pro trénování robotů. Tyto záběry nabízíme dál."),
         ("Kde sídlíte?", "Vídeň, Rakousko. První dílny: Rakousko, Německo, Česko, Slovensko.")],
    c_h="Kolik vodičů<br>zapojíte <span>za týden?</span>", c_p="Napište nám dva řádky. Odpovíme do jednoho dne.", c_btn="Napište nám",
    foot=["Trénovací data", "Tiráž", "Soukromí"],
)

T["sk"] = dict(
    title="Gleipnir: robotická bunka, ktorá zapája rozvádzače",
    desc="Vyvíjame robotickú bunku, ktorá zapája rozvádzače: oba konce vodiča, uloženie do žľabu a kontrola. Hľadáme pilotné dielne na prvé testy v roku 2027.",
    skip="Prejsť na obsah",
    nav=["Problém", "Postup", "Rozsah", "O nás", "Plán", "FAQ"],
    btn="Rozhovor", subject="Rozhovor o zapájaní",
    hud="JEDEN VODIČ, OBA KONCE<br>ZOBRAZENÉ RAMENO: <b>FRANKA</b>",
    kicker="Robotická bunka na zapájanie rozvádzačov",
    h1="Robotická bunka,<br>ktorá zapája<br><span class=\"hv\">rozvádzače</span>",
    lead="Pri výrobe rozvádzača pripadá približne polovica času na zapájanie. Vyvíjame robotickú bunku práve na túto prácu. Má pripojiť oba konce vodiča, uložiť ho do žľabu a skontrolovať.",
    status="Stav v decembri 2026: staviame skúšobné pracovisko. Hľadáme pilotné dielne na prvé testy v roku 2027.",
    cta1="Dohodnúť rozhovor", cta2="Ako to má fungovať",
    marquee=["radové svorky", "push-in", "dutinky", "svorkovnice", "malé série", "kusová výroba", "zoznam spojov", "schéma v PDF", "DIN lišta", "skúška ťahom", "vodič po vodiči"],
    p_k="Prečo zapájanie", p_h="Polovica rozvádzača je <em>ručné zapájanie.</em>",
    stats=[("500", "", "vodičov v priemernom rozvádzači"), ("54", "h", "zapájania na jeden rozvádzač"), ("49", "%", "celkového času výroby"), ("~6,5", "min", "na vodič, vypočítané z oboch údajov")],
    source="Zdroj: ISW, Univerzita Stuttgart, štúdia „Schaltschrankbau 4.0“, 2017. Čas na vodič: vlastný výpočet.",
    facts=[("Každý rozvádzač je iný", "Malé série a kusová výroba. Klasická automatizácia potrebuje opakovanie, preto práca zostáva ručná."),
           ("Dostupné stroje sú stavané pre veľkých výrobcov", "Stroje na prípravu vodičov aj zapájacie roboty existujú. Veľkosťou aj cenou sú určené pre veľké objemy."),
           ("Dáta často prichádzajú ako PDF", "Mnohé riešenia vyžadujú kompletné 3D dáta. My začíname s jednoduchým zoznamom spojov.")],
    h_k="Ako to má fungovať", h_h="Doska na stole, <em>vodič po vodiči.</em>",
    h_l="Takto má bunka pracovať, tu ako simulácia: jeden vodič, oba konce, uložený do žľabu.",
    bar="bunka_01 / jeden vodič / oba konce", pill="simulácia", sim_label="Simulácia: rameno robota pripojí jeden vodič na oboch koncoch a uloží ho do žľabu",
    sim_note="Simulácia, nie záznam skutočného robota. Zobrazené rameno je Franka. Pohyb vodiča je vypočítaný a zatiaľ nie je overený so skutočným vodičom. Video ukazuje cieľ. Prvá bunka začína so svorkami push-in.",
    sim_caps=["svorka push-in", "skrutková svorka na stýkači", "uloženie vodiča do žľabu"],
    lapse_bar="časozber / celá doska", lapse_label="Časozberná simulácia: rameno zapojí celú malú dosku so 129 vodičmi, rad po rade",
    lapse_note="Časozberná simulácia celej malej dosky so 129 vodičmi. Pohyb ramena je zjednodušený a vypočítaný je len posledný vodič. Dĺžka videa nehovorí nič o skutočnom čase výroby.",
    steps=[("01 / VLOŽIŤ", "Vložíte dosku", "Osadená montážna doska alebo DIN lišta, pripravené vodiče v zásobníku a zoznam: ktorý vodič odkiaľ kam."),
           ("02 / PRIPOJIŤ", "Robot pripojí", "Uchopí vodič, kamerou nájde svorku a pripojí prvý koniec. Silu meria zakaždým."),
           ("03 / ULOŽIŤ", "Uloží vodič", "Vodič ide do žľabu a vedie k druhej svorke. Tam robot pripojí druhý koniec."),
           ("04 / SKONTROLOVAŤ", "Každý vodič sa kontroluje", "Krátka skúška ťahom na oboch koncoch. Neobvyklé vodiče a záverečná skúška zostávajú na vašom elektrikárovi.")],
    s_k="Čím začíname", s_h="Najprv jedna vec, <em>zato spoľahlivo.</em>",
    plans=[("Rozsah", "Svorkovnice", "Svorky push-in, jeden prierez, lišta naplocho na stole."),
           ("Čo od vás potrebujeme", "20 minút", "Rozhovor o tom, ako u vás zapájanie prebieha: objemy, dáta, čo ste už skúšali. Neskôr vzorovú lištu a vodiče."),
           ("Čo vás to stojí", "Nič", "Prvý test je zadarmo. Chceme zistiť, či to funguje s vašimi dielmi.")],
    f_k="Odkiaľ prichádzame", f_h="Prácu sme sa učili od tých, <em>ktorí ju robia.</em>",
    f_l="Skôr než sme začali stavať robota, nakrúcali sme elektrikárov pri práci, z ich vlastného pohľadu. Toto sú naše vlastné zábery: ručná príprava a pripájanie vodičov.",
    caps=["odizolovanie koncov vodičov", "príprava vodičov", "pripojenie vodičov do svoriek"],
    f_link="Pre robotické tímy: tieto zábery ponúkame ako trénovacie dáta",
    a_k="O nás", a_h="Sme z Viedne a staviame <em>zapájaciu bunku.</em>",
    about=[("Kto sme", "Gleipnir založil v roku 2026 vo Viedni Ivan Voloshyn. Robíme jednu vec: robotickú bunku, ktorá zapája rozvádzače."),
           ("Prečo zapájanie", "Výrobcovia rozvádzačov nám opakujú to isté: každý rozvádzač je iný a chýbajú ľudia, ktorí by ich zapájali. Bežná automatizácia sa na túto prácu nehodí."),
           ("Čo už máme", "Viac ako 12 hodín vlastných záberov elektrikárskej práce, popísaných vo viac ako 10 000 krokoch. Simuláciu celého vodiča. Skúšobné pracovisko práve staviame."),
           ("S kým hovoríme", "S výrobcami rozvádzačov, výrobcami robotov a výskumnými ústavmi v Rakúsku, Nemecku a Švajčiarsku. Podľa toho, čo tam počujeme, sa rozhoduje, čo sa bunka naučí ako prvé.")],
    r_k="Plán", r_h="Od skúšobného pracoviska k bunke <em>vo vašej dielni.</em>",
    rungs=[("Teraz", "Skúšobné pracovisko", "Jeden typ svorky, jeden prierez. Meriame zasúvaciu silu, čas na vodič a úspešnosť.", "staviame"),
           ("Ďalej", "Prvý test s dielňou", "Vaše svorkovnice a vaše vodiče na našom pracovisku. Cieľ: deväť z desiatich vodičov zasunutých bez zásahu človeka.", "hľadáme partnerov"),
           ("Potom", "Bunka v dielni", "Oba konce aj žľab, najprv pri jednoduchých doskách. Mesačný prenájom namiesto nákupu stroja.", "plánované"),
           ("Cieľ", "Celý rozvádzač", "Všetky bežné svorky a prierezy vrátane prípravy vodičov.", "vízia")],
    q_k="FAQ", q_h="Časté otázky.",
    faq=[("Ako sa môžem zapojiť?", "Staviame skúšobné pracovisko a hľadáme pilotné dielne. Na začiatku je krátky rozhovor. Prvý test s vašimi dielmi je zadarmo."),
         ("Aké svorky a vodiče?", "Začíname so svorkami push-in a jedným prierezom s dutinkou. Ďalšie typy pridáme, keď prvý pobeží spoľahlivo."),
         ("Potrebujem Eplan alebo 3D dáta?", "Na prvý test nie. Stačí zoznam spojov (vodič, svorka). Napíšte nám, ako vaše dáta vyzerajú dnes, aj keď je to PDF."),
         ("Nahradí to mojich elektrikárov?", "Nie. Robot má prevziať vodiče, ktoré sa opakujú. Všetko neobvyklé a záverečná skúška zostáva na odborníkoch."),
         ("Čím sa to líši od dostupných zapájacích strojov?", "Dostupné zariadenia sú stavané pre väčšie objemy. My mierime na malé série: kompaktná bunka, jednoduchý zoznam spojov, mesačný prenájom."),
         ("Kto stojí za Gleipnirom?", "Ivan Voloshyn, zakladateľ, Viedeň. Gleipnir začal nakrúcaním elektrikárov pri práci na trénovanie robotov. Tieto zábery ponúkame ďalej."),
         ("Kde sídlite?", "Viedeň, Rakúsko. Prvé dielne: Rakúsko, Nemecko, Česko, Slovensko.")],
    c_h="Koľko vodičov<br>zapojíte <span>za týždeň?</span>", c_p="Napíšte nám dva riadky. Odpovieme do jedného dňa.", c_btn="Napíšte nám",
    foot=["Trénovacie dáta", "Tiráž", "Súkromie"],
)

CSS = """/* Gleipnir wiring-robot pages: additions on top of data.css */
@font-face{font-family:"Schibsted Grotesk";src:url("fonts/schibsted-grotesk-latin-ext-wght-normal.woff2") format("woff2");font-weight:400 900;font-style:normal;font-display:swap;unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:"Newsreader";src:url("fonts/newsreader-latin-wght-italic.woff2") format("woff2");font-weight:200 800;font-style:italic;font-display:swap;unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Newsreader";src:url("fonts/newsreader-latin-ext-wght-italic.woff2") format("woff2");font-weight:200 800;font-style:italic;font-display:swap;unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF}

/* language switch */
.top-r{display:flex;align-items:center;gap:18px}
.langs{display:flex;gap:2px;font-family:var(--mono);font-size:.74rem;letter-spacing:.08em}
.langs a{text-decoration:none;color:var(--fg-3);padding:6px 7px;border-radius:6px}
.langs a:hover{color:var(--fg)}
.langs a[aria-current]{color:var(--hv);background:var(--hv-dim)}
@media(max-width:520px){.top-r .btn{display:none}.brand{letter-spacing:.2em}}

/* hero additions */
.hero h1{font-size:clamp(2.6rem,6.6vw,6.2rem);hyphens:manual}
.hero .kicker{max-width:36rem;line-height:1.6}
.status{display:flex;gap:12px;align-items:flex-start;margin-top:30px;max-width:46rem;font-family:var(--mono);font-size:.8rem;line-height:1.65;color:var(--fg-2);letter-spacing:.02em;border:1px solid var(--line-2);border-radius:12px;padding:14px 16px;background:rgba(8,9,11,.55);backdrop-filter:blur(6px)}
.status::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;background:var(--hv);margin-top:.42em;box-shadow:0 0 0 4px var(--hv-dim)}

/* problem */
.source{margin-top:16px;font-family:var(--mono);font-size:.74rem;color:var(--fg-3);letter-spacing:.02em}
.facts3{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:1px solid var(--line);margin-top:56px}
@media(max-width:900px){.facts3{grid-template-columns:1fr}}
.facts3 li{padding:30px 28px 30px 0;border-bottom:1px solid var(--line)}
.facts3 li+li{padding-left:28px;border-left:1px solid var(--line)}
@media(max-width:900px){.facts3 li+li{padding-left:0;border-left:0}}
.facts3 .n{font-family:var(--mono);color:var(--hv);font-size:.78rem}
.facts3 h3{font-size:1.25rem;font-weight:700;margin-top:18px;letter-spacing:-.01em;line-height:1.2}
.facts3 p{color:var(--fg-2);margin-top:10px;font-size:.98rem}

/* simulation videos */
.hero.has-video .hero-media video{opacity:.9}
.hero-media video{object-position:70% 50%}
.hero-media::after{background:linear-gradient(180deg,rgba(8,9,11,.95) 4%,transparent 24%),linear-gradient(90deg,rgba(8,9,11,.82) 18%,transparent 62%),linear-gradient(0deg,var(--bg),transparent 30%)}
@media(max-width:760px){.hero.has-video .hero-media video{opacity:.42}}
.hud-sim{justify-content:flex-start;align-items:baseline;gap:34px}
.hud-sim .hud-r{text-align:left}
.langs a{color:var(--fg-2)}
.hud .rec.sim::before{background:var(--hv);animation:none}
.simvid{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#08090B}
.note{padding:14px 18px 16px;border-top:1px solid var(--line);font-size:.86rem;line-height:1.55;color:var(--fg-2)}
.clips-sim{margin-top:14px}
.console-lapse{margin-top:14px}
.clips-sim .clip .corner{background:rgba(8,9,11,.72);border-radius:6px;padding:4px 7px;color:var(--fg)}
.clips-sim .clip .corner::before{background:var(--hv)}

/* header: text stays in the left half, the arm in the right half */
@media(min-width:1000px){.hero-body{padding-top:150px;padding-bottom:7vh}.hero h1{font-size:clamp(2.6rem,4.9vw,5.2rem);line-height:.98}.hero .status{max-width:34rem}.hero-media video{object-position:100% 50%}}
@media(max-width:1020px){.nav{display:none}}
.nav a{white-space:nowrap}
.hero-stack{flex-direction:column;align-items:flex-start;gap:28px;margin-top:26px}
/* about */
.about4{list-style:none;padding:0;margin:56px 0 0;display:grid;grid-template-columns:repeat(2,1fr);gap:0 56px;border-top:1px solid var(--line)}
.about4 li{padding:30px 0;border-bottom:1px solid var(--line)}
.about4 h3{font-size:1.25rem;font-weight:700;letter-spacing:-.01em}
.about4 p{color:var(--fg-2);margin-top:10px;max-width:34rem}
@media(max-width:760px){.about4{grid-template-columns:1fr}}

/* film that follows the scroll position (film.js adds .film-on) */
.film canvas,.film-tag,.film-bar{display:none}
.film-on{height:520vh;margin-top:56px}
.film-on .film-in{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden;background:#050607}
.film-on canvas{display:block;position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.film-on .film-in::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(90deg,rgba(8,9,11,.95),rgba(8,9,11,.80) 26%,rgba(8,9,11,.30) 46%,transparent 62%),linear-gradient(180deg,var(--bg),transparent 16%,transparent 84%,var(--bg))}
.film-on .film-tag{display:block;position:absolute;z-index:2;right:28px;top:96px;font-family:var(--mono);font-size:.78rem;color:var(--fg);background:rgba(8,9,11,.6);border:1px solid var(--line-2);border-radius:999px;padding:6px 12px}
.film-on .film-text{position:absolute;z-index:2;left:0;right:0;bottom:11vh}
.film-on .steps{position:relative;display:block;border:0;margin:0;min-height:15rem;max-width:27rem}
.film-on .steps li,.film-on .steps li+li{position:absolute;left:0;right:0;bottom:0;padding:0;border:0;opacity:0;transform:translateY(22px);transition:opacity .12s,transform 0s .12s}
.film-on .steps li.on{opacity:1;transform:none;transition:opacity .35s .12s,transform .5s .12s cubic-bezier(.2,.7,.2,1)}
.film-on .steps h3{font-size:clamp(1.9rem,3.6vw,3.1rem);font-weight:800;letter-spacing:-.035em;line-height:1.02;margin-top:14px}
.film-on .steps p{font-size:1.08rem;color:var(--fg)}
.film-on .film-bar{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;max-width:27rem;margin-top:30px}
.film-bar i{height:3px;border-radius:2px;transform-origin:0 50%;transform:scaleX(var(--p,0));background:var(--hv)}
@media(max-width:760px){.film-on{height:420vh}.film-on canvas{bottom:auto;top:76px;height:auto;aspect-ratio:4/3}.film-on .film-in::after{background:linear-gradient(180deg,transparent 42%,var(--bg) calc(76px + 75vw))}.film-on .film-text{bottom:7vh}.film-on .film-tag{top:90px;right:14px}}
.film-on+.wrap{padding-top:40px}

/* own footage */
.clips-wide{margin-top:56px;gap:14px}
.clips-wide .clip{border-radius:14px}
.clips-wide .clip .cap{font-size:.72rem}
@media(max-width:560px){.clips-wide{grid-template-columns:1fr}}
.more{display:inline-flex;gap:10px;margin-top:28px;color:var(--hv-2);text-decoration:none;font-weight:600}
.more:hover{color:var(--fg)}
.plan b{font-size:clamp(1.8rem,3vw,2.4rem);line-height:1.05}
.foot nav a[aria-current]{color:var(--fg-2)}
"""


def e(s):
    return html.escape(s, quote=True)


def page(lang, canonical_path):
    t = T[lang]
    mail = "mailto:%s?subject=%s" % (MAIL, quote(t["subject"]))
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, "/" if l == "en" else PATHS[l]) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s/">' % BASE
    canon = BASE + canonical_path
    langs = "".join('<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (PATHS[l], l, l, ' aria-current="page"' if l == lang else "", LABEL[l]) for l in ["de", "en", "cs", "sk"])
    ids = ["problem", "how", "scope", "about", "road", "faq"]
    nav = "".join('<a href="#%s">%s</a>' % (i, e(n)) for i, n in zip(ids, t["nav"]))
    mq = "".join("<span>%s</span>" % e(m) for m in t["marquee"]) * 2
    stats = "".join("<div><b>%s%s</b><span>%s</span></div>" % (e(a), ("<small>%s</small>" % e(u)) if u else "", e(d)) for a, u, d in t["stats"])
    facts = "".join('<li class="rv"><span class="n">0%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(h), e(p)) for i, (h, p) in enumerate(t["facts"]))
    steps = "".join('<li><span class="n">%s</span><h3>%s</h3><p>%s</p></li>' % (e(n), e(h), e(p)) for n, h, p in t["steps"])
    plans = "".join('<div class="plan%s rv"><span class="t">%s</span><b>%s</b><p>%s</p></div>' % (" feat" if i == 1 else "", e(a), e(b), e(c)) for i, (a, b, c) in enumerate(t["plans"]))
    clips = "".join('<figure class="clip" data-src="/assets/media/clip_%d.mp4"><video muted loop playsinline preload="none"></video><span class="corner">0%d</span><span class="ph">…</span><figcaption class="cap"><b>0%d</b> %s</figcaption></figure>' % (n, i + 1, i + 1, e(c)) for i, (n, c) in enumerate(zip([1, 3, 5], t["caps"])))
    vl = "de" if lang == "de" else "en"    # the captions inside the videos exist in German and English
    sims = "".join('<figure class="clip ready"><video muted loop playsinline preload="none" poster="/assets/media/sim_%s.jpg" data-inview data-src="/assets/media/sim_%s.mp4"></video><span class="corner">%s</span><figcaption class="cap"><b>0%d</b> %s</figcaption></figure>' % (n, n, e(t["pill"]), i + 1, e(c)) for i, (n, c) in enumerate(zip(["pushin", "screw", "duct"], t["sim_caps"])))
    about = "".join('<li class="rv"><h3>%s</h3><p>%s</p></li>' % (e(h), e(p)) for h, p in t["about"])
    rungs = "".join('<div class="rung%s rv"><span class="when">%s</span><div><h3>%s</h3><p>%s</p></div><span class="st">%s</span></div>' % (" now" if i == 0 else "", e(w), e(h), e(p), e(s)) for i, (w, h, p, s) in enumerate(t["rungs"]))
    faq = "".join('<details class="rv"><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in t["faq"])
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
<meta name="theme-color" content="#08090B">
<link rel="canonical" href="{canon}">
{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Gleipnir"><meta property="og:url" content="{canon}"><meta property="og:title" content="{e(t['title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:image" content="{BASE}/og-image.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<link rel="preload" href="/assets/fonts/schibsted-grotesk-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/data.css">
<link rel="stylesheet" href="/assets/wire.css">
<script src="/assets/data.js"></script>
<script src="/assets/film.js" defer></script>
<script type="application/ld+json">{json.dumps(org, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faqld, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>

<header class="top" id="top">
  <div class="wrap">
    <a class="brand" href="{PATHS[lang]}" aria-label="Gleipnir"><svg viewBox="0 0 34 30" aria-hidden="true"><g fill="none" stroke="#FF6B1A" stroke-linecap="round"><path d="M3 23 C 9 5, 16 30, 21 13 S 31 8, 31 8" stroke-width="3"/><path d="M3 27 C 9 11, 16 34, 21 18 S 31 13, 31 13" stroke-opacity=".5" stroke-width="1.8"/></g></svg>GLEIPNIR</a>
    <nav class="nav" aria-label="Main">{nav}</nav>
    <div class="top-r">
      <nav class="langs" aria-label="Language">{langs}</nav>
      <a class="btn btn-hv btn-sm" href="{mail}">{e(t['btn'])}</a>
    </div>
  </div>
</header>

<main id="main">

<section class="hero" id="hero" aria-label="Intro">
  <div class="hero-media">
    <video muted loop playsinline preload="none" poster="/assets/media/sim_hero.jpg" aria-hidden="true" data-src="/assets/media/sim_hero.mp4"></video>
  </div>
  <div class="hero-grid" aria-hidden="true"></div>
  <div class="vf" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <div class="hud hud-sim">
    <span class="rec sim">{e(t['pill'].upper())}</span>
    <span class="hud-r">{t['hud']}</span>
  </div>
  <div class="wrap hero-body">
    <p class="kicker">{e(t['kicker'])}</p>
    <h1>{t['h1']}</h1>
    <div class="hero-row hero-stack">
      <p>{e(t['lead'])}</p>
      <div class="cta">
        <a class="btn btn-hv" href="{mail}">{e(t['cta1'])} <span class="arrow">→</span></a>
        <a class="btn btn-ghost" href="#how">{e(t['cta2'])}</a>
      </div>
    </div>
    <p class="status">{e(t['status'])}</p>
  </div>
</section>

<div class="marquee" aria-hidden="true"><div class="marquee-track">{mq}</div></div>

<section id="problem">
  <div class="wrap">
    <p class="kicker rv">{e(t['p_k'])}</p>
    <h2 class="h2 rv">{t['p_h']}</h2>
    <div class="stats rv">{stats}</div>
    <p class="source rv">{e(t['source'])}</p>
    <ol class="facts3">{facts}</ol>
  </div>
</section>

<section id="how">
  <div class="wrap">
    <p class="kicker rv">{e(t['h_k'])}</p>
    <h2 class="h2 rv">{t['h_h']}</h2>
    <p class="lede rv">{e(t['h_l'])}</p>
  </div>
  <div class="film" id="film">
    <div class="film-in">
      <canvas role="img" aria-label="{e(t['sim_label'])}"></canvas>
      <span class="film-tag">{e(t['pill'])}</span>
      <div class="wrap film-text">
        <ol class="steps">{steps}</ol>
        <div class="film-bar" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
      </div>
    </div>
  </div>
  <div class="wrap">
    <figure class="console rv">
      <div class="console-bar">
        <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
        <span>{e(t['bar'])}</span>
        <span class="pills"><span class="pill">{e(t['pill'])}</span></span>
      </div>
      <video class="simvid" controls muted loop playsinline preload="none" poster="/assets/media/sim_main_{vl}.jpg" aria-label="{e(t['sim_label'])}" data-inview data-src="/assets/media/sim_main_{vl}.mp4"></video>
      <figcaption class="note">{e(t['sim_note'])}</figcaption>
    </figure>
    <div class="clips clips-wide clips-sim rv">{sims}</div>
    <figure class="console console-lapse rv">
      <div class="console-bar">
        <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
        <span>{e(t['lapse_bar'])}</span>
        <span class="pills"><span class="pill">{e(t['pill'])}</span></span>
      </div>
      <video class="simvid" controls muted loop playsinline preload="none" poster="/assets/media/sim_lapse_{vl}.jpg" aria-label="{e(t['lapse_label'])}" data-inview data-src="/assets/media/sim_lapse_{vl}.mp4"></video>
      <figcaption class="note">{e(t['lapse_note'])}</figcaption>
    </figure>
  </div>
</section>

<section id="scope">
  <div class="wrap">
    <p class="kicker rv">{e(t['s_k'])}</p>
    <h2 class="h2 rv">{t['s_h']}</h2>
    <div class="plans">{plans}</div>
  </div>
</section>

<section id="footage">
  <div class="wrap">
    <p class="kicker rv">{e(t['f_k'])}</p>
    <h2 class="h2 rv">{t['f_h']}</h2>
    <p class="lede rv">{e(t['f_l'])}</p>
    <div class="clips clips-wide rv">{clips}</div>
    <a class="more rv" href="/data/">{e(t['f_link'])} <span class="arrow">→</span></a>
  </div>
</section>

<section id="about">
  <div class="wrap">
    <p class="kicker rv">{e(t['a_k'])}</p>
    <h2 class="h2 rv">{t['a_h']}</h2>
    <ul class="about4">{about}</ul>
  </div>
</section>

<section id="road">
  <div class="wrap">
    <p class="kicker rv">{e(t['r_k'])}</p>
    <h2 class="h2 rv">{t['r_h']}</h2>
    <div class="ladder">{rungs}</div>
  </div>
</section>

<section id="faq">
  <div class="wrap faq">
    <div><p class="kicker rv">{e(t['q_k'])}</p><h2 class="h2 rv">{e(t['q_h'])}</h2></div>
    <div class="faq-list">{faq}</div>
  </div>
</section>

<section class="final" id="contact">
  <div class="wrap">
    <h2 class="rv">{t['c_h']}</h2>
    <p class="rv">{e(t['c_p'])}</p>
    <div class="cta rv">
      <a class="btn btn-hv" href="{mail}">{e(t['c_btn'])} <span class="arrow">→</span></a>
      <a class="btn btn-ghost" href="mailto:{MAIL}">{MAIL}</a>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap">
    <span>© 2026 Gleipnir · Vienna</span>
    <nav aria-label="Footer"><a href="/data/">{e(t['foot'][0])}</a><a href="/imprint">{e(t['foot'][1])}</a><a href="/privacy">{e(t['foot'][2])}</a></nav>
  </div>
</footer>
</body>
</html>
"""


def main():
    (PUB / "assets" / "wire.css").write_text(CSS, encoding="utf-8")
    (PUB / "index.html").write_text(page("en", "/"), encoding="utf-8")
    for l in LANGS:
        d = PUB / l
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(l, "/" if l == "en" else PATHS[l]), encoding="utf-8")
    print("built", ", ".join(LANGS))


if __name__ == "__main__":
    main()
