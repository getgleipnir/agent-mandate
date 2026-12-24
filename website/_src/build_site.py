#!/usr/bin/env python3
"""Builds the redesigned home page ("one wire runs through the page").

Run from website/:  python3 _src/build_wire.py && python3 _src/build_site.py
Shared copy comes from build_wire.T, new copy from X below. Only languages that
have an entry in X get the new page, the others keep the page from build_wire.py.
Styles: public/assets/site.css. Script: public/assets/site.js.
"""
import json
from urllib.parse import quote

from build_wire import BASE, LABEL, LANGS, MAIL, PATHS, PUB, T, e

LINKEDIN = "https://www.linkedin.com/company/getgleipnir"
STUDY = "https://www.rittal.com/imf/none/24_3105"  # ISW study, 54 h on p. 22, 49 % on p. 27
LOCALE = {"en": "en_GB", "de": "de_AT", "cs": "cs_CZ", "sk": "sk_SK"}
UPDATED = "2026-12-24"  # change it when the copy changes
SHARE = "2026-12"  # version of the link preview pictures, see _src/share/share.cjs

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
    film_play="Abspielen", film_stop="Anhalten",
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
    film_play="Play", film_stop="Pause",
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

X["cs"] = dict(
    nav=[("why", "Proč"), ("how", "Postup"), ("list", "Příklad"), ("start", "Zapojit se"), ("about", "O nás"), ("faq", "Otázky")],
    menu="Menu",
    h1="Robotická buňka, která zapojuje rozváděče",
    lead="Má připojit oba konce vodiče, uložit ho do žlabu a zkontrolovat každý spoj.",
    sim="Simulace. Zobrazené rameno je Franka.",
    why_h="Takhle vypadá 500 vodičů.",
    why_p="Tolik jich je v průměrném rozváděči. Jejich zapojení trvá asi 54 hodin, zhruba polovinu celkového času výroby.",
    wire="Vodič", of="z", hour="Hodina",
    why_label="500 vodičů, které se jeden po druhém připojují mezi žlabem a svorkovnicí",
    how_h="Vodič po vodiči, od zásobníku až po zkoušku tahem",
    lapse_h="A pak další.",
    lapse_p="Malá deska se 129 vodiči, řadu po řadě.",
    film_play="Přehrát", film_stop="Pozastavit",
    close_h="Tři místa, kde je to těžké",
    close=[("pushin", "Svorka push-in", "Dutinka se musí trefit do otvoru. Tím první buňka začíná."),
           ("screw", "Šroubová svorka na stykači", "Dva pohyby najednou: držet vodič a utahovat šroub."),
           ("duct", "Kabelový žlab", "Vodič je ohebný, a přesto musí zůstat tam, kam patří.")],
    list_h="Stačí seznam spojů",
    list_p="Který vodič vede odkud kam: víc dat první test nepotřebuje. Klepněte na řádek a vodič se uloží.",
    list_cols=["Vodič", "z", "do", "Délka"],
    list_note="Zjednodušený příklad, žádná data zákazníků. Délka je spočítaná z nakreslené trasy.",
    list_label="Montážní deska shora se zdrojem, řídicím systémem, relé a svorkovnicí",
    play="Pokračovat", pause="Pozastavit", reset="Vyprázdnit desku", laid="uloženo",
    start_h="Hledáme dílny pro první testy",
    start_p="První test s vašimi svorkovnicemi je zdarma. Chceme zjistit, jestli to funguje s vašimi díly.",
    start=[("Nejdřív rozhovor", "20 minut o tom, jak u vás zapojování probíhá: objemy, data, co jste už zkoušeli."),
           ("Potom vzorová lišta", "Pošlete nám svorkovnici a vodiče. Začínáme se svorkami push-in a jedním průřezem."),
           ("Potom výsledek", "Dostanete naměřené hodnoty: zasouvací sílu, čas na vodič a kolik vodičů se zasunulo bez zásahu.")],
    road_h="Kde teď jsme",
    about_h="Gleipnir staví ve Vídni buňku přesně pro tuto práci",
    about_p="Gleipnir založil v roce 2026 Ivan Voloshyn. Děláme jednu věc: robotickou buňku, která zapojuje rozváděče.",
    name_h="Odkud je to jméno",
    name_p="Gleipnir je v severské mytologii pouto, které drží vlka Fenrira. Je tenké jako hedvábí, a přesto se nepřetrhne.",
    faq_h="Časté otázky",
    end_h="Kolik vodičů zapojíte za týden?",
    mail="Napsat e-mail", tz="Gleipnir e.U., Vídeň",
)

X["sk"] = dict(
    nav=[("why", "Prečo"), ("how", "Postup"), ("list", "Príklad"), ("start", "Zapojiť sa"), ("about", "O nás"), ("faq", "Otázky")],
    menu="Menu",
    h1="Robotická bunka, ktorá zapája rozvádzače",
    lead="Má pripojiť oba konce vodiča, uložiť ho do žľabu a skontrolovať každý spoj.",
    sim="Simulácia. Zobrazené rameno je Franka.",
    why_h="Takto vyzerá 500 vodičov.",
    why_p="Toľko ich je v priemernom rozvádzači. Ich zapojenie trvá asi 54 hodín, približne polovicu celkového času výroby.",
    wire="Vodič", of="z", hour="Hodina",
    why_label="500 vodičov, ktoré sa jeden po druhom pripájajú medzi žľabom a svorkovnicou",
    how_h="Vodič po vodiči, od zásobníka až po skúšku ťahom",
    lapse_h="A potom ďalší.",
    lapse_p="Malá doska so 129 vodičmi, rad po rade.",
    film_play="Prehrať", film_stop="Pozastaviť",
    close_h="Tri miesta, kde je to ťažké",
    close=[("pushin", "Svorka push-in", "Dutinka sa musí trafiť do otvoru. Týmto prvá bunka začína."),
           ("screw", "Skrutková svorka na stýkači", "Dva pohyby naraz: držať vodič a uťahovať skrutku."),
           ("duct", "Káblový žľab", "Vodič je ohybný, a predsa musí zostať tam, kam patrí.")],
    list_h="Stačí zoznam spojov",
    list_p="Ktorý vodič vedie odkiaľ kam: viac dát prvý test nepotrebuje. Ťuknite na riadok a vodič sa uloží.",
    list_cols=["Vodič", "z", "do", "Dĺžka"],
    list_note="Zjednodušený príklad, žiadne dáta zákazníkov. Dĺžka je vypočítaná z nakreslenej trasy.",
    list_label="Montážna doska zhora so zdrojom, riadiacim systémom, relé a svorkovnicou",
    play="Pokračovať", pause="Pozastaviť", reset="Vyprázdniť dosku", laid="uložené",
    start_h="Hľadáme dielne na prvé testy",
    start_p="Prvý test s vašimi svorkovnicami je zadarmo. Chceme zistiť, či to funguje s vašimi dielmi.",
    start=[("Najprv rozhovor", "20 minút o tom, ako u vás zapájanie prebieha: objemy, dáta, čo ste už skúšali."),
           ("Potom vzorová lišta", "Pošlete nám svorkovnicu a vodiče. Začíname so svorkami push-in a jedným prierezom."),
           ("Potom výsledok", "Dostanete namerané hodnoty: zasúvaciu silu, čas na vodič a koľko vodičov sa zasunulo bez zásahu.")],
    road_h="Kde sme teraz",
    about_h="Gleipnir stavia vo Viedni bunku presne na túto prácu",
    about_p="Gleipnir založil v roku 2026 Ivan Voloshyn. Robíme jednu vec: robotickú bunku, ktorá zapája rozvádzače.",
    name_h="Odkiaľ je to meno",
    name_p="Gleipnir je v severskej mytológii puto, ktoré drží vlka Fenrira. Je tenké ako hodváb, a predsa sa nepretrhne.",
    faq_h="Časté otázky",
    end_h="Koľko vodičov zapojíte za týždeň?",
    mail="Napísať e-mail", tz="Gleipnir e.U., Viedeň",
)

# Copy that replaces the text from build_wire.T on the new page. The stage of the project is
# said once, in the roadmap and in the FAQ. The word "simulation" stays on every simulated picture.
NEW = {}
NEW["en"] = dict(
    title="Gleipnir: robot cell for control cabinet wiring",
    desc="Robot cell that wires control cabinets: connects both ends of a wire, lays it into the duct, checks every connection. For small series. Pilot shops for 2027.",
    source="Source: ISW, University of Stuttgart, study “Schaltschrankbau 4.0”, 2017 (PDF, in German).",
    gap=" Your skilled people are missing that time elsewhere.",
    c_p="Two lines are enough: how many cabinets you build a month and which terminals you use. We reply within a day.",
    body="Hello Ivan,\n\ncabinets per month: \nterminals we use: \nour wiring data (Eplan, Excel, PDF): \n\n",
    copied="Address copied",
    videos=("One wire, both ends", "Time-lapse: a small panel with 129 wires"),
    lead="It connects both ends of a wire, lays it into the duct and checks every connection. Made for small series.",
    status="Pilot places for 2027: we are looking for shops in Austria, Germany, the Czech Republic and Slovakia.",
    how="How it works",
    sim_note="Simulation. The arm shown is a Franka. The first cell starts with push-in terminals.",
    lapse_note="Time-lapse simulation. The length of the video is not the build time.",
    start_p="The first test with your terminal strips is free. You see how the robot copes with your own parts.",
    test="Your terminal strips and your wires on our bench. You get every measurement.",
    have="A simulation of the whole wire, from the first terminal to the second, and of a small panel with 129 wires. A test bench in Vienna with real push-in terminals.",
    faq=[("What is Gleipnir?", "Gleipnir is a company in Vienna that builds a robot cell for wiring control cabinets. The cell is designed to connect both ends of each wire, lay the wire into the duct and check every connection with a pull test. It is made for panel shops with small series and one-offs."),
         ("How long does it take to wire a control cabinet?", "About 54 hours for an average cabinet with 500 wires. That is 49% of the total build time, according to the study “Schaltschrankbau 4.0” by ISW, University of Stuttgart, 2017."),
         ("When can I get a cell?", "Tests with pilot shops are planned for 2027. First we test your terminal strips on our bench, then a cell comes to your shop. It is rented by the month.")],
    take="It starts with a 20-minute conversation. Then you send us a terminal strip and wires. The first test with your parts is free.",
    who="Ivan Voloshyn, founder. The company is Gleipnir e.U., registered in Vienna under FN 694892a.",
)
NEW["de"] = dict(
    title="Gleipnir: Roboterzelle für Schaltschrankverdrahtung",
    desc="Roboterzelle, die Schaltschränke verdrahtet: beide Drahtenden anschließen, in den Kanal legen, jeden Anschluss prüfen. Für Kleinserien. Pilotbetriebe 2027.",
    source="Quelle: ISW, Universität Stuttgart, Studie „Schaltschrankbau 4.0“, 2017 (PDF).",
    gap=" Diese Zeit fehlt Ihren Fachkräften an anderer Stelle.",
    c_p="Zwei Zeilen genügen: wie viele Schränke Sie im Monat bauen und welche Klemmen Sie verwenden. Wir antworten innerhalb eines Tages.",
    body="Hallo Herr Voloshyn,\n\nSchränke pro Monat: \nKlemmen, die wir verwenden: \nUnsere Verdrahtungsdaten (Eplan, Excel, PDF): \n\n",
    copied="Adresse kopiert",
    videos=("Ein Draht, beide Enden", "Zeitraffer: eine kleine Platte mit 129 Drähten"),
    lead="Sie schließt beide Enden eines Drahts an, legt ihn in den Kanal und prüft jeden Anschluss. Gebaut für Kleinserien.",
    status="Pilotplätze für 2027: Wir suchen Betriebe in Österreich, Deutschland, Tschechien und der Slowakei.",
    how="So funktioniert es",
    sim_note="Simulation. Gezeigt ist ein Arm von Franka. Die erste Zelle beginnt mit Push-in-Klemmen.",
    lapse_note="Simulation im Zeitraffer. Die Länge des Videos ist nicht die Bauzeit.",
    start_p="Der erste Test mit Ihren Klemmleisten ist kostenlos. Sie sehen, wie der Roboter mit Ihren eigenen Teilen zurechtkommt.",
    test="Ihre Klemmleisten und Ihre Drähte auf unserem Prüfstand. Sie bekommen alle Messwerte.",
    have="Eine Simulation des ganzen Drahts, von der ersten Klemme bis zur zweiten, und einer kleinen Platte mit 129 Drähten. Einen Prüfstand in Wien mit echten Push-in-Klemmen.",
    faq=[("Was ist Gleipnir?", "Gleipnir ist ein Unternehmen aus Wien und baut eine Roboterzelle für die Verdrahtung von Schaltschränken. Die Zelle ist dafür ausgelegt, beide Enden jedes Drahts anzuschließen, den Draht in den Kanal zu legen und jeden Anschluss mit einer Auszugsprüfung zu prüfen. Sie ist für Schaltschrankbauer mit Kleinserien und Losgröße 1 gedacht."),
         ("Wie lange dauert die Verdrahtung eines Schaltschranks?", "Rund 54 Stunden bei einem durchschnittlichen Schrank mit 500 Drähten. Das sind 49 % der gesamten Fertigungszeit, laut der Studie „Schaltschrankbau 4.0“ des ISW, Universität Stuttgart, 2017."),
         ("Wann bekomme ich eine Zelle?", "Tests mit Pilotbetrieben sind für 2027 geplant. Zuerst testen wir Ihre Klemmleisten auf unserem Prüfstand, danach kommt eine Zelle in Ihren Betrieb. Sie wird monatlich gemietet.")],
    take="Am Anfang steht ein Gespräch von 20 Minuten. Danach schicken Sie uns eine Klemmleiste und Drähte. Der erste Test mit Ihren Teilen ist kostenlos.",
    who="Ivan Voloshyn, Gründer. Das Unternehmen ist die Gleipnir e.U., eingetragen in Wien unter FN 694892a.",
)
NEW["cs"] = dict(
    title="Gleipnir: robotická buňka na zapojování rozváděčů",
    desc="Robotická buňka, která zapojuje rozváděče: připojí oba konce vodiče, uloží ho do žlabu a zkontroluje každý spoj. Pro malé série. Pilotní dílny 2027.",
    source="Zdroj: ISW, Univerzita Stuttgart, studie „Schaltschrankbau 4.0“, 2017 (PDF, německy).",
    gap=" Ten čas vašim odborníkům chybí jinde.",
    c_p="Stačí dva řádky: kolik rozváděčů měsíčně vyrobíte a jaké svorky používáte. Odpovíme do jednoho dne.",
    body="Dobrý den,\n\nrozváděčů za měsíc: \nsvorky, které používáme: \nnaše data pro zapojení (Eplan, Excel, PDF): \n\n",
    copied="Adresa zkopírována",
    videos=("Jeden vodič, oba konce", "Časosběr: malá deska se 129 vodiči"),
    lead="Připojí oba konce vodiče, uloží ho do žlabu a zkontroluje každý spoj. Je určená pro malé série.",
    status="Pilotní místa na rok 2027: hledáme dílny v Rakousku, Německu, Česku a na Slovensku.",
    how="Jak to funguje",
    sim_note="Simulace. Zobrazené rameno je Franka. První buňka začíná se svorkami push-in.",
    lapse_note="Časosběrná simulace. Délka videa není doba výroby.",
    start_p="První test s vašimi svorkovnicemi je zdarma. Uvidíte, jak si robot poradí s vašimi vlastními díly.",
    test="Vaše svorkovnice a vaše vodiče na našem stanovišti. Dostanete všechny naměřené hodnoty.",
    have="Simulaci celého vodiče, od první svorky ke druhé, a malé desky se 129 vodiči. Zkušební stanoviště ve Vídni se skutečnými svorkami push-in.",
    faq=[("Co je Gleipnir?", "Gleipnir je firma z Vídně, která staví robotickou buňku na zapojování rozváděčů. Buňka je navržená tak, aby připojila oba konce každého vodiče, uložila vodič do žlabu a každý spoj zkontrolovala zkouškou tahem. Je určená výrobcům rozváděčů s malými sériemi a kusovou výrobou."),
         ("Jak dlouho trvá zapojení rozváděče?", "Asi 54 hodin u průměrného rozváděče s 500 vodiči. To je 49 % celkového času výroby podle studie „Schaltschrankbau 4.0“, ISW, Univerzita Stuttgart, 2017."),
         ("Kdy můžu buňku dostat?", "Testy s pilotními dílnami plánujeme na rok 2027. Nejdřív vyzkoušíme vaše svorkovnice na našem stanovišti, potom přijde buňka do vaší dílny. Pronajímá se měsíčně.")],
    take="Začíná se rozhovorem na 20 minut. Potom nám pošlete svorkovnici a vodiče. První test s vašimi díly je zdarma.",
    who="Ivan Voloshyn, zakladatel. Firma je Gleipnir e.U., zapsaná ve Vídni pod číslem FN 694892a.",
)
NEW["sk"] = dict(
    title="Gleipnir: robotická bunka na zapájanie rozvádzačov",
    desc="Robotická bunka, ktorá zapája rozvádzače: pripojí oba konce vodiča, uloží ho do žľabu a skontroluje každý spoj. Pre malé série. Pilotné dielne 2027.",
    source="Zdroj: ISW, Univerzita Stuttgart, štúdia „Schaltschrankbau 4.0“, 2017 (PDF, po nemecky).",
    gap=" Ten čas vašim odborníkom chýba inde.",
    c_p="Stačia dva riadky: koľko rozvádzačov mesačne vyrobíte a aké svorky používate. Odpovieme do jedného dňa.",
    body="Dobrý deň,\n\nrozvádzačov za mesiac: \nsvorky, ktoré používame: \nnaše dáta na zapojenie (Eplan, Excel, PDF): \n\n",
    copied="Adresa skopírovaná",
    videos=("Jeden vodič, oba konce", "Časozber: malá doska so 129 vodičmi"),
    lead="Pripojí oba konce vodiča, uloží ho do žľabu a skontroluje každý spoj. Je určená pre malé série.",
    status="Pilotné miesta na rok 2027: hľadáme dielne v Rakúsku, Nemecku, Česku a na Slovensku.",
    how="Ako to funguje",
    sim_note="Simulácia. Zobrazené rameno je Franka. Prvá bunka začína so svorkami push-in.",
    lapse_note="Časozberná simulácia. Dĺžka videa nie je čas výroby.",
    start_p="Prvý test s vašimi svorkovnicami je zadarmo. Uvidíte, ako si robot poradí s vašimi vlastnými dielmi.",
    test="Vaše svorkovnice a vaše vodiče na našom pracovisku. Dostanete všetky namerané hodnoty.",
    have="Simuláciu celého vodiča, od prvej svorky k druhej, a malej dosky so 129 vodičmi. Skúšobné pracovisko vo Viedni so skutočnými svorkami push-in.",
    faq=[("Čo je Gleipnir?", "Gleipnir je firma z Viedne, ktorá stavia robotickú bunku na zapájanie rozvádzačov. Bunka je navrhnutá tak, aby pripojila oba konce každého vodiča, uložila vodič do žľabu a každý spoj skontrolovala skúškou ťahom. Je určená výrobcom rozvádzačov s malými sériami a kusovou výrobou."),
         ("Ako dlho trvá zapojenie rozvádzača?", "Asi 54 hodín pri priemernom rozvádzači s 500 vodičmi. To je 49 % celkového času výroby podľa štúdie „Schaltschrankbau 4.0“, ISW, Univerzita Stuttgart, 2017."),
         ("Kedy môžem bunku dostať?", "Testy s pilotnými dielňami plánujeme na rok 2027. Najprv vyskúšame vaše svorkovnice na našom pracovisku, potom príde bunka do vašej dielne. Prenajíma sa mesačne.")],
    take="Začína sa rozhovorom na 20 minút. Potom nám pošlete svorkovnicu a vodiče. Prvý test s vašimi dielmi je zadarmo.",
    who="Ivan Voloshyn, zakladateľ. Firma je Gleipnir e.U., zapísaná vo Viedni pod číslom FN 694892a.",
)
for _l, _n in NEW.items():
    _t = T[_l]
    _t.update(og_title=_t["title"], title=_n["title"], source=_n["source"], c_p=_n["c_p"], body=_n["body"], copied=_n["copied"], videos=_n["videos"])
    _t.update(desc=_n["desc"], status=_n["status"], cta2=_n["how"], sim_note=_n["sim_note"], lapse_note=_n["lapse_note"])
    X[_l].update(why_p=X[_l]["why_p"] + _n["gap"], lead=_n["lead"], start_p=_n["start_p"])
    _r, _a, _q = list(_t["rungs"]), list(_t["about"]), list(_t["faq"])
    _r[1] = (_r[1][0], _r[1][1], _n["test"], _r[1][3])
    _a[2] = (_a[2][0], _n["have"])
    _q[0], _q[5] = (_q[0][0], _n["take"]), (_q[5][0], _n["who"])
    _t.update(rungs=_r, about=_a, faq=_n["faq"] + _q)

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
    mail = "mailto:%s?subject=%s" % (MAIL, quote(t["subject"])) + "&body=" + quote(t["body"].replace("\n", "\r\n"))
    canon = BASE + canonical_path
    share = "%s/assets/share/%s-%s.jpg" % (BASE, lang, SHARE)
    alts = "".join('<link rel="alternate" hreflang="%s" href="%s%s">' % (l, BASE, "/" if l == "en" else PATHS[l]) for l in LANGS)
    alts += '<link rel="alternate" hreflang="x-default" href="%s/">' % BASE
    langs = "".join('<a href="%s" lang="%s" hreflang="%s"%s>%s</a>' % (PATHS[l], l, l, ' aria-current="page"' if l == lang else "", LABEL[l]) for l in ["de", "en", "cs", "sk"])
    nav = "".join('<a href="#%s">%s</a>' % (i, e(n)) for i, n in x["nav"])
    film = "sim_wire"  # the whole wire, without captions
    vl = "de" if lang == "de" else "en"
    facts = "".join("<li><h3>%s</h3><p>%s</p></li>" % (e(h), e(p)) for h, p in t["facts"])
    steps = "".join('<li%s><button type="button"><i></i>%s</button><p>%s</p></li>' % (' class="on"' if i == 0 else "", e(h), e(p)) for i, (_, h, p) in enumerate(t["steps"]))
    close = "".join(
        '<figure class="shot shot-%s"><video muted loop playsinline preload="none" poster="/assets/media/sim_%s.jpg" data-src="/assets/media/sim_%s.mp4" aria-label="%s: %s"></video>'
        "<figcaption><b>%s</b> %s</figcaption></figure>" % (n, n, n, e(t["pill"]), e(h), e(h), e(p)) for n, h, p in x["close"])
    start = "".join("<li><h3>%s</h3><p>%s</p></li>" % (e(h), e(p)) for h, p in x["start"])
    road = "".join('<li%s>%s<div><span class="when">%s</span><h3>%s</h3><p>%s</p></div></li>' % (' class="now"' if i == 0 else "", BLOCK, e(w), e(h), e(p)) for i, (w, h, p, _) in enumerate(t["rungs"]))
    about = "".join("<div><h3>%s</h3><p>%s</p></div>" % (e(h), e(p)) for h, p in t["about"][1:] + [(x["name_h"], x["name_p"])])
    faq = "".join("<details><summary>%s</summary><p>%s</p></details>" % (e(q), e(a)) for q, a in t["faq"])
    cols = "".join("<th scope=\"col\">%s</th>" % e(c) for c in x["list_cols"])
    ui = {k: x[k] for k in ("play", "pause", "laid", "wire", "of", "hour")}
    ui["lang"] = lang
    ui["copied"] = t["copied"]
    org_id, site_id = BASE + "/#organization", BASE + "/#website"
    org = {"@type": "Organization", "@id": org_id, "name": "Gleipnir", "legalName": "Gleipnir e.U.", "url": BASE + "/", "logo": BASE + "/assets/icons/icon-512.png",
           "description": t["desc"], "foundingDate": "2026", "founder": {"@type": "Person", "@id": BASE + "/#founder", "name": "Ivan Voloshyn", "jobTitle": "Founder", "worksFor": {"@id": org_id}},
           "address": {"@type": "PostalAddress", "addressLocality": "Vienna", "addressCountry": "AT"}, "areaServed": ["AT", "DE", "CZ", "SK"],
           "email": MAIL, "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "email": MAIL, "availableLanguage": ["de", "en"]}, "sameAs": [LINKEDIN],
           "knowsAbout": ["control cabinet wiring", "Schaltschrankverdrahtung", "robotic wire insertion", "push-in terminals"],
           "disambiguatingDescription": "Gleipnir (getgleipnir.com) is a Vienna-based company that builds robot cells for control cabinet wiring."}
    site = {"@type": "WebSite", "@id": site_id, "url": BASE + "/", "name": "Gleipnir", "publisher": {"@id": org_id}, "inLanguage": LANGS}
    web = {"@type": "WebPage", "@id": canon + "#webpage", "url": canon, "name": t["title"], "description": t["desc"], "inLanguage": lang, "isPartOf": {"@id": site_id}, "about": {"@id": org_id},
           "datePublished": "2026-12-24", "dateModified": UPDATED, "primaryImageOfPage": share}
    videos = [{"@type": "VideoObject", "name": n + " (" + t["pill"] + ")", "description": d, "thumbnailUrl": BASE + "/assets/media/" + f + ".jpg", "contentUrl": BASE + "/assets/media/" + f + ".mp4",
               "uploadDate": "2026-12-24T11:27:00+01:00", "duration": s, "inLanguage": lang, "publisher": {"@id": org_id}}
              for n, d, f, s in ((t["videos"][0], t["sim_label"], film, "PT32S"), (t["videos"][1], t["lapse_label"], "sim_lapse_" + vl, "PT19S"))]
    faqld = {"@type": "FAQPage", "@id": canon + "#faq", "inLanguage": lang, "isPartOf": {"@id": canon + "#webpage"},
             "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}
    ld = {"@context": "https://schema.org", "@graph": [org, site, web, *videos, faqld]}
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
<meta property="og:type" content="website"><meta property="og:site_name" content="Gleipnir"><meta property="og:url" content="{canon}"><meta property="og:title" content="{e(t['og_title'])}"><meta property="og:description" content="{e(t['desc'])}"><meta property="og:image" content="{share}"><meta property="og:image:alt" content="{e(x['h1'])}"><meta property="og:locale" content="{LOCALE[lang]}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="text/plain" href="/llms.txt" title="LLM summary">
<link rel="preload" href="/assets/fonts/barlow-semi-condensed-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/barlow-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/media/sim_hero.jpg" as="image" fetchpriority="high">
<link rel="stylesheet" href="/assets/site.css">
<script src="/assets/site.js" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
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
  <div class="wrap why-count"><p class="count"><span id="n-wire">{e(x['wire'])} 500 {e(x['of'])} 500</span><span id="n-hour">{e(x['hour'])} 54 {e(x['of'])} 54</span></p><p class="fine"><a href="{STUDY}" rel="noopener">{e(t['source'])}</a></p></div>
  <div class="wrap"><ul class="facts">{facts}</ul></div>
</section>

<section class="how" id="how">
  <div class="wrap"><h2>{e(x['how_h'])}</h2></div>
  <div class="film" id="film">
    <div class="film-pic"><video muted playsinline preload="none" poster="/assets/media/{film}.jpg" aria-label="{e(t['sim_label'])}" data-film="/assets/media/{film}.mp4"></video>
      <span class="film-tag">{e(t['pill'])}</span><button type="button" class="film-btn" data-play="{e(x['film_play'])}" data-stop="{e(x['film_stop'])}">{e(x['film_play'])}</button></div>
    <ol class="wrap steps">{steps}</ol>
  </div>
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
<footer class="foot"><div class="wrap"><span>© 2026 {e(x['tz'])}</span><nav aria-label="Footer"><a href="/data/">{e(t['foot'][0])}</a><a href="{LINKEDIN}" rel="noopener me">LinkedIn</a><a href="/imprint">{e(t['foot'][1])}</a><a href="/privacy">{e(t['foot'][2])}</a></nav></div></footer>
</body>
</html>
"""


def plain(name, body):
    """Imprint, privacy and 404: legal text from _src/plain/, header and footer of the home page."""
    title, desc, main_html = body.split("\n", 2)
    robots, canon = ("noindex, follow", "") if name == "404" else ("index, follow", '<link rel="canonical" href="%s/%s">' % (BASE, name))
    og = "" if name == "404" else (
        '<meta property="og:type" content="website"><meta property="og:site_name" content="Gleipnir"><meta property="og:url" content="%s/%s"><meta property="og:title" content="%s"><meta property="og:description" content="%s">'
        '<meta property="og:image" content="%s/assets/share/en-%s.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
        % (BASE, name, e(title), e(desc), BASE, SHARE))
    langs = "".join('<a href="%s" lang="%s">%s</a>' % (PATHS[l], l, LABEL[l]) for l in ["de", "en", "cs", "sk"])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<meta name="theme-color" content="#101314">
{canon}
{og}
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body class="plain">
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap"><a class="brand" href="/" aria-label="Gleipnir home">{LOGO}Gleipnir</a><nav class="langs" aria-label="Language">{langs}</nav></div></header>
<main id="main" class="wrap prose">
{main_html.strip()}
</main>
<footer class="foot"><div class="wrap"><span>© 2026 Gleipnir e.U., Vienna</span><nav aria-label="Footer"><a href="/data/">Training data</a><a href="{LINKEDIN}" rel="noopener me">LinkedIn</a><a href="/imprint">Imprint</a><a href="/privacy">Privacy</a></nav></div></footer>
</body>
</html>
"""


def main():
    for f in sorted((PUB.parent / "_src/plain").glob("*.html")):
        (PUB / f.name).write_text(plain(f.stem, f.read_text(encoding="utf-8")), encoding="utf-8")
    for l in X:
        (PUB / l / "index.html").write_text(page(l, "/" if l == "en" else PATHS[l]), encoding="utf-8")
    if "en" in X:
        (PUB / "index.html").write_text(page("en", "/"), encoding="utf-8")
    print("new page:", ", ".join(X))


if __name__ == "__main__":
    main()
