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
    title="Gleipnir: the robot that inserts the wires",
    desc="We are building a table-top robot cell that inserts wires into terminal strips, for small-series control cabinet shops. Test bench stage; looking for shops to talk to.",
    skip="Skip to content",
    nav=["Problem", "How it works", "Scope", "Roadmap", "FAQ"],
    btn="Talk to us", subject="Wiring conversation",
    hud="WIRING BY HAND · TODAY<br>FOOTAGE <b>OUR OWN</b> · SLOVAKIA",
    kicker="Wiring robot for small-series panel shops",
    h1="The robot that<br>inserts <span class=\"hv\">the wires</span>",
    lead="In a control cabinet, about half of the build time goes into wiring. We are building a table-top robot cell that inserts wires into terminal strips, for shops where every cabinet is different.",
    status="Status, December 2026: test bench in progress. Nothing for sale yet. We are looking for panel shops to talk to and to run a first test with.",
    cta1="Talk to us", cta2="How it should work",
    marquee=["terminal blocks", "push-in", "ferrules", "terminal strips", "small series", "batch size 1", "connection list", "circuit diagram as PDF", "DIN rail", "pull test", "wire by wire"],
    p_k="Why wiring", p_h="Half of the cabinet is <em>wiring by hand.</em>",
    stats=[("500", "", "wires in an average control cabinet"), ("54", "h", "of wiring per cabinet"), ("49", "%", "of the total build time"), ("~6.5", "min", "per wire, calculated from the two figures")],
    source="Source: ISW, University of Stuttgart, study “Schaltschrankbau 4.0”, 2017. Time per wire is our own calculation.",
    facts=[("Every cabinet is different", "Small series and one-offs. Classic automation needs repetition, so the work stays manual."),
           ("Existing machines are built for large shops", "Wire processing machines and wiring robots exist. They are sized and priced for high volumes."),
           ("Data often arrives as a PDF", "Many solutions expect complete 3D data. We start with a simple connection list.")],
    h_k="How it should work", h_h="A terminal strip on the table, <em>wire by wire.</em>",
    h_l="This is the goal for the first cell. The graphic is a schematic, not a product video.",
    bar="cell_01 / terminal_strip / push-in", pill="schematic", svg_label="Schematic of a robot gripper inserting wires into a terminal strip one by one",
    steps=[("01 / LOAD", "You place the strip", "A populated DIN rail on the table, prepared wires in the tray, and a list: which wire goes into which terminal."),
           ("02 / INSERT", "The robot inserts", "It picks a wire, finds the terminal with a camera and pushes the wire in. Force is measured on every insertion."),
           ("03 / CHECK", "Every wire is checked", "A short pull test after each insertion. Anything that does not hold goes to a separate tray."),
           ("04 / FINISH", "Your electrician finishes", "Routing in the duct, the remaining wires and the final test stay with your people.")],
    s_k="Where we start", s_h="One thing first, <em>done reliably.</em>",
    plans=[("Scope", "Terminal strips", "Push-in terminal blocks, one wire size, strip lying flat on the table. No complete cabinets yet."),
           ("What we need from you", "20 minutes", "A conversation about how wiring works in your shop: volumes, data, what you have already tried. Later, a sample strip and wires."),
           ("What it costs you", "Nothing", "The first test is free. We want to learn whether it works with your parts.")],
    f_k="Where we come from", f_h="We learned the work from the people <em>who do it.</em>",
    f_l="Before building a robot, we filmed electricians at work, from their own eyes. This is our own footage: preparing and connecting wires by hand.",
    caps=["strip wire ends", "prepare wires", "connect wires to terminals"],
    f_link="For robot teams: this footage is available as training data",
    r_k="Roadmap", r_h="From a test bench to a cell <em>in your shop.</em>",
    rungs=[("Now", "Test bench", "One terminal type, one wire size. We measure insertion force, time per wire and success rate.", "in progress"),
           ("Next", "First test with a shop", "Your terminal strips and your wires on our bench. Target: nine out of ten wires inserted without a human.", "looking for partners"),
           ("Then", "A cell in the shop", "A table-top cell, billed per inserted wire instead of a machine purchase.", "planned"),
           ("Goal", "The whole wire", "Both ends, routing in the duct, wire preparation.", "vision")],
    q_k="FAQ", q_h="Common questions.",
    faq=[("Can I buy it today?", "No. We are at the test bench stage. We are looking for shops for conversations and a first free test."),
         ("Which terminals and wires?", "We start with push-in terminal blocks and one wire size with ferrules. More types follow once the first one runs reliably."),
         ("Do I need Eplan or 3D data?", "Not for the first test. A connection list (wire, terminal) is enough. Tell us what your data looks like today, even if it is a PDF."),
         ("Does it replace my electricians?", "No. The robot is meant to take over repetitive insertion. Routing, checking and everything unusual stays with skilled people."),
         ("How is it different from existing wiring machines?", "Existing systems are built for higher volumes. We aim at small series: a table-top cell, a simple connection list, billing per wire."),
         ("Who is behind Gleipnir?", "Ivan Voloshyn, founder, Vienna. Gleipnir started by filming electricians at work for robot training. We still offer that footage."),
         ("Where are you based?", "Vienna, Austria. First shops: Austria, Germany, Czech Republic, Slovakia.")],
    c_h="How many wires<br>do you insert <span>per week?</span>", c_p="Write us two lines. We reply within a day.", c_btn="Write to us",
    foot=["Training data", "Imprint", "Privacy"],
)

T["de"] = dict(
    title="Gleipnir: der Roboter, der Drähte steckt",
    desc="Wir entwickeln eine Tischzelle, die Drähte in Klemmleisten steckt, für den Kleinserien-Schaltschrankbau. Stand: Prüfstand. Wir suchen Betriebe für Gespräche.",
    skip="Zum Inhalt",
    nav=["Problem", "Ablauf", "Umfang", "Fahrplan", "FAQ"],
    btn="Gespräch", subject="Gespräch Verdrahtung",
    hud="HANDVERDRAHTUNG · HEUTE<br>EIGENES <b>MATERIAL</b> · SLOWAKEI",
    kicker="Verdrahtungsroboter für den Kleinserien-Schaltschrankbau",
    h1="Der Roboter, der<br><span class=\"hv\">Drähte steckt</span>",
    lead="Im Schaltschrankbau entfällt rund die Hälfte der Fertigungszeit auf das Verdrahten. Wir entwickeln eine Tischzelle, die Drähte in Klemmleisten steckt. Für Betriebe, in denen jeder Schrank anders ist.",
    status="Stand Dezember 2026: Prüfstand im Aufbau. Noch nichts zu kaufen. Wir suchen Schaltschrankbauer für Gespräche und einen ersten Test.",
    cta1="Gespräch vereinbaren", cta2="So soll es funktionieren",
    marquee=["Reihenklemmen", "Push-in", "Aderendhülsen", "Klemmleisten", "Kleinserie", "Losgröße 1", "Verbindungsliste", "Stromlaufplan als PDF", "Tragschiene", "Auszugsprüfung", "Draht für Draht"],
    p_k="Warum Verdrahtung", p_h="Der halbe Schaltschrank ist <em>Handverdrahtung.</em>",
    stats=[("500", "", "Drähte in einem durchschnittlichen Schaltschrank"), ("54", "h", "Verdrahtungszeit pro Schrank"), ("49", "%", "der gesamten Fertigungszeit"), ("~6,5", "min", "pro Draht, aus beiden Werten gerechnet")],
    source="Quelle: ISW, Universität Stuttgart, Studie „Schaltschrankbau 4.0“, 2017. Zeit pro Draht: eigene Rechnung.",
    facts=[("Jeder Schrank ist anders", "Kleinserie und Losgröße 1. Klassische Automatisierung braucht Wiederholung, deshalb bleibt die Arbeit Handarbeit."),
           ("Vorhandene Maschinen sind für große Betriebe gebaut", "Drahtkonfektionierung und Verdrahtungsroboter gibt es. Ausgelegt und bepreist sind sie für hohe Stückzahlen."),
           ("Daten kommen oft als PDF", "Viele Lösungen setzen vollständige 3D-Daten voraus. Wir beginnen mit einer einfachen Verbindungsliste.")],
    h_k="So soll es funktionieren", h_h="Eine Klemmleiste auf dem Tisch, <em>Draht für Draht.</em>",
    h_l="Das ist das Ziel für die erste Zelle. Die Grafik ist ein Schema, kein Produktvideo.",
    bar="zelle_01 / klemmleiste / push-in", pill="Schema", svg_label="Schema: Ein Robotergreifer steckt Drähte nacheinander in eine Klemmleiste",
    steps=[("01 / EINLEGEN", "Sie legen die Leiste ein", "Bestückte Tragschiene auf den Tisch, vorbereitete Drähte in die Ablage, dazu eine Liste: welcher Draht in welche Klemme."),
           ("02 / STECKEN", "Der Roboter steckt", "Er greift einen Draht, findet die Klemme per Kamera und steckt ihn. Die Kraft wird bei jedem Stecken gemessen."),
           ("03 / PRÜFEN", "Jeder Draht wird geprüft", "Kurze Auszugsprüfung nach jedem Stecken. Was nicht hält, kommt in eine eigene Ablage."),
           ("04 / FERTIGSTELLEN", "Ihre Fachkraft macht fertig", "Verlegen im Kanal, die restlichen Drähte und die Endprüfung bleiben bei Ihren Leuten.")],
    s_k="Womit wir anfangen", s_h="Erst eine Sache, <em>dafür zuverlässig.</em>",
    plans=[("Umfang", "Klemmleisten", "Push-in-Reihenklemmen, ein Querschnitt, Leiste flach auf dem Tisch. Noch keine ganzen Schränke."),
           ("Was wir von Ihnen brauchen", "20 Minuten", "Ein Gespräch darüber, wie bei Ihnen verdrahtet wird: Mengen, Daten, was Sie schon probiert haben. Später eine Musterleiste und Drähte."),
           ("Was es Sie kostet", "Nichts", "Der erste Test ist kostenlos. Wir wollen lernen, ob es mit Ihren Teilen funktioniert.")],
    f_k="Woher wir kommen", f_h="Wir haben die Arbeit bei denen gelernt, <em>die sie machen.</em>",
    f_l="Bevor wir einen Roboter bauen, haben wir Elektriker bei der Arbeit gefilmt, aus ihrer eigenen Sicht. Das ist unser eigenes Material: Drähte von Hand vorbereiten und anschließen.",
    caps=["Aderenden abisolieren", "Drähte vorbereiten", "Drähte an Klemmen anschließen"],
    f_link="Für Robotik-Teams: Dieses Material gibt es als Trainingsdaten",
    r_k="Fahrplan", r_h="Vom Prüfstand zur Zelle <em>in Ihrer Werkstatt.</em>",
    rungs=[("Jetzt", "Prüfstand", "Ein Klemmentyp, ein Querschnitt. Wir messen Steckkraft, Zeit pro Draht und Erfolgsquote.", "im Aufbau"),
           ("Als Nächstes", "Erster Test mit einem Betrieb", "Ihre Klemmleisten und Ihre Drähte auf unserem Prüfstand. Ziel: neun von zehn Drähten ohne Eingriff gesteckt.", "Partner gesucht"),
           ("Danach", "Zelle im Betrieb", "Tischzelle, abgerechnet pro gestecktem Draht statt Maschinenkauf.", "geplant"),
           ("Ziel", "Der ganze Draht", "Beide Enden, Verlegen im Kanal, Drahtkonfektionierung.", "Vision")],
    q_k="FAQ", q_h="Häufige Fragen.",
    faq=[("Kann ich das heute kaufen?", "Nein. Wir sind beim Prüfstand. Wir suchen Betriebe für Gespräche und einen ersten kostenlosen Test."),
         ("Welche Klemmen und Drähte?", "Wir beginnen mit Push-in-Reihenklemmen und einem Querschnitt mit Aderendhülse. Weitere Typen folgen, sobald der erste zuverlässig läuft."),
         ("Brauche ich Eplan oder 3D-Daten?", "Für den ersten Test nicht. Eine Verbindungsliste (Draht, Klemme) genügt. Sagen Sie uns, wie Ihre Daten heute aussehen, auch wenn es ein PDF ist."),
         ("Ersetzt das meine Fachkräfte?", "Nein. Der Roboter soll das wiederholte Stecken übernehmen. Verlegen, Prüfen und alles Ungewöhnliche bleibt bei Fachkräften."),
         ("Was ist anders als bei vorhandenen Verdrahtungsanlagen?", "Vorhandene Anlagen sind für höhere Stückzahlen gebaut. Wir zielen auf Kleinserien: eine Tischzelle, eine einfache Verbindungsliste, Abrechnung pro Draht."),
         ("Wer steht hinter Gleipnir?", "Ivan Voloshyn, Gründer, Wien. Gleipnir hat damit begonnen, Elektriker bei der Arbeit für das Robotertraining zu filmen. Dieses Material bieten wir weiterhin an."),
         ("Wo sind Sie?", "Wien, Österreich. Erste Betriebe: Österreich, Deutschland, Tschechien, Slowakei.")],
    c_h="Wie viele Drähte<br>stecken Sie <span>pro Woche?</span>", c_p="Schreiben Sie uns zwei Zeilen. Wir antworten innerhalb eines Tages.", c_btn="Schreiben Sie uns",
    foot=["Trainingsdaten", "Impressum", "Datenschutz"],
)

T["cs"] = dict(
    title="Gleipnir: robot, který zapojuje vodiče",
    desc="Vyvíjíme stolní buňku, která zasouvá vodiče do svorkovnic, pro malosériovou výrobu rozváděčů. Stav: zkušební stanoviště. Hledáme dílny pro rozhovor.",
    skip="Přejít na obsah",
    nav=["Problém", "Postup", "Rozsah", "Plán", "FAQ"],
    btn="Rozhovor", subject="Rozhovor o zapojování",
    hud="RUČNÍ ZAPOJOVÁNÍ · DNES<br>VLASTNÍ <b>ZÁBĚRY</b> · SLOVENSKO",
    kicker="Robot na zapojování vodičů pro malosériovou výrobu rozváděčů",
    h1="Robot, který<br><span class=\"hv\">zapojuje vodiče</span>",
    lead="Při výrobě rozváděče připadá zhruba polovina času na zapojování. Vyvíjíme stolní buňku, která zasouvá vodiče do svorkovnic. Pro dílny, kde je každý rozváděč jiný.",
    status="Stav v prosinci 2026: stavíme zkušební stanoviště. Zatím nic neprodáváme. Hledáme výrobce rozváděčů pro rozhovor a první test.",
    cta1="Domluvit rozhovor", cta2="Jak to má fungovat",
    marquee=["řadové svorky", "push-in", "dutinky", "svorkovnice", "malé série", "kusová výroba", "seznam spojů", "schéma v PDF", "DIN lišta", "zkouška tahem", "vodič po vodiči"],
    p_k="Proč zapojování", p_h="Polovina rozváděče je <em>ruční zapojování.</em>",
    stats=[("500", "", "vodičů v průměrném rozváděči"), ("54", "h", "zapojování na jeden rozváděč"), ("49", "%", "celkového času výroby"), ("~6,5", "min", "na vodič, spočítáno z obou údajů")],
    source="Zdroj: ISW, Univerzita Stuttgart, studie „Schaltschrankbau 4.0“, 2017. Čas na vodič: vlastní výpočet.",
    facts=[("Každý rozváděč je jiný", "Malé série a kusová výroba. Klasická automatizace potřebuje opakování, proto práce zůstává ruční."),
           ("Dostupné stroje jsou stavěné pro velké výrobce", "Stroje na přípravu vodičů i zapojovací roboty existují. Velikostí i cenou jsou určené pro velké objemy."),
           ("Data často přicházejí jako PDF", "Mnoho řešení vyžaduje kompletní 3D data. My začínáme s jednoduchým seznamem spojů.")],
    h_k="Jak to má fungovat", h_h="Svorkovnice na stole, <em>vodič po vodiči.</em>",
    h_l="To je cíl první buňky. Obrázek je schéma, ne video produktu.",
    bar="bunka_01 / svorkovnice / push-in", pill="schéma", svg_label="Schéma: chapadlo robota postupně zasouvá vodiče do svorkovnice",
    steps=[("01 / VLOŽIT", "Položíte lištu", "Osazená DIN lišta na stůl, připravené vodiče do zásobníku a seznam: který vodič do které svorky."),
           ("02 / ZASUNOUT", "Robot zasouvá", "Uchopí vodič, kamerou najde svorku a zasune ho. Sílu měří při každém zasunutí."),
           ("03 / ZKONTROLOVAT", "Každý vodič se kontroluje", "Krátká zkouška tahem po každém zasunutí. Co nedrží, jde do zvláštního zásobníku."),
           ("04 / DOKONČIT", "Váš elektrikář dokončí", "Uložení do žlabů, zbylé vodiče a závěrečná zkouška zůstávají na vašich lidech.")],
    s_k="Čím začínáme", s_h="Nejdřív jedna věc, <em>zato spolehlivě.</em>",
    plans=[("Rozsah", "Svorkovnice", "Svorky push-in, jeden průřez, lišta naplocho na stole. Zatím ne celé rozváděče."),
           ("Co od vás potřebujeme", "20 minut", "Rozhovor o tom, jak u vás zapojování probíhá: objemy, data, co jste už zkoušeli. Později vzorovou lištu a vodiče."),
           ("Co vás to stojí", "Nic", "První test je zdarma. Chceme zjistit, jestli to funguje s vašimi díly.")],
    f_k="Odkud přicházíme", f_h="Práci jsme se učili od těch, <em>kdo ji dělají.</em>",
    f_l="Než jsme začali stavět robota, natáčeli jsme elektrikáře při práci, z jejich vlastního pohledu. Toto jsou naše vlastní záběry: ruční příprava a připojování vodičů.",
    caps=["odizolování konců vodičů", "příprava vodičů", "připojení vodičů do svorek"],
    f_link="Pro robotické týmy: tyto záběry nabízíme jako trénovací data",
    r_k="Plán", r_h="Od zkušebního stanoviště k buňce <em>ve vaší dílně.</em>",
    rungs=[("Teď", "Zkušební stanoviště", "Jeden typ svorky, jeden průřez. Měříme zasouvací sílu, čas na vodič a úspěšnost.", "stavíme"),
           ("Dále", "První test s dílnou", "Vaše svorkovnice a vaše vodiče na našem stanovišti. Cíl: devět z deseti vodičů zasunuto bez zásahu člověka.", "hledáme partnery"),
           ("Potom", "Buňka v dílně", "Stolní buňka, účtovaná za zasunutý vodič místo nákupu stroje.", "plánováno"),
           ("Cíl", "Celý vodič", "Oba konce, uložení do žlabu, příprava vodičů.", "vize")],
    q_k="FAQ", q_h="Časté otázky.",
    faq=[("Můžu si to dnes koupit?", "Ne. Jsme ve fázi zkušebního stanoviště. Hledáme dílny pro rozhovor a první bezplatný test."),
         ("Jaké svorky a vodiče?", "Začínáme se svorkami push-in a jedním průřezem s dutinkou. Další typy přidáme, až první poběží spolehlivě."),
         ("Potřebuji Eplan nebo 3D data?", "Pro první test ne. Stačí seznam spojů (vodič, svorka). Napište nám, jak vaše data vypadají dnes, i když je to PDF."),
         ("Nahradí to moje elektrikáře?", "Ne. Robot má převzít opakované zasouvání. Uložení, kontrola a vše neobvyklé zůstává na odbornících."),
         ("Čím se to liší od dostupných zapojovacích strojů?", "Dostupná zařízení jsou stavěná pro větší objemy. My míříme na malé série: stolní buňka, jednoduchý seznam spojů, platba za vodič."),
         ("Kdo stojí za Gleipnirem?", "Ivan Voloshyn, zakladatel, Vídeň. Gleipnir začal natáčením elektrikářů při práci pro trénování robotů. Tyto záběry nabízíme dál."),
         ("Kde sídlíte?", "Vídeň, Rakousko. První dílny: Rakousko, Německo, Česko, Slovensko.")],
    c_h="Kolik vodičů<br>zapojíte <span>za týden?</span>", c_p="Napište nám dva řádky. Odpovíme do jednoho dne.", c_btn="Napište nám",
    foot=["Trénovací data", "Tiráž", "Soukromí"],
)

T["sk"] = dict(
    title="Gleipnir: robot, ktorý zapája vodiče",
    desc="Vyvíjame stolovú bunku, ktorá zasúva vodiče do svorkovníc, pre malosériovú výrobu rozvádzačov. Stav: skúšobné pracovisko. Hľadáme dielne na rozhovor.",
    skip="Prejsť na obsah",
    nav=["Problém", "Postup", "Rozsah", "Plán", "FAQ"],
    btn="Rozhovor", subject="Rozhovor o zapájaní",
    hud="RUČNÉ ZAPÁJANIE · DNES<br>VLASTNÉ <b>ZÁBERY</b> · SLOVENSKO",
    kicker="Robot na zapájanie vodičov pre malosériovú výrobu rozvádzačov",
    h1="Robot, ktorý<br><span class=\"hv\">zapája vodiče</span>",
    lead="Pri výrobe rozvádzača pripadá približne polovica času na zapájanie. Vyvíjame stolovú bunku, ktorá zasúva vodiče do svorkovníc. Pre dielne, kde je každý rozvádzač iný.",
    status="Stav v decembri 2026: staviame skúšobné pracovisko. Zatiaľ nič nepredávame. Hľadáme výrobcov rozvádzačov na rozhovor a prvý test.",
    cta1="Dohodnúť rozhovor", cta2="Ako to má fungovať",
    marquee=["radové svorky", "push-in", "dutinky", "svorkovnice", "malé série", "kusová výroba", "zoznam spojov", "schéma v PDF", "DIN lišta", "skúška ťahom", "vodič po vodiči"],
    p_k="Prečo zapájanie", p_h="Polovica rozvádzača je <em>ručné zapájanie.</em>",
    stats=[("500", "", "vodičov v priemernom rozvádzači"), ("54", "h", "zapájania na jeden rozvádzač"), ("49", "%", "celkového času výroby"), ("~6,5", "min", "na vodič, vypočítané z oboch údajov")],
    source="Zdroj: ISW, Univerzita Stuttgart, štúdia „Schaltschrankbau 4.0“, 2017. Čas na vodič: vlastný výpočet.",
    facts=[("Každý rozvádzač je iný", "Malé série a kusová výroba. Klasická automatizácia potrebuje opakovanie, preto práca zostáva ručná."),
           ("Dostupné stroje sú stavané pre veľkých výrobcov", "Stroje na prípravu vodičov aj zapájacie roboty existujú. Veľkosťou aj cenou sú určené pre veľké objemy."),
           ("Dáta často prichádzajú ako PDF", "Mnohé riešenia vyžadujú kompletné 3D dáta. My začíname s jednoduchým zoznamom spojov.")],
    h_k="Ako to má fungovať", h_h="Svorkovnica na stole, <em>vodič po vodiči.</em>",
    h_l="To je cieľ prvej bunky. Obrázok je schéma, nie video produktu.",
    bar="bunka_01 / svorkovnica / push-in", pill="schéma", svg_label="Schéma: chápadlo robota postupne zasúva vodiče do svorkovnice",
    steps=[("01 / VLOŽIŤ", "Položíte lištu", "Osadená DIN lišta na stôl, pripravené vodiče do zásobníka a zoznam: ktorý vodič do ktorej svorky."),
           ("02 / ZASUNÚŤ", "Robot zasúva", "Uchopí vodič, kamerou nájde svorku a zasunie ho. Silu meria pri každom zasunutí."),
           ("03 / SKONTROLOVAŤ", "Každý vodič sa kontroluje", "Krátka skúška ťahom po každom zasunutí. Čo nedrží, ide do osobitného zásobníka."),
           ("04 / DOKONČIŤ", "Váš elektrikár dokončí", "Uloženie do žľabov, zvyšné vodiče a záverečná skúška zostávajú na vašich ľuďoch.")],
    s_k="Čím začíname", s_h="Najprv jedna vec, <em>zato spoľahlivo.</em>",
    plans=[("Rozsah", "Svorkovnice", "Svorky push-in, jeden prierez, lišta naplocho na stole. Zatiaľ nie celé rozvádzače."),
           ("Čo od vás potrebujeme", "20 minút", "Rozhovor o tom, ako u vás zapájanie prebieha: objemy, dáta, čo ste už skúšali. Neskôr vzorovú lištu a vodiče."),
           ("Čo vás to stojí", "Nič", "Prvý test je zadarmo. Chceme zistiť, či to funguje s vašimi dielmi.")],
    f_k="Odkiaľ prichádzame", f_h="Prácu sme sa učili od tých, <em>ktorí ju robia.</em>",
    f_l="Skôr než sme začali stavať robota, nakrúcali sme elektrikárov pri práci, z ich vlastného pohľadu. Toto sú naše vlastné zábery: ručná príprava a pripájanie vodičov.",
    caps=["odizolovanie koncov vodičov", "príprava vodičov", "pripojenie vodičov do svoriek"],
    f_link="Pre robotické tímy: tieto zábery ponúkame ako trénovacie dáta",
    r_k="Plán", r_h="Od skúšobného pracoviska k bunke <em>vo vašej dielni.</em>",
    rungs=[("Teraz", "Skúšobné pracovisko", "Jeden typ svorky, jeden prierez. Meriame zasúvaciu silu, čas na vodič a úspešnosť.", "staviame"),
           ("Ďalej", "Prvý test s dielňou", "Vaše svorkovnice a vaše vodiče na našom pracovisku. Cieľ: deväť z desiatich vodičov zasunutých bez zásahu človeka.", "hľadáme partnerov"),
           ("Potom", "Bunka v dielni", "Stolová bunka, účtovaná za zasunutý vodič namiesto nákupu stroja.", "plánované"),
           ("Cieľ", "Celý vodič", "Oba konce, uloženie do žľabu, príprava vodičov.", "vízia")],
    q_k="FAQ", q_h="Časté otázky.",
    faq=[("Môžem si to dnes kúpiť?", "Nie. Sme vo fáze skúšobného pracoviska. Hľadáme dielne na rozhovor a prvý bezplatný test."),
         ("Aké svorky a vodiče?", "Začíname so svorkami push-in a jedným prierezom s dutinkou. Ďalšie typy pridáme, keď prvý pobeží spoľahlivo."),
         ("Potrebujem Eplan alebo 3D dáta?", "Na prvý test nie. Stačí zoznam spojov (vodič, svorka). Napíšte nám, ako vaše dáta vyzerajú dnes, aj keď je to PDF."),
         ("Nahradí to mojich elektrikárov?", "Nie. Robot má prevziať opakované zasúvanie. Uloženie, kontrola a všetko neobvyklé zostáva na odborníkoch."),
         ("Čím sa to líši od dostupných zapájacích strojov?", "Dostupné zariadenia sú stavané pre väčšie objemy. My mierime na malé série: stolová bunka, jednoduchý zoznam spojov, platba za vodič."),
         ("Kto stojí za Gleipnirom?", "Ivan Voloshyn, zakladateľ, Viedeň. Gleipnir začal nakrúcaním elektrikárov pri práci na trénovanie robotov. Tieto zábery ponúkame ďalej."),
         ("Kde sídlite?", "Viedeň, Rakúsko. Prvé dielne: Rakúsko, Nemecko, Česko, Slovensko.")],
    c_h="Koľko vodičov<br>zapojíte <span>za týždeň?</span>", c_p="Napíšte nám dva riadky. Odpovieme do jedného dňa.", c_btn="Napíšte nám",
    foot=["Trénovacie dáta", "Tiráž", "Súkromie"],
)

# ---------- schematic ----------
N = 12
PITCH, X0, TW = 58, 161, 46          # terminal centres start at X0
STEP = 1.15                           # seconds per wire
PAUSE = 2.6
CYCLE = N * STEP + PAUSE
DROP = 78
COLORS = ["#FF6B1A", "#B9B6AF", "#FF6B1A", "#7CE0A3", "#B9B6AF", "#FF6B1A", "#B9B6AF", "#7CE0A3", "#FF6B1A", "#B9B6AF", "#FF6B1A", "#B9B6AF"]


def cx(i):
    return X0 + i * PITCH


def svg():
    o = ['<svg class="cell" viewBox="0 0 960 400" role="img" aria-label="%s">']
    o.append('<line class="c-table" x1="40" y1="352" x2="920" y2="352"/>')
    o.append('<rect class="c-beam" x="70" y="34" width="820" height="14" rx="4"/>')
    o.append('<rect class="c-post" x="70" y="34" width="12" height="318"/><rect class="c-post" x="878" y="34" width="12" height="318"/>')
    o.append('<rect class="c-rail" x="%d" y="300" width="%d" height="14" rx="2"/>' % (cx(0) - 40, (N - 1) * PITCH + 80))
    for i in range(N):
        x = cx(i)
        o.append('<g class="c-term"><rect x="%d" y="238" width="%d" height="64" rx="5"/><rect class="c-hole" x="%d" y="238" width="16" height="9" rx="2"/><circle class="c-led c-led-%d" cx="%d" cy="282" r="4.5"/></g>' % (x - TW // 2, TW, x - 8, i, x))
    for i in range(N):
        x = cx(i)
        bend = 34 if i % 2 == 0 else -34
        o.append('<g class="c-wire c-wire-%d"><path d="M%d 244 V150 q0 -46 %d -62" stroke="%s"/><rect class="c-ferrule" x="%d" y="226" width="7" height="20" rx="1.5"/></g>' % (i, x, bend, COLORS[i], x - 3.5))
    o.append('<g class="c-grip"><rect class="c-car" x="-26" y="26" width="52" height="30" rx="6"/><rect class="c-arm" x="-5" y="56" width="10" height="74"/><path class="c-jaw" d="M-16 130 h32 v10 h-8 v22 h-5 v-22 h-6 v22 h-5 v-22 h-8z"/><circle class="c-cam" cx="17" cy="41" r="4"/></g>')
    o.append("</svg>")
    return "".join(o)


def keyframes():
    def pct(t):
        return "%.2f%%" % (100 * t / CYCLE)
    css = []
    # gripper
    k = ["0%%{transform:translate(%dpx,0)}" % cx(0)]
    for i in range(N):
        t0 = i * STEP
        k.append("%s{transform:translate(%dpx,0)}" % (pct(t0 + STEP * .30), cx(i)))
        k.append("%s{transform:translate(%dpx,%dpx)}" % (pct(t0 + STEP * .62), cx(i), DROP))
        k.append("%s{transform:translate(%dpx,0)}" % (pct(t0 + STEP * .95), cx(i)))
    k.append("%s{transform:translate(%dpx,0)}" % (pct(N * STEP + PAUSE * .5), cx(N - 1)))
    k.append("100%%{transform:translate(%dpx,0)}" % cx(0))
    css.append("@keyframes grip{%s}" % "".join(k))
    for i in range(N):
        t0 = i * STEP
        a, b, c = pct(t0 + STEP * .29), pct(t0 + STEP * .30), pct(t0 + STEP * .62)
        css.append("@keyframes wire%d{0%%,%s{opacity:0;transform:translateY(-%dpx)}%s{opacity:1;transform:translateY(-%dpx)}%s,96%%{opacity:1;transform:none}100%%{opacity:0;transform:none}}" % (i, a, DROP, b, DROP, c))
        d, e = pct(t0 + STEP * .80), pct(t0 + STEP * .90)
        css.append("@keyframes led%d{0%%,%s{fill:#2E343C}%s,96%%{fill:#7CE0A3}100%%{fill:#2E343C}}" % (i, d, e))
        css.append(".c-wire-%d{animation:wire%d %.2fs linear infinite}.c-led-%d{animation:led%d %.2fs linear infinite}" % (i, i, CYCLE, i, i, CYCLE))
    css.append(".c-grip{animation:grip %.2fs cubic-bezier(.45,0,.55,1) infinite}" % CYCLE)
    return "\n".join(css)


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

/* schematic */
.cellbox{padding:10px 10px 0}
.cell{width:100%;height:auto}
.c-table{stroke:var(--line-2);stroke-width:2}
.c-beam{fill:var(--bg-3);stroke:var(--line-2)}
.c-post{fill:var(--bg-3)}
.c-rail{fill:#3A4049}
.c-term rect{fill:var(--bg-3);stroke:var(--line-2);stroke-width:1.5}
.c-term .c-hole{fill:#08090B;stroke:none}
.c-led{fill:#2E343C}
.c-wire path{fill:none;stroke-width:5;stroke-linecap:round}
.c-ferrule{fill:#D9D6CF}
.c-car{fill:var(--hv)}
.c-arm{fill:#3A4049}
.c-jaw{fill:#D9D6CF}
.c-cam{fill:#08090B}
.c-grip{transform:translate(161px,0)}
.note{padding:12px 18px 16px;font-family:var(--mono);font-size:.72rem;color:var(--fg-3);letter-spacing:.04em}
__KEYFRAMES__
@media(prefers-reduced-motion:reduce){.c-grip,.c-wire,.c-led{animation:none!important}.c-led{fill:#7CE0A3}}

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
    ids = ["problem", "how", "scope", "road", "faq"]
    nav = "".join('<a href="#%s">%s</a>' % (i, e(n)) for i, n in zip(ids, t["nav"]))
    mq = "".join("<span>%s</span>" % e(m) for m in t["marquee"]) * 2
    stats = "".join("<div><b>%s%s</b><span>%s</span></div>" % (e(a), ("<small>%s</small>" % e(u)) if u else "", e(d)) for a, u, d in t["stats"])
    facts = "".join('<li class="rv"><span class="n">0%d</span><h3>%s</h3><p>%s</p></li>' % (i + 1, e(h), e(p)) for i, (h, p) in enumerate(t["facts"]))
    steps = "".join('<li class="rv"><span class="n">%s</span><h3>%s</h3><p>%s</p></li>' % (e(n), e(h), e(p)) for n, h, p in t["steps"])
    plans = "".join('<div class="plan%s rv"><span class="t">%s</span><b>%s</b><p>%s</p></div>' % (" feat" if i == 1 else "", e(a), e(b), e(c)) for i, (a, b, c) in enumerate(t["plans"]))
    clips = "".join('<figure class="clip" data-src="/assets/media/clip_%d.mp4"><video muted loop playsinline preload="none"></video><span class="corner">0%d</span><span class="ph">…</span><figcaption class="cap"><b>0%d</b> %s</figcaption></figure>' % (n, i + 1, i + 1, e(c)) for i, (n, c) in enumerate(zip([1, 3, 5], t["caps"])))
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
    <video muted loop playsinline preload="none" poster="/assets/media/cover.jpg" aria-hidden="true" data-src="/assets/media/demo.mp4"></video>
  </div>
  <div class="hero-grid" aria-hidden="true"></div>
  <div class="vf" aria-hidden="true"><i></i><i></i><i></i><i></i></div>
  <div class="hud" aria-hidden="true">
    <span class="rec">REC <span id="tc">00:00:00:00</span></span>
    <span class="hud-r">{t['hud']}</span>
  </div>
  <div class="wrap hero-body">
    <p class="kicker">{e(t['kicker'])}</p>
    <h1>{t['h1']}</h1>
    <div class="hero-row">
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
    <figure class="console rv">
      <div class="console-bar">
        <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
        <span>{e(t['bar'])}</span>
        <span class="pills"><span class="pill">{e(t['pill'])}</span></span>
      </div>
      <div class="cellbox">{svg() % e(t['svg_label'])}</div>
    </figure>
    <ol class="steps">{steps}</ol>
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
    (PUB / "assets" / "wire.css").write_text(CSS.replace("__KEYFRAMES__", keyframes()), encoding="utf-8")
    (PUB / "index.html").write_text(page("en", "/"), encoding="utf-8")
    for l in LANGS:
        d = PUB / l
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(page(l, "/" if l == "en" else PATHS[l]), encoding="utf-8")
    print("built", ", ".join(LANGS))


if __name__ == "__main__":
    main()
