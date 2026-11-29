"""Startseite, Leistungsspektrum, Badezimmer und die technischen Leistungsseiten."""
from kern import *

# Projektbilder (Galerie-Gruppen) – nur echte Arbeiten des Betriebs
PROJEKTE = [
    # name, titel, kategorie
    ('bad-eiche-4', 'Waschtisch und Hochschrank in Eiche', 'bad'),
    ('bad-eiche-1', 'Wanne, Waschtisch und Lichtspiegel', 'bad'),
    ('bad-glas-1', 'Dusche mit Glasabtrennung', 'bad'),
    ('fbh-1', 'Fußbodenheizung im Aufbau', 'heizung'),
    ('bad-fenster-1', 'Bad mit Wanne unter dem Fenster', 'bad'),
    ('waermepumpe', 'Luft-Wärmepumpe', 'heizung'),
    ('bad-eiche-3', 'Eichenmöbel mit Spiegelschrank', 'bad'),
    ('bad-fenster-3', 'Duschbereich mit Brausestange', 'bad'),
    ('bad-glas-3', 'Glasdusche, WC und Waschmaschinenplatz', 'bad'),
    ('estrich-2', 'Estrichflächen über der Fußbodenheizung', 'heizung'),
    ('bad-eiche-2', 'Badewanne mit Großformatfliesen', 'bad'),
    ('bad-fenster-2', 'Waschtisch und WC vor Großformatfliesen', 'bad'),
    ('fbh-2', 'Heizkreise der Fußbodenheizung', 'heizung'),
    ('bad-glas-2', 'Duschabtrennung im Detail', 'bad'),
    ('estrich-1', 'Bad im Rohbau mit neuem Estrich', 'heizung'),
    ('armaturenwand', 'Armaturenwand in der Ausstellung', 'ausstellung'),
    ('ausstellung', 'Ausstellung und Planungsplatz', 'ausstellung'),
]


def index():
    slides = [
        ('armaturenwand', 'Armaturenwand mit Duschsystemen in der Ausstellung in der Clemensstraße', 'Ausstellung in der Clemensstraße', '50% 30%'),
        ('bad-eiche-2', 'Badsanierung mit Eichenmöbeln und großformatigen Fliesen', 'Badsanierung', '50% 40%'),
        ('waermepumpe', 'Außeneinheit einer Luft-Wärmepumpe im Garten', 'Luft-Wärmepumpe', '50% 55%'),
    ]
    sl = ''.join('<div class="stage__slide%s" data-label="%s" aria-hidden="%s">%s</div>' % (
        ' is-active' if i == 0 else '', esc(lab), 'false' if i == 0 else 'true',
        img(n, alt, sizes='100vw', lazy=i > 0, pos=pos, high=i == 0)) for i, (n, alt, lab, pos) in enumerate(slides))
    dots = ''.join('<button type="button" aria-label="Bild %d: %s"%s></button>' % (i + 1, esc(s[2]), ' aria-current="true"' if i == 0 else '') for i, s in enumerate(slides))
    stage = ('<section class="stage" aria-label="Willkommen">'
             '<div class="stage__slides">%s</div>'
             '<div class="stage__inner"><div class="stage__copy" data-enter>'
             '<img class="stage__logo e" src="assets/img/logo-light.png" width="600" height="176" alt="W. Pimperl – Bad &amp; Design, Heizsysteme, Elektrotechnik">'
             '<h1 class="e">Bad, Heizung, Elektro.<br> Ein Meisterbetrieb aus Schwabing.</h1>'
             '<p class="e">W. Pimperl Bad &amp; Design plant und baut Bäder, modernisiert Heizungen und installiert Wärmepumpen, Photovoltaik und Elektrik – als Familienbetrieb seit 1996, heute geführt von Lucas Pimperl.</p>'
             '<div class="btns e">%s%s</div></div>'
             '<div class="awards" aria-label="Auszeichnungen">'
             '<a class="award" href="unternehmen.html#auszeichnungen">Meisterpreis<small>der Bayerischen Staatsregierung</small><b>2016</b></a>'
             '<a class="award" href="unternehmen.html#auszeichnungen">Inno Werker Award<small>Geschäftsfeld Elektrotechnik</small><b>2026</b></a>'
             '<a class="award" href="badezimmer.html#barrierefrei">Komfort &amp; Barrierefrei<small>GGT-zertifiziert</small><b>seit 2018</b></a>'
             '</div></div>'
             '<p class="stage__label" aria-live="off">Ausstellung in der Clemensstraße</p>'
             '<div class="stage__foot"><div class="dots">%s</div><button class="playpause" type="button"></button></div>'
             '</section>') % (sl, btn('Beratung anfragen', 'kontakt.html#anfrage', 'lime'), btn('Projekte ansehen', 'galerie.html', 'ghost'), dots)

    facts = ('<div class="facts"><div class="wrap"><ul>'
             '<li><b>1996</b><span>gegründet von Heidi und Werner Pimperl</span></li>'
             '<li><b>2017</b><span>übergeben an Lucas Pimperl</span></li>'
             '<li><b>Meisterbetrieb</b><span>Installateur- und Heizungsbau</span></li>'
             '<li><b>Clemensstraße 65</b><span>Büro und Ausstellung in Schwabing</span></li>'
             '</ul></div></div>')

    led = ''.join('<li><a href="%s">%s<h3>%s%s</h3><p>%s</p>%s</a></li>' % (
        h, ic(i, 'ic'), esc(t), '<span class="tag">mit Partnern</span>' if i == 'fliesen' else '', esc(d), ic('pfeil', 'go')) for h, t, i, d in LEISTUNGEN)
    ledger = ('<section class="sec" aria-labelledby="leist-h"><div class="wrap ledger">'
              '<div class="ledger__intro"><h2 id="leist-h">Ein Ansprechpartner für Bad, Wasser, Wärme und Strom</h2>'
              '<p class="lead">Wir planen und bauen Bäder – und kümmern uns genauso um Trinkwasser, Heizung, Gasgeräte und Elektrik. Fliesen-, Maler- oder Bodenarbeiten koordinieren wir mit bewährten Partnerbetrieben.</p>'
              '<p>Für Privatkunden, Hausverwaltungen und Gewerbekunden in München und Umgebung – vom Neubau bis zur Reparatur.</p>'
              '<p>%s</p></div><ol>%s</ol></div></section>') % (alink('Leistungsspektrum im Überblick', 'leistungen.html'), led)

    bad = ('<section class="sec--s" aria-labelledby="bad-h"><div class="wrap overlap">'
           '<div class="overlap__img">%s</div>'
           '<div class="overlap__card"><h2 id="bad-h">Bäder für Neu- und Altbau, geplant bis zur letzten Fuge</h2>'
           '<p>Ob zeitlos, barrierefrei oder fugenlos: Wir beraten persönlich, planen das Bad mit Ihnen und übernehmen den Umbau von der Vorbereitung bis zur Fertigstellung – so sauber und staubarm wie möglich.</p>'
           '<p style="margin-bottom:.4rem">Auf Wunsch koordinieren wir die weiteren Gewerke:</p>'
           '<ul class="chips"><li>Elektro</li><li>Fliesen</li><li>Maler</li><li>Bodenleger</li><li>Schreiner</li><li>Trockenbau</li></ul>'
           '<div class="btns">%s%s</div></div></div></section>') % (
        img('bad-eiche-1', 'Saniertes Bad mit Eichen-Waschtisch, beleuchtetem Spiegelschrank und Badewanne', sizes='(max-width:1100px) 100vw, 66vw'),
        btn('Badezimmer ansehen', 'badezimmer.html'), alink('Fugenlose Bäder', 'badezimmer.html#fugenlos'))

    tiles = [p for p in PROJEKTE if p[2] != 'ausstellung'][:8]
    tr = ''.join('<a href="galerie.html#%s"><figure><div class="frame">%s</div><figcaption>%s<span>%s</span></figcaption></figure></a>' % (
        c, img(n, t, sizes='(max-width:720px) 78vw, 26vw'), esc(t), 'Heizung' if c == 'heizung' else 'Bad') for n, t, c in tiles)
    projekte = ('<section class="sec dark" aria-labelledby="proj-h"><div class="track-wrap" data-track>'
                '<div class="wrap sec-head"><div><h2 id="proj-h">Projekte</h2><p class="muted" style="margin-top:1rem;max-width:34em">Die Bilder geben einen Einblick in unsere tägliche Arbeit – vom fertigen Bad bis zur Fußbodenheizung im Rohbau.</p></div>'
                '<div class="arrows"><button type="button" data-prev aria-label="Zurück blättern">%s</button><button type="button" data-next aria-label="Weiter blättern">%s</button></div></div>'
                '<div class="track">%s</div>'
                '<div class="wrap" style="margin-top:2rem">%s</div></div></section>') % (ic('zurueck'), ic('pfeil'), tr, btn('Zur Galerie', 'galerie.html', 'lime'))

    rows = ('<section class="sec" aria-label="Technik im Haus"><div class="wrap rows">'
            '<article class="row"><div class="row__img">%s</div><div class="row__text">'
            '<h2>Heizung, Wärmepumpe, Warmwasser</h2>'
            '<p>Wir bauen Wärmepumpen, Gas- und Ölheizungen, Solar- und Photovoltaikanlagen, Warmwasserspeicher und Frischwasserstationen ein – und warten und reparieren sie. Lucas Pimperl ist seit 2022 Sachkundiger für Wärmepumpensysteme nach VDI 4645.</p>'
            '<ul class="ticks"><li>Heizungs- und Warmwasserausfall beheben</li><li>Heizkörper, Ventile und Verschraubungen erneuern</li><li>Klimasysteme und Raumluftgeräte</li></ul>'
            '<div class="btns">%s</div></div></article>'
            '<article class="row row--rev"><div class="row__img">%s</div><div class="row__text">'
            '<h2>Elektrotechnik für Haus und Energie</h2>'
            '<p>Photovoltaik, Batteriespeicher, Wallbox, Smart Home und Energiemanagement – dazu klassische Elektroinstallation im Neu- und Altbau. Für diese Erweiterung um die Elektrotechnik erhielt der Betrieb im Mai 2026 den Inno Werker Award.</p>'
            '<div class="btns">%s</div></div></article>'
            '<article class="row"><div class="row__img">%s</div><div class="row__text">'
            '<h2>Sanitär, Trinkwasser und Kundendienst</h2>'
            '<p>Undichte Armatur, defekter Spülkasten, Wasserschaden: Auch kleine Reparaturen gehören zu unserem Alltag. Dazu Trinkwasserchecks, Gefährdungsanalysen, Wartungen und Entkalkungen.</p>'
            '<div class="btns">%s%s</div></div></article>'
            '</div></section>') % (
        img('waermepumpe', 'Außeneinheit einer Luft-Wärmepumpe im verschneiten Garten', sizes='(max-width:1023px) 100vw, 56vw', pos='50% 60%'),
        btn('Heizung & Energie', 'heizung-regenerative-energien.html'),
        img('award-buehne', 'Lucas Pimperl und Team bei der Verleihung des Inno Werker Award 2026 auf der Bühne', sizes='(max-width:1023px) 100vw, 56vw'),
        btn('Elektrotechnik', 'elektrotechnik.html'),
        img('bad-fenster-2', 'Waschtisch und wandhängendes WC vor großformatigen Fliesen', sizes='(max-width:1023px) 100vw, 56vw'),
        btn('Sanitär & Trinkwasser', 'sanitaer-trinkwasser.html'), alink('Gasanlagen', 'gasanlagen.html'))

    brands = ['Villeroy & Boch', 'Ideal Standard', 'Grohe', 'Hansa', 'Keuco', 'Bette', 'Geberit', 'HEWI', 'ceraflex', 'Vaillant', 'Buderus', 'Junkers Bosch', 'Wolf', 'Weishaupt', 'Watercryst']
    ausst = ('<section class="sec sec--white" aria-labelledby="ausst-h"><div class="wrap split">'
             '<div class="split__text"><h2 id="ausst-h">Ausstellung in der Clemensstraße</h2>'
             '<p class="lead" style="margin-top:1.2rem">Armaturen, Duschsysteme und Materialien unserer Fachpartner zum Ansehen und Anfassen.</p>'
             '<p>Sie sind herzlich willkommen, einen Termin zur Planung bei uns im Büro zu vereinbaren. Dort lernen Sie Produkte von Herstellern kennen, mit denen wir arbeiten:</p>'
             '<ul class="brands">%s</ul>'
             '<div class="btns">%s%s</div></div>'
             '<div class="split__img">%s</div></div></section>') % (
        ''.join('<li>%s</li>' % esc(b) for b in brands), btn('Termin vereinbaren', 'kontakt.html?anliegen=Planungstermin%20Ausstellung#anfrage'),
        alink('Marken und Partner', 'partner-marken.html'),
        img('armaturenwand', 'Wand aus Holzlamellen mit Armaturen und Duschsystemen in der Ausstellung', sizes='(max-width:1023px) 100vw, 46vw', pos='50% 35%'))

    duo = ('<section class="sec" aria-labelledby="fam-h"><div class="wrap duo duo--lift">'
           '<div class="duo__text"><h2 id="fam-h">Familienbetrieb in zweiter Generation</h2>'
           '<p>1996 legten Heidi und Werner Pimperl den Grundstein. Zum 1. Januar 2017 übernahm Lucas Pimperl – Installateur- und Heizungsbaumeister und Elektrotechniker – den Familienbetrieb.</p>'
           '<p>Er führt ihn mit dem Anspruch weiter, Bewährtes zu erhalten und neue Impulse zu setzen. Dass langjährige Mitarbeiter und Kunden diesen Weg mitgegangen sind, macht uns besonders stolz.</p>'
           '<div class="btns">%s%s</div></div>'
           '<figure><div class="frame">%s</div><figcaption>Heidi &amp; Werner Pimperl<span>Gründer 1996</span></figcaption></figure>'
           '<figure><div class="frame">%s</div><figcaption>Lucas &amp; Julia<span>Die heutige Generation</span></figcaption></figure>'
           '</div></section>') % (btn('Team kennenlernen', 'team.html'), alink('Unsere Geschichte', 'unternehmen.html'),
                                  img('gen-gruender', 'Heidi und Werner Pimperl im grünen Firmenshirt', sizes='(max-width:720px) 90vw, 30vw'),
                                  img('gen-heute', 'Lucas Pimperl und Julia im grünen Firmenshirt', sizes='(max-width:720px) 90vw, 30vw', pos='50% 30%'))

    quotes = [
        ('Haben eine komplette Kernsanierung mit der Firma Pimperl durchgeführt – Heizung, Sanitär usw. – und wir können sie zu 100% empfehlen. […] Jeder Schritt wurde mit uns abgesprochen, so dass es nie zu Überraschungen kam.', 'LBF'),
        ('Besonders positiv empfanden wir, dass nicht versucht wurde, uns etwas Neues „anzudrehen“, sondern die Reparatur der alten Armatur vorgeschlagen und durchgeführt wurde.', 'Sophie'),
        ('Termin zur Wartung der Thermen ging super schnell, sehr professionelle und freundliche Durchführung. Nebenbei auch noch zwei weitere sanitären Probleme einfach behoben.', 'Arne'),
        ('Die Firma Pimperl hat bei einem Heizungsdefekt sehr schnell geholfen. Fragen wurden sehr gut beantwortet. Absolute Weiterempfehlung.', 'Bernd'),
    ]
    faq_items = [
        ('Was kostet eine Badsanierung in München?', 'Die Kosten richten sich nach Raumgröße, Ausstattung, Materialien und dem Umfang der Arbeiten. Auch bauliche Gegebenheiten und individuelle Wünsche beeinflussen den Preis. Eine belastbare Kosteneinschätzung ist in der Regel erst nach einer Besichtigung möglich.'),
        ('Wann lohnt sich der Einbau einer Wärmepumpe?', 'Eine Wärmepumpe eignet sich besonders für gut gedämmte Gebäude oder im Rahmen einer energetischen Sanierung. Ob sie wirtschaftlich betrieben werden kann, sollte anhand der Gebäudeeigenschaften und des Wärmebedarfs geprüft werden.'),
        ('Übernehmen Sie auch kleinere Reparaturen?', 'Ja. Neben größeren Bau- und Modernisierungsprojekten übernehmen wir zum Beispiel den Austausch defekter Armaturen, Reparaturen an Heizungsanlagen oder die Behebung elektrischer Störungen.'),
        ('In welchen Stadtteilen von München sind Sie tätig?', 'Im gesamten Münchner Stadtgebiet, unter anderem in Schwabing, Bogenhausen, Sendling, Neuhausen, Nymphenburg, Laim, Moosach, Pasing, Trudering, Ramersdorf, Giesing, Haidhausen und Berg am Laim. Einsätze im Münchner Umland sind ebenfalls möglich.'),
    ]
    faq = ('<section class="sec" aria-labelledby="faq-h"><div class="wrap"><div class="faq-panel faq-grid">'
           '<div><h2 id="faq-h">Fragen &amp; Antworten</h2><p style="margin-top:1.1rem">Die häufigsten Fragen zu Badsanierung, Heizung, Elektro und Ablauf.</p><p>%s</p></div>'
           '<div class="qa">%s</div></div></div></section>') % (alink('Alle Fragen', 'faq.html'), ''.join(
               '<details><summary>%s<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>%s</p></div></details>' % (esc(q), esc(a)) for q, a in faq_items))

    body = '<main id="main">%s%s%s%s%s%s%s%s%s%s</main>' % (
        facts, ledger, bad, projekte, rows, ausst, duo, voices_slider(quotes), faq, cta_band())
    return page('index.html', 'W. Pimperl Bad & Design – Badsanierung, Heizung & Elektro in München-Schwabing',
                'Meisterbetrieb seit 1996 in München-Schwabing: Badplanung und Badsanierung, Sanitär, Heizung und Wärmepumpen, Gasanlagen, Elektrotechnik mit Photovoltaik und Wallbox.',
                body, home=True, pre=stage)


def leistungen():
    hero = ('<section class="pagehero--inset"><div class="wrap"><div class="inset">%s<div class="inset__copy" data-enter>%s'
            '<h1 class="e">Leistungsspektrum</h1><p class="e">Bad, Sanitär, Heizung, Gas, Elektro, Fliesen und Sanierung – geplant, ausgeführt und koordiniert von einem Ansprechpartner.</p></div></div></div></section>') % (
        img('ausstellung', 'Büro mit Ausstellung von Armaturen und Duschsystemen in der Clemensstraße', lazy=False, high=True, pos='50% 45%'),
        crumbs([('index.html', 'Start'), (None, 'Leistungsspektrum')]))
    merits = [
        ('Individuelle Planung und persönliche Beratung', 'Jedes Projekt ist einzigartig. Unsere regelmäßig geschulten Mitarbeiter entwickeln mit Ihnen Lösungen für Ihre Bad- oder Wohnungssanierung – von der ersten Idee bis zur detaillierten Planung.'),
        ('Ein Ansprechpartner für alle Gewerke', 'Wir übernehmen die Koordination aller beteiligten Handwerksbereiche. Das bedeutet kurze Abstimmungswege und einen festen Ansprechpartner während des gesamten Projekts.'),
        ('Erfahrung und starke Partnernetzwerke', 'Langjährige Erfahrung und die Zusammenarbeit mit bewährten Fachpartnern sorgen für abgestimmte Abläufe. Qualität, Termintreue und Fachkompetenz stehen an erster Stelle.'),
        ('Persönliche Betreuung von Anfang bis Ende', 'Unsere erfahrenen Mitarbeiter stehen Ihnen während des gesamten Projekts zur Seite, beantworten Ihre Fragen und sorgen dafür, dass Ihre Wünsche umgesetzt werden.'),
        ('Qualität, die überzeugt', 'Von der Beratung über die Planung bis zur Umsetzung alles aus einer Hand: traditionelles Handwerk mit modernen Lösungen, für Räume, die funktional, langlebig und auf Sie abgestimmt sind.'),
        ('Transparente Abläufe', 'Klare Kommunikation und sorgfältige Vorbereitung sind für uns selbstverständlich. Sie wissen jederzeit, welche Schritte geplant sind.'),
    ]
    mer = ''.join('<article><h3>%s</h3><p>%s</p></article>' % (esc(t), esc(x)) for t, x in merits)
    bilder = {'badezimmer.html': 'bad-eiche-1', 'sanitaer-trinkwasser.html': 'bad-fenster-3', 'heizung-regenerative-energien.html': 'waermepumpe',
              'gasanlagen.html': 'gastherme-vaillant', 'elektrotechnik.html': 'award-trophaeen', 'fliesenarbeiten.html': 'bad-fenster-2', 'weitere-leistungen.html': 'estrich-2'}
    punkte = {
        'badezimmer.html': ['Neu- und Altbau', 'Barrierefreie Bäder', 'Fugenlose Bäder'],
        'sanitaer-trinkwasser.html': ['Rohrleitungen und Sanitäranlagen', 'Trinkwasserchecks', 'Reparaturen und Wartung'],
        'heizung-regenerative-energien.html': ['Wärmepumpen', 'Gas- und Ölheizungen', 'Solar und Warmwasser'],
        'gasanlagen.html': ['Planung und Installation', 'Gas-Durchlauferhitzer', 'Dichtheitsprüfungen'],
        'elektrotechnik.html': ['Photovoltaik und Speicher', 'Wallbox und Smart Home', 'Elektroinstallation'],
        'fliesenarbeiten.html': ['Fliesen, Platten, Mosaik', 'Neubau und Altbau', 'Ausbesserungen'],
        'weitere-leistungen.html': ['Lüftungsanlagen', 'Komplettsanierung', 'Abbruch und Entsorgung'],
    }
    rows = ''
    for h, t, i, d in LEISTUNGEN:
        nm = bilder[h]
        pic = ('<div class="frame product" style="aspect-ratio:3/2">%s</div>' % img(nm, 'Gas-Wandtherme', sizes='300px')) if nm.startswith('gastherme') else \
              '<div class="frame">%s</div>' % img(nm, t, sizes='(max-width:720px) 90vw, 25vw')
        rows += '<a href="%s">%s<div><h2>%s</h2><p>%s</p></div><ul class="ticks">%s</ul></a>' % (
            h, pic, esc(t), esc(d), ''.join('<li>%s</li>' % esc(p) for p in punkte[h]))
    body = ('<main id="main">%s'
            '<section class="sec" aria-labelledby="vort-h"><div class="wrap"><div class="sec-head"><h2 id="vort-h">Ihre Vorteile</h2>'
            '<p class="lead">Wir verbinden traditionelles Handwerk mit modernen Lösungen – und behalten das ganze Projekt im Blick.</p></div>'
            '<div class="merits">%s</div></div></section>'
            '<section class="sec sec--white" aria-labelledby="ber-h"><div class="wrap"><h2 id="ber-h" style="margin-bottom:2.4rem">Unsere Leistungsbereiche</h2>'
            '<nav class="svc" aria-label="Leistungsbereiche">%s</nav>'
            '<p style="margin-top:2rem">%s</p></div></section>%s</main>') % (
        hero, mer, rows, alink('Partner und Marken', 'partner-marken.html'),
        cta_band('Termin zur Planung im Büro', 'Sie sind herzlich willkommen, einen Termin zur Planung bei uns im Büro zu vereinbaren – mit Ausstellung von Armaturen und Duschsystemen unserer Fachpartner.', 'ausstellung', 'Büro mit Ausstellung in der Clemensstraße'))
    return page('leistungen.html', 'Leistungsspektrum – W. Pimperl Bad & Design, München',
                'Badezimmer, Sanitär und Trinkwasser, Heizung und regenerative Energien, Gasanlagen, Elektrotechnik, Fliesenarbeiten und Sanierung aus einer Hand.', body, og_img='ausstellung')


def badezimmer():
    hero = ('<section class="pagehero--full">%s<div class="wrap" data-enter>%s'
            '<h1 class="e">Badplanung und Badsanierung in München</h1>'
            '<p class="e">Seit 1996 planen und bauen wir Bäder im Neu- und Altbau – zeitlos, hochwertig, barrierefrei oder fugenlos, ganz nach Ihren Wünschen.</p>'
            '<div class="btns e">%s%s</div></div></section>') % (
        img('bad-eiche-2', 'Saniertes Bad mit Eichen-Waschtisch, Badewanne und großformatigen Fliesen', lazy=False, high=True, pos='50% 35%'),
        crumbs([('index.html', 'Start'), ('leistungen.html', 'Leistungen'), (None, 'Badezimmer')]),
        btn('Badberatung anfragen', 'kontakt.html?anliegen=Badberatung#anfrage', 'lime'), btn('Bäder in der Galerie', 'galerie.html#bad', 'ghost'))
    grid4 = ''.join('<button type="button" data-full="%s" data-group="bad" data-caption="%s" data-alt="%s"><div class="frame" style="aspect-ratio:1/1">%s</div></button>' % (
        src(n, 1920), esc(t), esc(t), img(n, t, sizes='(max-width:1023px) 45vw, 22vw')) for n, t in [
        ('bad-eiche-3', 'Eichen-Hochschrank und Waschtisch mit beleuchtetem Spiegelschrank'), ('bad-glas-1', 'Dusche mit Glasabtrennung'),
        ('bad-fenster-1', 'Bad mit Wanne unter dem Fenster'), ('bad-glas-3', 'Glasdusche, WC und Platz für die Waschmaschine')])
    intro = ('<section class="sec" aria-labelledby="intro-h"><div class="wrap split">'
             '<div class="split__text"><h2 id="intro-h">Vom Grundriss bis zur fertigen Fuge</h2>'
             '<p class="lead" style="margin-top:1.2rem">Unser Team arbeitet mit Leidenschaft und Fachkompetenz an Bädern für Neubau, Renovierung und Sanierung.</p>'
             '<p>Wir legen großen Wert auf Qualität und Zuverlässigkeit und arbeiten mit hochwertigen Materialien und zuverlässigen Partnerunternehmen. Materialien beziehen wir bevorzugt von regionalen Anbietern. Mit präziser Planung, sorgfältiger Vorbereitung und moderner Technik laufen Renovierungen so sauber und staubarm wie möglich.</p>'
             '<p style="margin-bottom:.4rem">Auf Wunsch koordinieren wir folgende Gewerke:</p>'
             '<ul class="chips"><li>Elektro</li><li>Fliesen</li><li>Maler</li><li>Bodenleger</li><li>Schreiner</li><li>Trockenbau</li></ul></div>'
             '<div class="split__img" style="background:none;overflow:visible"><div class="pics pics--2">%s</div></div></div></section>') % grid4
    fug = ('<section class="sec dark" id="fugenlos" aria-labelledby="fug-h"><div class="wrap">'
           '<div class="bigtype"><div><h2 id="fug-h">Fugenlose Bäder</h2>'
           '<p class="lead" style="margin-top:1.2rem;color:var(--on-dark-2)">Vorgefertigte, großformatige Steinplatten statt vieler kleiner Fliesen.</p>'
           '<p>Vor Beginn messen wir Ihr Bad präzise aus und bestellen die Platten weitestgehend ohne Fugen. Die Montage geht zügig, weil die Platten direkt mit dem Untergrund verklebt werden – mit einer Lebensdauer wie bei herkömmlichen Fliesenbelägen. Dabei entsteht kaum Schmutz.</p></div>'
           '<p class="bigtype__num" aria-label="Plattenstärken 6 und 12 Millimeter">6<span>/</span>12<small>Millimeter Plattenstärke</small></p></div>'
           '<ul class="ticks ticks--2" style="margin-top:3rem;max-width:960px">'
           '<li>Werkseitig abgedichtet: Feuchtigkeit dringt kaum ins Mauerwerk</li><li>Pflegeleicht und hygienisch, ohne Kalk in den Fugen</li>'
           '<li>Viele Farben, auch für Teilrenovierungen wie den Duschbereich</li><li>Hochwertige Steinmaterialien mit ruhiger Optik</li></ul>'
           '</div></section>')
    barr = ('<section class="sec" id="barrierefrei" aria-labelledby="barr-h"><div class="wrap overlap overlap--rev">'
            '<div class="overlap__img">%s</div>'
            '<div class="overlap__card"><h2 id="barr-h">Barrierefrei und altersgerecht</h2>'
            '<p>Ein Bad, das auch in zehn Jahren noch passt: Wir setzen uns für barrierefreies und altersgerechtes Bauen ein. Lucas Pimperl und Meister Andreas Gamel sind seit 2018 GGT-zertifiziert für Komfort und Barrierefreiheit.</p>'
            '<ul class="ticks"><li>Bodengleiche Duschen und Duschabtrennungen</li><li>Planung nach Ihren Bedürfnissen</li><li>Ratgeber zum barrierefreien Bad als Download</li></ul>'
            '<div class="btns">%s%s</div></div></div></section>') % (
        img('bad-glas-2', 'Duschabtrennung aus Glas mit Duschwanne', sizes='(max-width:1100px) 100vw, 66vw', pos='50% 45%'),
        btn('Ratgeber herunterladen', 'assets/docs/ABB-Ratgeber-1.pdf'), alink('Mehr zur GGT-Schulung', 'https://akademie.gerontotechnik.de/unternehmen/schulung/kurse/13-fachbetrieb-komfort-barrierefrei', ' rel="noopener" target="_blank"'))
    steps = [
        ('Kontakt', 'Sie rufen an, schreiben uns oder kommen ins Büro. Wir besprechen Ihr Vorhaben.'),
        ('Besichtigung', 'Bei Bedarf sehen wir uns das Bad vor Ort an und messen aus.'),
        ('Angebot', 'Sie erhalten ein individuelles Angebot auf Grundlage des tatsächlichen Leistungsumfangs.'),
        ('Planung', 'Nach Auftragserteilung planen wir die Arbeiten und stimmen alle Gewerke ab.'),
        ('Umbau', 'Unsere Monteure und Partnerbetriebe führen die Arbeiten fachgerecht aus.'),
        ('Übergabe', 'Funktionsprüfung, Einweisung und Dokumentation schließen das Projekt ab.'),
    ]
    ablauf = ('<section class="sec sec--white" aria-labelledby="ab-h"><div class="wrap"><div class="sec-head"><h2 id="ab-h">So läuft ein Badprojekt ab</h2>'
              '<p>Je nach Umfang unterscheiden sich die Schritte – die Reihenfolge bleibt.</p></div><ol class="steps">%s</ol></div></section>') % ''.join(
        '<li><h3>%s</h3><p>%s</p></li>' % (esc(a), esc(b)) for a, b in steps)
    team = ('<section class="sec" aria-labelledby="fach-h"><div class="wrap"><div class="sec-head"><h2 id="fach-h">Ihre Fachleute für das Bad</h2>%s</div>%s</div></section>') % (
        alink('Ganzes Team', 'team.html'), people([
            ('Lucas Pimperl', 'Meister & Inhaber', 'Planung und Beratung, GGT-zertifiziert für Barrierefreiheit', 'p-lucas'),
            ('Andreas Gamel', 'Meister', 'Barrierefreie Badgestaltung, Duschkabinen und -abtrennungen, Neu- und Umbau', 'p-andreas'),
            ('Baran Peker', 'Monteur', 'Neu- und Umbau von Badezimmern, Kundendienst, Wartungen', 'p-baran'),
            ('Kassem Wasleti', 'Monteur', 'Neu- und Umbau von Badezimmern, Heizungsanlagen, Kundendienst', 'p-kassem')]))
    body = '<main id="main">%s%s%s%s%s%s%s</main>%s' % (hero, intro, fug, barr, ablauf, team, cta_band('Planen wir Ihr neues Bad.', 'Vereinbaren Sie einen Termin in unserem Büro mit Ausstellung oder lassen Sie uns das Bad vor Ort ansehen.', 'bad-eiche-3', 'Eichen-Hochschrank und Waschtisch mit Lichtspiegel'), lightbox())
    return page('badezimmer.html', 'Badsanierung & Badplanung in München – W. Pimperl Bad & Design',
                'Badplanung, Badsanierung und Badrenovierung in München: Neu- und Altbau, barrierefreie und fugenlose Bäder, Koordination aller Gewerke. Meisterbetrieb seit 1996.', body)


# ---------- Technische Leistungsseiten (gemeinsames Datenblatt-Layout) ----------
TECH = {
    'sanitaer-trinkwasser.html': dict(
        title='Sanitär- und Trinkwasserarbeiten', nav='Sanitär & Trinkwasser', hero='bad-fenster-3', hero_alt='Duschbereich mit Brausestange und großformatigen Wandfliesen', pos='50% 40%',
        meta='Sanitärinstallation, Trinkwassertechnik, Wasser- und Abwasserleitungen, Reparaturen, Wartung und Entkalkung in München – W. Pimperl Bad & Design.',
        intro='Neubau, Umbau, Sanierung und Reparatur aller sanitären Anlagen und Rohrleitungen – für Funktion, Hygiene und lange Lebensdauer.',
        items=[('Neubau, Umbau und Sanierung', 'Umfassende Lösungen für den Neubau, die Umgestaltung und die Sanierung sämtlicher sanitären Einrichtungen und Rohrleitungssysteme.'),
               ('Komplettbadezimmer', 'Individuelle Planung und fachgerechter Einbau von Komplettbadezimmern, passend zu Ihrem Stil und Ihren Bedürfnissen.'),
               ('Barrierefreies und altersgerechtes Bauen', 'Ein komfortables und sicheres Wohnumfeld für alle Generationen.'),
               ('Wasser-Behandlungsgeräte', 'Beratung und Montage von Geräten, die die Qualität Ihres Trinkwassers verbessern und Ihre Anlagen schützen.'),
               ('Trinkwasserchecks und Gefährdungsanalysen', 'Umfassende Trinkwasserchecks, Gefährdungsanalysen und regelmäßige Trinkwasserwartung.'),
               ('Sanitärerneuerungen und Reparaturen', 'Ob Erneuerung oder Reparatur – wir kümmern uns um alle Aspekte Ihrer sanitären Anlagen.'),
               ('Kundendienst, Wartung und Entkalkung', 'Unser Kundendienst steht für Wartungsarbeiten und Entkalkungen zur Verfügung.')],
        daily=['Defekte oder undichte Armaturen prüfen, reparieren, erneuern', 'Defekte oder gebrochene Waschbecken und Waschtische', 'Defekte oder undichte Siphons', 'Defekte oder undichte WCs', 'Spülkästen prüfen, reparieren, entkalken', 'Wasserschäden beheben', 'Zu- und Abwasserleitungen erneuern'],
        pics=[('bad-fenster-2', 'Waschtisch und wandhängendes WC mit Betätigungsplatte'), ('bad-glas-2', 'Duschabtrennung aus Glas'), ('bad-fenster-1', 'Bad mit Wanne, Waschtisch und WC')],
        people=[('Ralf Schwab', 'Monteur · seit 2000', 'Umbauten, Sanierungen, Neubau, alle Kundendienstarbeiten', 'p-ralf'), ('Baran Peker', 'Monteur · seit 2019', 'Kundendienst, Elektro- und Warmwassergeräte, Wartungen', 'p-baran'),
                ('Kassem Wasleti', 'Monteur · seit 2020', 'Kundendienst, Elektro- und Warmwassergeräte, Wartungen', 'p-kassem'), ('Yakoub Salah', 'Monteur · seit 2024', 'Neu- und Umbau, Kundendienst, Wartungen', 'p-yakoub')]),
    'heizung-regenerative-energien.html': dict(
        title='Heizung und regenerative Energien', nav='Heizung & regenerative Energien', hero='waermepumpe', hero_alt='Außeneinheit einer Luft-Wärmepumpe im Garten', pos='50% 55%',
        meta='Wärmepumpen, Gas- und Ölheizungen, Solar- und Photovoltaikanlagen, Warmwasserspeicher und Klimasysteme: Einbau, Wartung und Reparatur in München.',
        intro='Moderne Heiztechnik und erneuerbare Energie – vom Einbau der Wärmepumpe bis zur Reparatur am Heizkörperventil.',
        items=[('Wärmepumpen', 'Beratung, professioneller Einbau, regelmäßige Wartung und schnelle Reparatur – für eine effiziente und umweltfreundliche Heizlösung. Lucas Pimperl ist seit 2022 Sachkundiger für Wärmepumpensysteme nach VDI 4645.'),
               ('Gas- und Ölheizungen', 'Fachgerechter Einbau, regelmäßige Wartung und zuverlässige Reparatur für eine optimale Heizleistung.'),
               ('Solar- und Photovoltaikanlagen', 'Einbau, Wartung und Reparatur, damit Sie von nachhaltiger Energie profitieren.'),
               ('Warmwasserspeicher und Frischwasserstationen', 'Für eine zuverlässige und effiziente Warmwasserversorgung.'),
               ('Klimasysteme und Raumluftgeräte', 'Einbau, Wartung und Reparatur für ein angenehmes Raumklima.'),
               ('Fußbodenheizungen', 'Einbau von Fußbodenheizungen bei Neubau und Sanierung.')],
        daily=['Heizungsausfall beheben', 'Warmwasserausfall beheben', 'Heizungen und Heizungsanlagen entlüften', 'Heizungsventile und -verschraubungen erneuern', 'Heizkörper erneuern'],
        pics=[('fbh-1', 'Fußbodenheizung mit Heizkreisverteiler im Aufbau'), ('fbh-2', 'Heizkreise der Fußbodenheizung'), ('estrich-1', 'Bad im Rohbau mit neuem Estrich')],
        people=[('Lucas Pimperl', 'Meister & Inhaber', 'Sachkundiger für Wärmepumpensysteme nach VDI 4645', 'p-lucas'), ('Andreas Gamel', 'Meister · seit 2014', 'Heizungs- und Gasanlagen', 'p-andreas'),
                ('Ralf Schwab', 'Monteur · Solarteur', 'Sanitär- und Heizungsbau, alle Solararbeiten', 'p-ralf'), ('Kassem Wasleti', 'Monteur · seit 2020', 'Heizungsanlagen, Kundendienst, Wartungen', 'p-kassem')]),
    'gasanlagen.html': dict(
        title='Gasanlagen', nav='Gasanlagen', hero='bad-eiche-2', hero_alt='', pos='50% 40%',
        meta='Planung und Installation von Gasanlagen, Gas-Kochgeräte und Heizsysteme, Gas-Durchlauferhitzer, Instandhaltung und Dichtheitsprüfung in München.',
        intro='Fachgerecht geplant, sicher installiert und regelmäßig geprüft: Gasanlagen für Heizung, Warmwasser und Küche.',
        items=[('Planung und Installation', 'Fachgerechte Planung und Installation von Gasanlagen.'),
               ('Gas-Kochgeräte und Heizsysteme', 'Professionelle Reparatur, Wartung und Installation von Gas-Kochgeräten sowie Heizsystemen.'),
               ('Durchlauferhitzer und Warmwasserspeicher', 'Reparatur, Wartung und Entkalkung von Gas-Durchlauferhitzern und Gas-Warmwasserspeichern.'),
               ('Instandhaltung und Dichtheitsprüfung', 'Durchführung von Instandhaltungsmaßnahmen sowie Dichtheitsprüfungen an Gasanlagen.')],
        daily=None,
        pics=None,
        people=[('Andreas Gamel', 'Meister · seit 2014', 'Heizungs- und Gasanlagen', 'p-andreas'), ('Baran Peker', 'Monteur · seit 2019', 'Heizungsanlagen, Kundendienst, Wartungen', 'p-baran'),
                ('Yakoub Salah', 'Monteur · seit 2024', 'Heizungsanlagen, Kundendienst, Wartungen', 'p-yakoub'), ('Ralf Schwab', 'Monteur · seit 2000', 'Alle Kundendienstarbeiten', 'p-ralf')]),
    'elektrotechnik.html': dict(
        title='Elektrotechnik', nav='Elektrotechnik', hero='award-trophaeen', hero_alt='Trophäen des Inno Werker Award 2026', pos='50% 50%',
        meta='Photovoltaik, Batteriespeicher, Wallbox und Ladestationen, Smart Home, HEMS, intelligente Stromzähler und Elektroinstallation in München.',
        intro='Energietechnik von der Planung über die Installation bis zur Inbetriebnahme und Wartung – für Privat-, Gewerbe- und Industriekunden.',
        items=[('Photovoltaikanlagen', 'Maßgeschneiderte PV-Anlagen für Einfamilienhäuser, Mehrfamilienhäuser und Gewerbeobjekte – mit Blick auf Qualität, Ertrag und die Integration in Ihre bestehende Elektroinstallation.'),
               ('Speichersysteme', 'Batteriespeicher erhöhen Ihren Eigenverbrauch. Wir beraten bei der Auswahl und stimmen den Speicher auf Ihre PV-Anlage ab.'),
               ('Ladestationen und Wallboxen', 'Leistungsfähige Ladestationen für private und gewerbliche Anwendungen, mit Blick auf Lastmanagement und spätere Erweiterungen.'),
               ('Smart Home', 'Beleuchtung, Beschattung, Heizung und Sicherheitstechnik bequem über Smartphone, Tablet oder Sprachsteuerung steuern.'),
               ('HEMS – Home Energy Management System', 'Verbindet Photovoltaik, Speicher, Wallbox und Haushaltsverbraucher zu einem abgestimmten Gesamtsystem.'),
               ('Intelligente Stromzähler', 'Installation, Einbindung und Konfiguration der Mess- und Kommunikationstechnik – die Grundlage für Energiemanagement.')],
        daily=['Elektroinstallationen im Neu- und Altbau', 'Erweiterungen und Modernisierungen bestehender Anlagen', 'Beleuchtungs- und Schalterprogramme', 'Unterverteilungen und Zählerschränke', 'Netzwerk- und Datenverkabelung', 'Prüfungen, Wartungen und Fehlersuche', 'Umbauten und Sanierungsmaßnahmen'],
        daily_title='Allgemeine Elektroarbeiten im Gebäude',
        pics=None,
        people=[('Lucas Pimperl', 'Meister & Inhaber', 'Elektrotechniker-Handwerk seit 2025, Elektrofachkraft seit 2010', 'p-lucas'), ('Baran Peker', 'Monteur · seit 2019', 'Elektro- und Warmwassergeräte', 'p-baran'),
                ('Kassem Wasleti', 'Monteur · seit 2020', 'Elektro- und Warmwassergeräte', 'p-kassem')]),
    'fliesenarbeiten.html': dict(
        title='Fliesenarbeiten', nav='Fliesenarbeiten', hero='bad-fenster-2', hero_alt='Großformatige Wand- und Bodenfliesen im sanierten Bad', pos='50% 45%',
        meta='Fliesenarbeiten in Zusammenarbeit mit Fachpartnern: Keramikfliesen, Feinsteinzeug, Platten und Mosaike für Neubau, Altbau und Renovierung in München.',
        intro='In Zusammenarbeit mit unseren Fachpartnern – abgestimmt auf Sanitär, Abdichtung und Zeitplan Ihres Projekts.',
        items=[('Präzises Verlegen', 'Keramikfliesen, Feinsteinzeug, Platten und Mosaike.'),
               ('Neubau, Altbau, Renovierung', 'Fachgerechte Ausführung in Neubauten, Altbausanierungen sowie bei Renovierungsprojekten.'),
               ('Ausbesserungen und Reparaturen', 'Professionelle Ausbesserungsarbeiten und Reparaturen für Fliesenbeläge aller Art.'),
               ('Fugenlose Bäder', 'Großformatige Steinplatten in 6 oder 12 mm Stärke als Alternative zum klassischen Fliesenbelag.')],
        daily=None,
        pics=[('bad-eiche-2', 'Badewanne mit Großformatfliesen'), ('bad-fenster-3', 'Duschbereich mit großformatigen Wandfliesen'), ('bad-eiche-1', 'Wanne und Großformatfliesen')],
        people=None),
    'weitere-leistungen.html': dict(
        title='Weitere Leistungen', nav='Weitere Leistungen', hero='estrich-2', hero_alt='Flur im Rohbau mit neuem Estrich', pos='50% 50%',
        meta='Lüftungsanlagen, Komplettsanierung von Wohnungen und Häusern, Baubegleitung, Baureinigung, Abbruch und Entsorgung sowie Partnergewerke in München.',
        intro='Von der Wohnungslüftung bis zur Komplettsanierung: Was ein Projekt sonst noch braucht, organisieren wir mit eigenem Team und Partnerfirmen.',
        items=[('Lüftungsanlagen', 'Fachgerechte Planung und Installation von Wohnungs- und Bürolüftungsanlagen.'),
               ('Komplettsanierung', 'Umfassende Komplettsanierung und Renovierung von Wohnungen und Häusern.'),
               ('Baustaubarme Sanierung', 'Sanierung mit modernen Absauganlagen.'),
               ('Bauplanung und Baubegleitung', 'Professionelle Bauplanung und qualifizierte Baubegleitung.'),
               ('End- und Baureinigung', 'Sorgfältige Reinigung für ein sauberes, fertiges Projekt.'),
               ('Abbruch und Entsorgung', 'Effiziente Abbruch- und Entsorgungsarbeiten.'),
               ('Vermietung von Entfeuchtungsgeräten', 'Für die Kontrolle des Raumklimas, etwa nach Wasserschäden.'),
               ('Maler- und Bodenlegerarbeiten', 'In enger Zusammenarbeit mit unseren spezialisierten Partnerfirmen.', 'Partner'),
               ('Architekten und Innenarchitekten', 'Vermittlung an langjährige, erfahrene Architekten, Innenarchitekten und Innendesigner für maßgeschneiderte Raumkonzepte.', 'Partner')],
        daily=None,
        pics=[('estrich-1', 'Bad im Rohbau mit neuem Estrich'), ('fbh-1', 'Fußbodenheizung im Aufbau'), ('estrich-2', 'Flur mit neuem Estrich')],
        people=[('Dmitri Seemann', 'Bau-Assistent · seit 2018', 'Sorgt dafür, dass auf der Baustelle und bei Ihnen zuhause alles reibungslos läuft', 'p-dmitri'), ('Ralf Schwab', 'Monteur · seit 2000', 'Umbauten, Sanierungen, Neubau', 'p-ralf'),
                ('Lucas Pimperl', 'Meister & Inhaber', 'Planung und Koordination', 'p-lucas')]),
}


def tech(file):
    c = TECH[file]
    icon = [l[2] for l in LEISTUNGEN if l[0] == file][0]
    if file == 'gasanlagen.html':
        hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">%s</h1><p class="lead e">%s</p></div></section>'
                '<section aria-label="Gasgeräte"><div class="wrap"><div class="pics pics--2">'
                '<div class="product">%s</div><div class="product">%s</div></div></div></section>') % (
            crumbs([('index.html', 'Start'), ('leistungen.html', 'Leistungen'), (None, c['nav'])]), esc(c['title']), esc(c['intro']),
            img('gastherme-junkers', 'Gas-Wandtherme von Junkers', sizes='(max-width:720px) 80vw, 30vw', lazy=False),
            img('gastherme-vaillant', 'Gas-Wandtherme von Vaillant', sizes='(max-width:720px) 80vw, 30vw', lazy=False))
    else:
        hero = ('<section class="pagehero--inset"><div class="wrap"><div class="inset">%s<div class="inset__copy" data-enter>%s'
                '<h1 class="e">%s</h1><p class="e">%s</p></div></div></div></section>') % (
            img(c['hero'], c['hero_alt'], lazy=False, high=True, pos=c['pos']),
            crumbs([('index.html', 'Start'), ('leistungen.html', 'Leistungen'), (None, c['nav'])]), esc(c['title']), esc(c['intro']))
    lis = ''
    for it in c['items']:
        tag = ' <span class="tag">mit Partnern</span>' if len(it) > 2 else ''
        lis += '<li><h3>%s%s</h3><p>%s</p></li>' % (esc(it[0]), tag, esc(it[1]))
    partner_note = '<p class="muted" style="margin-top:1rem">Ausgeführt mit unseren Fachpartnern, koordiniert von uns.</p>' if file == 'fliesenarbeiten.html' else ''
    spec = ('<section class="sec" aria-labelledby="sp-h"><div class="wrap spec"><div class="spec__side">%s'
            '<h2 id="sp-h" style="margin-top:1rem">Unsere Leistungen</h2>%s'
            '<div class="minicard"><p>Fragen oder Termin?</p><a class="tel" href="%s">%s</a><p style="margin-top:.6rem">vormittags am besten erreichbar</p>%s</div></div>'
            '<ul class="spec__list">%s</ul></div></section>') % (
        ic(icon).replace('<svg', '<svg style="width:52px;height:52px;color:var(--blue)"'), partner_note, TEL_HREF, TEL,
        alink('Anfrage senden', 'kontakt.html?anliegen=%s#anfrage' % c['nav'].replace(' ', '%20').replace('&', 'und')), lis)
    daily = ''
    if c.get('daily'):
        daily = ('<section class="sec sec--stone" aria-labelledby="dy-h"><div class="wrap daily"><div><h2 id="dy-h">%s</h2>'
                 '<p style="margin-top:1rem" class="muted">%s</p></div><ul class="ticks">%s</ul></div></section>') % (
            esc(c.get('daily_title', 'Kleinarbeiten und Tagesgeschäft')),
            'Neben energietechnischen Lösungen führen wir sämtliche klassischen Elektroarbeiten im Gebäude aus.' if file == 'elektrotechnik.html' else 'Auch kleine Aufträge erledigen wir zuverlässig – für Eigentümer, Mieter und Hausverwaltungen.',
            ''.join('<li>%s</li>' % esc(x) for x in c['daily']))
    extra = ''
    if file == 'elektrotechnik.html':
        extra = ('<section class="sec sec--white" aria-labelledby="aw-h"><div class="wrap split split--rev">'
                 '<div class="split__text"><h2 id="aw-h">Ausgezeichnet für den Schritt in die Elektrotechnik</h2>'
                 '<p style="margin-top:1.1rem">Am 8. Mai 2026 hat der Betrieb den Inno Werker Award für die Geschäftsfelderweiterung im Bereich Elektrotechnik erhalten. Die Auszeichnung würdigt den Ausbau unserer Kompetenzen – Sanitär, Heizung und Strom kommen damit aus einer Hand.</p>'
                 '<div class="btns">%s</div></div><div class="split__img">%s</div></div></section>') % (
            alink('Mehr zu unserer Geschichte', 'unternehmen.html#auszeichnungen'),
            img('award-buehne', 'Verleihung des Inno Werker Award 2026 an Lucas Pimperl und Team', sizes='(max-width:1023px) 100vw, 46vw'))
    if file == 'gasanlagen.html':
        extra = ('<section class="sec sec--stone" aria-labelledby="pb-h"><div class="wrap split">'
                 '<div class="split__text"><h2 id="pb-h">Pflichtberatung vor dem Einbau einer Gasheizung</h2>'
                 '<p style="margin-top:1.1rem">Vor dem Einbau einer neuen Gasheizung ist eine Beratung vorgeschrieben. Unser Infoblatt fasst zusammen, worauf es ankommt.</p>'
                 '<div class="btns">%s%s</div></div>'
                 '<div class="split__img" style="background:none"><a class="docs" href="assets/docs/Infoblatt_zur_Pflichtberatung_.pdf" style="display:block;border-top:1px solid var(--line)">'
                 '<span style="display:grid;grid-template-columns:56px 1fr;gap:20px;align-items:center;padding:26px 0;border-bottom:1px solid var(--line)">%s<span><b style="font:400 1.3rem/1.2 var(--f-display)">Informationen vor dem Einbau einer Gasheizung</b><br><span class="muted" style="font-size:1rem">PDF · 727 KB</span></span></span></a></div>'
                 '</div></section>') % (btn('Infoblatt herunterladen', 'assets/docs/Infoblatt_zur_Pflichtberatung_.pdf'), alink('Alle Downloads', 'downloads.html'), ic('pdf', 'ic').replace('class="ic"', 'class="ic" style="width:44px;height:52px;color:var(--blue)"'))
    pics = ''
    if c.get('pics'):
        g = file.split('.')[0]
        pics = ('<section class="sec--s" aria-labelledby="pi-h"><div class="wrap"><div class="sec-head"><h2 id="pi-h">Aus unseren Projekten</h2>%s</div><div class="pics">%s</div></div></section>') % (
            alink('Zur Galerie', 'galerie.html'), ''.join('<button type="button" data-full="%s" data-group="%s" data-caption="%s" data-alt="%s"><div class="frame">%s</div></button>' % (
                src(n, 1920), g, esc(t), esc(t), img(n, t, sizes='(max-width:720px) 90vw, 30vw')) for n, t in c['pics']))
    ppl = ''
    if c.get('people'):
        ppl = '<section class="sec" aria-labelledby="pp-h"><div class="wrap"><div class="sec-head"><h2 id="pp-h">Ihre Ansprechpartner im Team</h2>%s</div>%s</div></section>' % (alink('Ganzes Team', 'team.html'), people(c['people']))
    body = '<main id="main">%s%s%s%s%s%s%s</main>%s' % (hero, spec, daily, extra, pics, ppl, other_services(file), lightbox() if pics else '')
    return page(file, '%s in München – W. Pimperl Bad & Design' % c['nav'], c['meta'], body, og_img=c['hero'] if file != 'gasanlagen.html' else 'gastherme-vaillant')
