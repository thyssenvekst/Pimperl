"""Galerie, Unternehmen, Team, Partner, Stimmen, FAQ, Jobs, Downloads, Kontakt, Rechtliches."""
from kern import *
from seiten_a import PROJEKTE


def galerie():
    hero = ('<section class="pagehero--full">%s<div class="wrap" data-enter>%s'
            '<h1 class="e">Projekte und Galerie</h1>'
            '<p class="e">Bäder, Sanitärlösungen und Heiztechnik aus München – Bilder aus unserer täglichen Arbeit.</p>'
            '<div class="btns e">%s</div></div></section>') % (
        img('bad-eiche-4', 'Waschtisch und Hochschrank in Eiche mit beleuchtetem Spiegelschrank', lazy=False, high=True, pos='50% 30%'),
        crumbs([('index.html', 'Start'), (None, 'Galerie')]), btn('Beratung anfragen', 'kontakt.html#anfrage', 'lime'))
    cats = [('alle', 'Alle'), ('bad', 'Bäder & Duschen'), ('heizung', 'Heizung & Rohbau'), ('ausstellung', 'Ausstellung')]
    filt = '<div class="filters" role="group" aria-label="Galerie filtern">%s</div><p class="sr-only" id="filter-status" aria-live="polite"></p>' % ''.join(
        '<button type="button" id="%s" data-filter="%s" aria-pressed="%s">%s</button>' % (k, k, 'true' if k == 'alle' else 'false', esc(t)) for k, t in cats)
    tiles = ''
    for i, (n, t, c) in enumerate(PROJEKTE):
        tall = portrait(n)
        cls = 'tile tile--tall' if tall else 'tile'
        if n == 'ausstellung':
            cls = 'tile tile--wide'
        if n == 'armaturenwand':
            cls = 'tile tile--tall'
        tiles += ('<button type="button" class="%s" data-cat="%s" data-full="%s" data-group="galerie" data-caption="%s" data-alt="%s">%s'
                  '<span class="tile__t"><b>%s</b><i>Bild ansehen</i></span></button>') % (
            cls, c, src(n, 1920), esc(t), esc(t), img(n, '', sizes='(max-width:1023px) 50vw, 33vw'), esc(t))
    grid = '<section class="sec" aria-labelledby="g-h"><div class="wrap"><h2 id="g-h" class="sr-only">Bilder</h2>%s<div class="masonry">%s</div></div></section>' % (filt, tiles)
    texte = [
        ('Moderne Badsanierungen mit Konzept', 'Die gezeigten Badezimmer entstanden durch sorgfältige Planung und die Koordination verschiedener Gewerke. Von der Erneuerung einzelner Bereiche bis zur kompletten Badmodernisierung übernehmen wir die technische Planung, die Sanitärarbeiten und die Abstimmung aller Arbeitsschritte.'),
        ('Heiztechnik und Energieversorgung', 'Unsere Projekte zeigen auch moderne Heizsysteme und effiziente Gebäudetechnik: Heizungsmodernisierungen, Fußbodenheizungen und Wärmelösungen, die Komfort und Energieeffizienz verbinden.'),
        ('Qualität vom Münchner Meisterbetrieb', 'Jedes Projekt wird individuell geplant und mit hohem Qualitätsanspruch umgesetzt – mit persönlichem Engagement, fachlicher Kompetenz und zuverlässiger Ausführung.'),
    ]
    tx = ('<section class="sec sec--white" aria-labelledby="gt-h"><div class="wrap"><h2 id="gt-h" style="max-width:18em;margin-bottom:2.6rem">Jedes Projekt beginnt mit einer Idee und endet mit einem fertigen Raum</h2>'
          '<div class="cols3">%s</div></div></section>') % ''.join('<div><h3>%s</h3><p>%s</p></div>' % (esc(a), esc(b)) for a, b in texte)
    body = '<main id="main">%s%s%s</main>%s%s' % (hero, grid, tx, cta_band('Ihr Projekt als nächstes?', 'Ob komplette Badsanierung, barrierefreies Bad, neue Dusche oder Heizungsmodernisierung – wir begleiten Sie von der Beratung bis zur Fertigstellung.'), lightbox())
    return page('galerie.html', 'Galerie & Projekte – Bäder und Heiztechnik aus München | W. Pimperl',
                'Einblick in Projekte von W. Pimperl Bad & Design: sanierte Bäder, Duschen, Fußbodenheizung, Wärmepumpe und die Ausstellung in der Clemensstraße.', body, og_img='bad-eiche-4')


def unternehmen():
    hero = ('<section class="pagehero--inset"><div class="wrap"><div class="inset">%s<div class="inset__copy" data-enter>%s'
            '<h1 class="e">Ein Familienbetrieb mit über 30 Jahren Geschichte</h1><p class="e">Gegründet 1996 von Heidi und Werner Pimperl, seit 2017 in zweiter Generation geführt von Lucas Pimperl.</p></div></div></div></section>') % (
        img('team-gruppe', 'Das Team von W. Pimperl Bad & Design in grünen Firmenshirts', lazy=False, high=True, pos='50% 35%'),
        crumbs([('index.html', 'Start'), (None, 'Unternehmen & Geschichte')]))
    intro = ('<section class="sec" aria-labelledby="w-h"><div class="wrap wrap--narrow prose">'
             '<h2 id="w-h" style="margin-top:0">Grüß Gott bei Ihrem Fachbetrieb in München</h2>'
             '<p class="lead" style="margin-top:1.2rem">Wir sind ein Fachbetrieb für Sanitär-, Gas- und Wasserinstallationen sowie Elektro- und Fliesenarbeiten in München und Umgebung.</p>'
             '<p>Die Wurzeln reichen bis 1996 zurück, als Werner Pimperl den Grundstein für einen Betrieb legte, der für Qualität, Zuverlässigkeit und Kundennähe steht. Seitdem begleiten wir Kunden bei Neubauten, Modernisierungen, Sanierungen und individuellen Projekten.</p>'
             '<p>Unser Team aus ausgebildeten Anlagenmechanikern für Sanitär-, Heizungs- und Klimatechnik arbeitet mit erfahrenen Partnern zusammen, etwa aus den Bereichen Elektro-, Maurer-, Bodenleger- und Fliesenarbeiten. Fachliche Kompetenz, handwerkliche Präzision und Serviceorientierung sind seit jeher die Grundlage.</p>'
             '<p>Besonders stolz sind wir darauf, dass uns langjährige Mitarbeiterinnen und Mitarbeiter sowie treue Kunden auch nach dem Generationenwechsel ihr Vertrauen geschenkt haben. Das ist für uns Ansporn und Verpflichtung zugleich.</p></div></section>')
    tl = [
        ('1996', 'Gründung', 'Heidi und Werner Pimperl gründen die Firma Werner Pimperl.'),
        ('2000', 'Ralf Schwab kommt ins Team', 'Seit über 25 Jahren ist er als Monteur dabei – eine unverzichtbare Stütze des Betriebs.'),
        ('2016', 'Meisterprüfung und Meisterpreis', 'Lucas Pimperl schließt sein Meisterstudium zum Installateur- und Heizungsbaumeister ab und erhält den Meisterpreis der Bayerischen Staatsregierung.'),
        ('2017', 'Übergabe an die nächste Generation', 'Zum 1. Januar 2017 übernimmt Lucas Pimperl den Familienbetrieb. Heidi Pimperl leitet seitdem das Büro.'),
        ('2018', 'Komfort und Barrierefreiheit', 'GGT-Zertifizierung Barrierefrei. Lucas Pimperl wird freier Dozent an der SHK-Innung München.'),
        ('2022', 'Wärmepumpen', 'Lucas Pimperl ist Sachkundiger für Wärmepumpensysteme nach VDI 4645.'),
        ('2024', 'SHK-Netzwerk München', 'Lucas Pimperl gründet das SHK-Netzwerk München.'),
        ('2025', 'Elektrotechnik und Abschied', 'Der Betrieb erweitert sich um das Elektrotechniker-Handwerk. Im selben Jahr nehmen wir Abschied von Firmengründer Werner Pimperl.'),
        ('2026', 'Auszeichnungen', 'Inno Werker Award für die Geschäftsfelderweiterung Elektrotechnik am 8. Mai 2026 und eine Ehrenurkunde zum 30-jährigen Bestehen.'),
    ]
    timeline = ('<section class="sec sec--white" aria-labelledby="tl-h"><div class="wrap"><div class="sec-head"><h2 id="tl-h">Unsere Geschichte</h2>'
                '<p>Stillstand war für uns nie eine Option – wir investieren laufend in Weiterbildung, moderne Lösungen und neue Leistungsbereiche.</p></div>'
                '<ol class="timeline">%s</ol></div></section>') % ''.join(
        '<li><span class="y">%s</span><div><h3>%s</h3><p>%s</p></div></li>' % (y, esc(h), esc(t)) for y, h, t in tl)
    awards = ('<section class="sec dark" id="auszeichnungen" aria-labelledby="aw-h"><div class="wrap">'
              '<div class="sec-head"><h2 id="aw-h">Auszeichnungen</h2><p class="muted">Anerkennung für Handwerk, Weiterbildung und Mut zu neuen Wegen.</p></div>'
              '<div class="awards-lg">'
              '<div class="award">Meisterpreis<small>der Bayerischen Staatsregierung für Lucas Pimperl</small><b>2016</b></div>'
              '<div class="award">Inno Werker Award<small>für die Kompetenz- und Geschäftsfelderweiterung im Bereich Elektrotechnik</small><b>2026</b></div>'
              '<div class="award">Ehrenurkunde<small>zum 30-jährigen Bestehen des Betriebs</small><b>2026</b></div>'
              '</div>'
              '<div class="row" style="margin-top:clamp(56px,7vw,96px)"><div class="row__img">%s</div><div class="row__text">'
              '<h3 style="font-size:clamp(1.6rem,2.4vw,2.2rem);font-weight:300">Inno Werker Award 2026</h3>'
              '<p>Mit großer Freude und Stolz haben wir am 8. Mai 2026 den Inno Werker Award für die Geschäftsfelderweiterung im Bereich Elektrotechnik entgegengenommen. Die Auszeichnung bestätigt unseren Anspruch, uns kontinuierlich weiterzuentwickeln und neue Wege zu gehen.</p>'
              '</div></div>'
              '<div class="row row--rev" style="margin-top:clamp(56px,7vw,96px)"><div class="row__img" style="background:#fff;display:grid;place-items:center">%s</div><div class="row__text">'
              '<h3 style="font-size:clamp(1.6rem,2.4vw,2.2rem);font-weight:300">Seit mehr als 30 Jahren</h3>'
              '<p>Seit mehr als 30 Jahren steht unser Unternehmen für Erfahrung, Qualität und Verlässlichkeit. Dieser Erfolg ist das Ergebnis von Engagement, Vertrauen und der langjährigen Zusammenarbeit mit Kunden, Partnern und Mitarbeitenden.</p>'
              '</div></div></div></section>') % (
        img('award-trophaeen', 'Trophäen des Inno Werker Award', sizes='(max-width:1023px) 100vw, 56vw'),
        img('ehrenurkunde', 'Ehrenurkunde zum 30-jährigen Bestehen der Firma Werner Pimperl Bad & Design e.K.', sizes='(max-width:1023px) 100vw, 56vw').replace('<img ', '<img style="width:auto;height:auto;max-height:100%;object-fit:contain" '))
    tobi = ('<section class="sec" aria-labelledby="tv-h"><div class="wrap split">'
            '<div class="split__text"><h2 id="tv-h">Ab ins Fernsehen: Checker Tobi war bei uns</h2>'
            '<p style="margin-top:1.1rem">Ein Blick hinter die Kulissen der Haustechnik: Gemeinsam mit Checker Tobi haben wir den Weg des Wassers verfolgt und Spülkasten und WC genauer unter die Lupe genommen – verständlich, anschaulich und mit viel Praxiswissen.</p>'
            '<p>Es hat uns große Freude bereitet, Technik für Groß und Klein erlebbar zu machen.</p>'
            '<div class="btns">%s</div></div>'
            '<div class="split__img" style="background:none;overflow:visible"><div class="pics pics--2">'
            '<button type="button" data-full="%s" data-group="tobi" data-caption="Dreharbeiten mit Checker Tobi" data-alt="Dreharbeiten mit Checker Tobi im Bad"><div class="frame">%s</div></button>'
            '<button type="button" data-full="%s" data-group="tobi" data-caption="Beim Dreh mit Checker Tobi" data-alt="Zwei Männer beim Dreh mit Checker Tobi im Lager"><div class="frame">%s</div></button>'
            '</div></div></div></section>') % (
        alink('Zum Klo-Check bei KiKA', 'https://www.kika.de/checker-welt/checker-reportagen/checker-tobi/videos/der-klo-check-110', ' rel="noopener" target="_blank"'),
        src('tobi-3', 1200), img('tobi-3', 'Dreharbeiten mit Checker Tobi im Bad', sizes='(max-width:1023px) 45vw, 22vw'),
        src('tobi-2', 1200), img('tobi-2', 'Zwei Männer beim Dreh mit Checker Tobi im Lager', sizes='(max-width:1023px) 45vw, 22vw'))
    ralf = ('<section class="sec sec--stone" aria-labelledby="ra-h"><div class="wrap split split--rev">'
            '<div class="split__text"><h2 id="ra-h">Seit 2000: über 25 Jahre Ralf &amp; Fa. Pimperl</h2>'
            '<p style="margin-top:1.1rem">Ralf Schwab ist seit über 25 Jahren mit vollem Einsatz, enormem Fachwissen und großer Leidenschaft für unsere Firma tätig. Mit seiner Erfahrung, seiner lösungsorientierten Arbeitsweise und seiner Einsatzbereitschaft ist er eine unverzichtbare Stütze des Unternehmens.</p>'
            '<p>Auf ihn ist jederzeit Verlass – er ist nicht nur ein wertvoller Teil unseres Teams, sondern schlichtweg unersetzlich.</p></div>'
            '<div class="split__img">%s</div></div></section>') % img('ralf-25', 'Lucas Pimperl und Ralf Schwab mit Urkunde', sizes='(max-width:1023px) 100vw, 46vw', pos='50% 30%')
    mem = ('<section class="sec" aria-labelledby="mem-h"><div class="wrap wrap--narrow"><div class="memoriam"><div class="frame">%s</div><div>'
           '<h2 id="mem-h" style="font-size:clamp(1.5rem,2.2vw,1.9rem)">In Erinnerung an Werner Pimperl</h2>'
           '<p style="margin-top:.8rem">Werner gründete 1996 die Firma und legte damit den Grundstein für alles, was unser Unternehmen heute ausmacht. Auch nach der Übergabe 2017 stand er uns mit Erfahrung, Rat und Tat zur Seite. 2025 nahmen wir Abschied von ihm.</p>'
           '<blockquote>Vielen Dank für alles – du wirst immer die Wurzel unserer Geschichte sein!</blockquote></div></div></div></section>') % img('p-werner', 'Porträt Werner Pimperl', sizes='200px')
    body = '<main id="main">%s%s%s%s%s%s%s</main>%s%s' % (hero, intro, timeline, awards, tobi, ralf, mem, cta_band(), lightbox())
    return page('unternehmen.html', 'Unternehmen & Geschichte – W. Pimperl Bad & Design seit 1996',
                'Familienbetrieb seit 1996 in München: Gründung durch Heidi und Werner Pimperl, Übergabe 2017 an Lucas Pimperl, Meisterpreis, Inno Werker Award 2026.', body, og_img='team-gruppe')


TEAM_BUERO = [
    ('Heidi Pimperl', 'Bürochefin & Mitgründerin', 'Miteigentümerin 1996–2017, Bürochefin seit 2017. Zahlungsverkehr, Büroorganisation, Personalwesen', 'p-heidi'),
    ('Julia Korber', 'Bürokraft · seit 2018', 'Angebote und Rechnungen, Bestellungen, Terminplanung, Personalwesen, IT-Pflege, betriebliche Ersthelferin', 'p-julia'),
    ('Nadine Bentlage', 'Bürokraft · seit 2026', 'Angebote und Rechnungen, Bestellungen, Terminplanung und -koordination', None),
]
TEAM_MONTAGE = [
    ('Andreas Gamel', 'Meister · seit 2014', 'Barrierefreie Badgestaltung, Duschkabinen, Neu- und Umbau von Bädern, Heizungs- und Gasanlagen. Zusatzausbildung als Glaser.', 'p-andreas'),
    ('Ralf Schwab', 'Monteur · seit 2000', 'Umbauten, Sanierungen, Neubau, Sanitär- und Heizungsbau, Kundendienst, alle Solararbeiten. Solarteur seit 2012.', 'p-ralf'),
    ('Baran Peker', 'Monteur · seit 2019', 'Neu- und Umbau von Badezimmern, Heizungsanlagen, Kundendienst, Elektro- und Warmwassergeräte, Wartungen', 'p-baran'),
    ('Kassem Wasleti', 'Monteur · seit 2020', 'Neu- und Umbau von Badezimmern, Heizungsanlagen, Kundendienst, Elektro- und Warmwassergeräte, Wartungen', 'p-kassem'),
    ('Yakoub Salah', 'Monteur · seit 2024', 'Neu- und Umbau von Badezimmern, Heizungsanlagen, Kundendienst, Wartungen', 'p-yakoub'),
    ('Dmitri Seemann', 'Bau-Assistent · seit 2018', 'Hilft jeden Tag, dass auf der Baustelle und bei Ihnen zuhause alles reibungslos läuft. Zusatzausbildung als Holztechniker.', 'p-dmitri'),
]
TEAM_AZUBI = [
    ('Max Hoppen', 'Auszubildender · seit 2024', 'Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik', 'p-max'),
    ('Timo Kalff', 'Auszubildender · seit 2026', 'Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik', 'p-timo'),
    ('Lukas Wendlandt', 'Auszubildender · seit 2026', 'Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik', 'p-lukas'),
]


def team():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Unser Team</h1>'
            '<p class="lead e">Meister, Monteure, Büro und Auszubildende – die Menschen, die bei Ihnen Bäder bauen, Heizungen warten und Leitungen legen.</p></div></section>'
            '<div class="wrap"><div style="overflow:hidden;background:#fff">%s</div></div>') % (
        crumbs([('index.html', 'Start'), ('unternehmen.html', 'Betrieb'), (None, 'Team')]),
        img('team-breit', 'Das Team von W. Pimperl Bad & Design in grünen Firmenshirts', lazy=False, high=True))
    cv = [('2007–2010', 'Ausbildung zum Anlagenmechaniker für Sanitär-, Heizungs- und Klimatechnik'), ('seit 2010', 'Elektrofachkraft für festgelegte Tätigkeiten'),
          ('2013–2016', 'Meisterstudium zum Installateur- und Heizungsbaumeister'), ('2016', 'Meisterpreis der Bayerischen Staatsregierung'), ('seit 2016', 'Premiuminstallateur'),
          ('seit 2017', 'Firmeninhaber (1. Januar 2017)'), ('seit 2018', 'GGT-Zertifizierung Barrierefrei'), ('seit 2018', 'Freier Dozent an der SHK-Innung München'),
          ('seit 2020', 'Mitglied im Meisterprüfungsausschuss III für das Installateur- und Heizungsbauerhandwerk'), ('seit 2021', 'Mitglied im Gesellenprüfungsausschuss'),
          ('seit 2022', 'Sachkundiger für Wärmepumpensysteme nach VDI 4645'), ('2023', 'Ehrung des Bayerischen Staatsministeriums als verdienter Ausbilder'),
          ('2024', 'Gründer des SHK-Netzwerk München'), ('seit 2025', 'Elektrotechniker-Handwerk'), ('2026', 'Inno Werker Award für Kompetenz- und Geschäftsfelderweiterung'),
          ('seit 2026', 'Mitglied der Landesfachkommission Installateur/Heizung im FV SHK Bayern')]
    lucas = ('<section class="sec" aria-labelledby="lp-h"><div class="wrap lead-person"><div class="frame">%s</div><div>'
             '<h2 id="lp-h">Lucas Pimperl</h2><p class="caps muted" style="margin-top:.8rem">Meister &amp; Inhaber</p>'
             '<p class="lead" style="margin-top:1.2rem">Installateur- und Heizungsbaumeister und Elektrotechniker. Er führt den Familienbetrieb seit 2017 – als Sohn von Heidi und Werner Pimperl und Vater zweier Kinder.</p>'
             '<ol class="cv">%s</ol></div></div></section>') % (
        img('p-lucas', 'Porträt Lucas Pimperl', sizes='(max-width:1023px) 90vw, 40vw'), ''.join('<li><span class="y">%s</span><span>%s</span></li>' % (esc(y), esc(t)) for y, t in cv))
    groups = ('<section class="sec sec--white" aria-labelledby="bu-h"><div class="wrap"><h2 id="bu-h" style="margin-bottom:2.4rem">Büro</h2>%s</div></section>'
              '<section class="sec" aria-labelledby="mo-h"><div class="wrap"><h2 id="mo-h" style="margin-bottom:2.4rem">Meister und Montage</h2>%s</div></section>'
              '<section class="sec sec--white" aria-labelledby="az-h"><div class="wrap"><div class="sec-head"><h2 id="az-h">Auszubildende</h2>%s</div>%s</div></section>') % (
        people(TEAM_BUERO), people(TEAM_MONTAGE), alink('Ausbildung bei uns', 'jobs.html'), people(TEAM_AZUBI))
    langs = ('<section class="sec dark" aria-labelledby="la-h"><div class="wrap"><h2 id="la-h" class="sr-only">Sprachen</h2>'
             '<p class="langs">Wir sprechen <b>Deutsch</b>, <b>Englisch</b>, <b>Türkisch</b>, <b>Russisch</b>, <b>Französisch</b>, <b>Arabisch</b> – und natürlich <b>Bayrisch</b>.</p></div></section>')
    life = [('leben-1', 'Das Team bei einem Ausflug', 'm m--w m--t'), ('leben-3', 'Zwei Monteure mit Staubschutz nach Abbrucharbeiten', 'm'), ('leben-2', 'Teamschulung im Seminarraum', 'm'),
            ('leben-6', 'Gruppenfoto beim Betriebsausflug', 'm m--w'), ('leben-7', 'Drei Kollegen unterwegs', 'm'), ('leben-4', 'Arbeit auf dem Dach', 'm m--t'), ('leben-8', 'Monteur auf dem Weg zur Baustelle', 'm m--t'), ('leben-5', 'Gemeinsames Essen im Freien', 'm m--w'), ('leben-9', 'Ein Kollege mit Katze auf der Schulter', 'm')]
    mosaic = ('<section class="sec" aria-labelledby="fr-h"><div class="wrap"><div class="sec-head"><h2 id="fr-h">Das Schönste an unserem Job: wenn aus Kollegen Freunde werden</h2>%s</div>'
              '<div class="mosaic">%s</div></div></section>') % (alink('Jobs bei Pimperl', 'jobs.html'), ''.join('<div class="%s">%s</div>' % (c, img(n, a, sizes='(max-width:1023px) 50vw, 25vw')) for n, a, c in life))
    mem = ('<section class="sec--s" aria-label="Firmengründer"><div class="wrap wrap--narrow"><div class="memoriam"><div class="frame">%s</div><div>'
           '<h2 style="font-size:clamp(1.4rem,2vw,1.8rem)">Werner Pimperl, Meister und Firmengründer</h2>'
           '<p style="margin-top:.8rem">Werner gründete 1996 die Firma und legte damit den Grundstein für unser Unternehmen. Nach der Übergabe 2017 an seinen Sohn Lucas stand er uns weiter mit Erfahrung, Rat und tatkräftiger Unterstützung zur Seite. 2025 nahmen wir Abschied von unserem geschätzten ehemaligen Chef.</p>'
           '<blockquote>Ruhestand: Wo d´ Oawat nur no a Erinnerung is’ und da Spaß beginnt!</blockquote></div></div></div></section>') % img('p-werner', 'Porträt Werner Pimperl', sizes='200px')
    body = '<main id="main">%s%s%s%s%s%s</main>%s' % (hero, lucas, groups, langs, mosaic, mem, cta_band())
    return page('team.html', 'Team – W. Pimperl Bad & Design, München-Schwabing',
                'Lernen Sie das Team von W. Pimperl Bad & Design kennen: Inhaber Lucas Pimperl, Meister, Monteure, Büro und Auszubildende.', body, og_img='team-breit')


def partner():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Partner und Marken</h1>'
            '<p class="lead e">Wir arbeiten mit Herstellern, deren Produkte wir kennen und warten können – und mit Partnerbetrieben, auf die wir uns seit Jahren verlassen.</p></div></section>') % crumbs([('index.html', 'Start'), ('leistungen.html', 'Leistungen'), (None, 'Partner & Marken')])
    bad = [('m-villeroy-boch', 'Villeroy & Boch'), ('m-ideal-standard', 'Ideal Standard'), ('m-grohe', 'Grohe'), ('m-hansa', 'Hansa'), ('m-keuco', 'Keuco'), ('m-bette', 'Bette'),
           ('m-geberit', 'Geberit'), ('m-hewi', 'HEWI'), ('m-ceraflex', 'ceraflex'), ('m-watercryst', 'Watercryst')]
    heiz = [('m-vaillant', 'Vaillant'), ('m-buderus', 'Buderus'), ('m-junkers-bosch', 'Junkers Bosch'), ('m-wolf', 'Wolf'), ('m-weishaupt', 'Weishaupt')]
    def grid(lst):
        return '<ul class="logo-grid">%s</ul>' % ''.join('<li>%s</li>' % img(n, 'Logo ' + t, sizes='180px') for n, t in lst)
    marken = ('<section class="sec sec--white" aria-labelledby="mk-h"><div class="wrap"><div class="sec-head"><h2 id="mk-h">Marken in Bad und Sanitär</h2>'
              '<p>Viele davon zeigen wir in unserer Ausstellung in der Clemensstraße.</p></div>%s'
              '<h2 style="margin:clamp(56px,7vw,96px) 0 2.4rem">Marken in der Heiztechnik</h2>%s</div></section>') % (grid(bad), grid(heiz))
    ps = [('pa-elements', 'Elements, Dachau', 'Badezimmer sowie zahlreiche Arten an Heizkörpern', 'Seit 2021 Partner-Badstudio und Ansprechpartner rund um das komplette Badezimmer.', 'seit 2021'),
          ('pa-guel-koc', 'Gül Koc GmbH', 'Interior Design, Construction Services', 'Zuverlässiger Partner für Planung und Baubegleitung von Geschäftseinheiten, Gastrobetrieben und Wohnungsbau.', 'seit 2012'),
          ('pa-stein', 'Firma Stein', 'Großküchen, Edelstahlverarbeitung, Gastro-Lüftungsanlagen', 'Gemeinsam realisieren wir Projekte wie Großküchen und Produktionsküchen.', ''),
          ('pa-alma', 'ALMA Malerbetrieb', 'Maler- und Lackierarbeiten, Fassadensanierung, Innenausbau, Modernisierungen', 'Ansprechpartner für alle Maler- und Lackierarbeiten, Innenausbau und Modernisierungen.', 'seit 2016')]
    plist = ''.join('<article class="partner"><div class="lg">%s</div><div><h3>%s</h3><p class="caps muted" style="margin-top:.4rem">%s</p><p>%s</p></div><span class="since">%s</span></article>' % (
        img(n, 'Logo ' + name, sizes='160px'), esc(name), esc(sub), esc(t), esc(s)) for n, name, sub, t, s in ps)
    pa = ('<section class="sec" aria-labelledby="pa-h"><div class="wrap"><div class="sec-head"><h2 id="pa-h">Unsere Partnerbetriebe</h2>%s</div><div class="partners">%s</div></div></section>') % (
        alink('Partner-Ausstellungen (PDF)', 'assets/docs/Ausstellungen.pdf'), plist)
    body = '<main id="main">%s%s%s</main>%s' % (hero, marken, pa, cta_band('Produkte ansehen, bevor Sie entscheiden.', 'Vereinbaren Sie einen Termin in unserer Ausstellung – oder lassen Sie sich die passenden Partner-Ausstellungen empfehlen.', 'armaturenwand', 'Armaturenwand mit Duschsystemen in der Ausstellung'))
    return page('partner-marken.html', 'Partner & Marken – W. Pimperl Bad & Design',
                'Hersteller für Bad, Sanitär und Heizung wie Villeroy & Boch, Grohe, Keuco, Geberit, Vaillant und Buderus sowie die Partnerbetriebe von W. Pimperl.', body, og_img='armaturenwand')


STIMMEN = [
    ('Haben eine komplette Kernsanierung mit der Firma Pimperl durchgeführt - Heizung, Sanitär usw. - und wir können sie zu 100% empfehlen. Wahnsinnig kompetent und zuverlässig, dazu noch alle absolut freundlich. Jeder Schritt wurde mit uns abgesprochen, so dass es nie zu Überraschungen kam, es wurde auf jeden Wunsch eingegangen und es wurden wirklich individuelle Lösungen für jede Herausforderung bei der Sanierung gefunden. Mit keinem anderen Gewerk lief es so reibungslos und nebenbei haben wir uns noch total wohl gefühlt!', 'LBF', True),
    ('Termin zur Wartung der Thermen ging super schnell, sehr professionelle und freundliche Durchführung. Nebenbei auch noch zwei weitere sanitären Probleme einfach behoben. Alles top und und sehr weiterzuempfehlen!', 'Arne', True),
    ('Klasse Mitarbeiter! Alle sehr freundlich und zuverlässig, tolle Ausführung 1A!', 'Henrike', True),
    ('Wir sind mit der Firma W. Pimperl Bad & Design e.K. rundum zufrieden. Von der Beratung bis zur Umsetzung lief alles reibungslos und sehr professionell. Auf unsere Wünsche wurde jederzeit eingegangen, Termine wurden eingehalten und die Ausführung war hochwertig und sauber. Das Ergebnis hat unsere Erwartungen übertroffen – ein zuverlässiger Handwerksbetrieb, den wir gerne weiterempfehlen.', 'Marc', True),
    ('Absolut Vorbildlicher Betrieb, schnelle Umsetzung, korrekte Rechnungsstellung, sehr nette Mitarbeiter, wirklich von Anfang bis Ende Schnell, Effizient, Fair, der Handwerksbetrieb unserer Wahl!', 'Fam. S.', True),
    ('Die Firma Pimperl hat bei einem Heizungsdefekt sehr schnell geholfen. Fragen wurden sehr gut beantwortet. Absolute Weiterempfehlung.', 'Bernd', True),
    ('Ich bin sehr zufrieden mit dem schnellen und professionellen Service dieser Sanitärfirma. Das Problem mit dem WC wurde rasch behoben, und der Mitarbeiter hat mir ausführlich erklärt, worin der Fehler lag. Sehr zuverlässig, faire Preise und hervorragende Arbeit. Kann ich nur weiterempfehlen!', 'Cristina', True),
    ('Ich habe mich per E-Mail mit meiner Anfrage an Pimperl gewandt und nach nur einer Stunde einen Rückruf erhalten. Termin war schnell ausgemacht und am Tag des Service verlief auch alles super. Pünktlich, netter Kontakt und einwandfreie Montage.', 'Antonia', True),
    ('Ich kann die Fa. Pimperl absolut weiterempfehlen. Nach einer schnellen, freundlichen und unkomplizierten Kommunikation kam der Installateur pünktlich und hat innerhalb kürzester Zeit alles erledigt. Besonders positiv empfanden wir, dass nicht versucht wurde, uns etwas Neues „anzudrehen“, sondern die Reparatur der alten Armatur vorgeschlagen und durchgeführt wurde. Fünf Sterne für Firma Pimperl', 'Sophie', True),
    ('Die Mitarbeiter der Firma kamen pünktlich zum vereinbarten Termin und konnten ein komplexes Problem an unserer Vaillant Heizung kompetent lösen. Großes Lob!! und Vielen Dank', 'Josef', True),
    ('Ich kann die Fa. Pimperl absolut weiterempfehlen. Die Kommunikation war schnell, freundlich und unkompliziert. Der Installateur war pünktlich und hat innerhalb kürzester Zeit alles erledigt. Vielen Dank nochmals für die Unterstützung und die tolle Leistung!', 'C. Domingo Sanmartin', False),
]


def kundenstimmen():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Das sagen unsere Kunden</h1>'
            '<p class="lead e">Ein kleiner Auszug aus den Rückmeldungen unserer Kundinnen und Kunden – von der Kernsanierung bis zur reparierten Armatur.</p></div></section>') % crumbs([('index.html', 'Start'), ('unternehmen.html', 'Betrieb'), (None, 'Kundenstimmen')])
    first = STIMMEN[0]
    feat = ('<section class="sec dark" aria-label="Hervorgehobene Kundenstimme"><div class="wrap feature-quote"><figure style="margin:0">%s<blockquote><p style="margin:0">%s</p></blockquote>'
            '<figcaption class="caps" style="margin-top:1.6rem;color:var(--on-dark-2)">%s · Kernsanierung mit Heizung und Sanitär</figcaption></figure>'
            '<div class="row__img" style="aspect-ratio:4/5">%s</div></div></section>') % (stars(), esc(first[0]), esc(first[1]), img('bad-eiche-3', 'Saniertes Bad mit Eichenmöbeln', sizes='(max-width:1023px) 90vw, 30vw'))
    wall = ''.join('<figure><blockquote><p style="margin:0">%s</p></blockquote><figcaption><span>%s</span>%s</figcaption></figure>' % (
        esc(q), esc(n), stars() if s else '') for q, n, s in STIMMEN[1:])
    body = ('<main id="main">%s%s<section class="sec" aria-labelledby="w-h"><div class="wrap"><h2 id="w-h" style="margin-bottom:2.4rem">Weitere Stimmen</h2><div class="wall">%s</div>'
            '<p class="muted" style="margin-top:2rem;font-size:1rem">Die Texte stammen aus Rückmeldungen unserer Kunden; offensichtliche Tippfehler wurden korrigiert, Namen wie von den Verfassern angegeben.</p></div></section></main>%s') % (
        hero, feat, wall, cta_band('Werden Sie unsere nächste Stimme.', None))
    return page('kundenstimmen.html', 'Kundenstimmen – W. Pimperl Bad & Design, München',
                'Was Kundinnen und Kunden über W. Pimperl Bad & Design sagen: Kernsanierung, Heizungsreparatur, Wartung und Kundendienst in München.', body, og_img='bad-eiche-3')


FAQ = [
    ('Unternehmen', [
        ('Wer sind Sie und was macht Ihr Unternehmen?', 'Wir sind ein familiengeführter Handwerksbetrieb mit Sitz in München und bieten Leistungen in den Bereichen Sanitär, Heizung, Lüftung und Elektrotechnik an. Zu unseren Kunden zählen private Hauseigentümer, Wohnungseigentümer, Vermieter, Hausverwaltungen sowie Gewerbebetriebe. Unser Leistungsspektrum umfasst Neuinstallationen, Modernisierungen, Wartungen, Reparaturen und technische Instandsetzungen.'),
        ('Arbeiten Sie auch für Hausverwaltungen und Gewerbekunden?', 'Ja. Neben privaten Auftraggebern gehören auch Hausverwaltungen, Wohnungseigentümergemeinschaften, Vermieter und Gewerbebetriebe zum Kundenkreis. Typische Leistungen sind Wartungen, Reparaturen, Modernisierungen und technische Instandhaltungsmaßnahmen.'),
        ('In welchen Stadtteilen von München sind Sie tätig?', 'Die Arbeiten werden im gesamten Münchner Stadtgebiet durchgeführt, unter anderem in Schwabing, Bogenhausen, Sendling, Neuhausen, Nymphenburg, Laim, Moosach, Pasing, Trudering, Ramersdorf, Giesing, Haidhausen und Berg am Laim. Einsätze im Münchner Umland sind ebenfalls möglich.'),
        ('Welche Vorteile bietet ein regionaler Handwerksbetrieb?', 'Ein regional ansässiger Fachbetrieb kennt die örtlichen Gegebenheiten, Bauweisen und technischen Anforderungen. Kurze Anfahrtswege können Terminabsprachen erleichtern und ermöglichen häufig eine schnellere Durchführung von Wartungs- oder Reparaturarbeiten.'),
    ]),
    ('Bad und Sanitär', [
        ('Welche Leistungen umfasst eine Sanitärinstallation?', 'Eine Sanitärinstallation beinhaltet alle Arbeiten rund um die Trinkwasser- und Abwassertechnik eines Gebäudes. Dazu gehören die Installation und Erneuerung von Wasserleitungen, Abwasserleitungen, Armaturen, Waschbecken, Duschen, Badewannen und WC-Anlagen. Auch barrierefreie Badlösungen, Rohrsanierungen sowie die Behebung von Leckagen und Wasserschäden gehören dazu.'),
        ('Was gehört zu einer Badsanierung?', 'Eine Badsanierung umfasst die Modernisierung oder den vollständigen Umbau eines Badezimmers. Je nach Umfang werden Sanitärinstallationen, Fliesenarbeiten, Elektroinstallationen, Heizkörper oder Fußbodenheizungen erneuert. Ziel ist es, Funktionalität, Komfort, Energieeffizienz und Gestaltung an die aktuellen Anforderungen anzupassen.'),
        ('Was kostet eine Badsanierung in München?', 'Die Kosten richten sich nach der Raumgröße, der Ausstattung, den verwendeten Materialien sowie dem Umfang der notwendigen Arbeiten. Auch bauliche Gegebenheiten und individuelle Wünsche beeinflussen den Gesamtpreis. Eine belastbare Kosteneinschätzung ist in der Regel erst nach einer Besichtigung möglich.'),
        ('Übernehmen Sie auch kleinere Reparaturen?', 'Ja. Neben größeren Bau- und Modernisierungsprojekten fallen im Gebäudebetrieb regelmäßig kleinere Arbeiten an. Dazu gehören beispielsweise der Austausch defekter Armaturen, Reparaturen an Heizungsanlagen oder die Behebung elektrischer Störungen.'),
    ]),
    ('Heizung und Lüftung', [
        ('Welche Heizungsanlagen können installiert werden?', 'Je nach Gebäude und Energiebedarf kommen unterschiedliche Heizsysteme infrage. Dazu zählen Wärmepumpen, Gasheizungen, Fußbodenheizungen sowie klassische Heizkörperanlagen. Welche Lösung wirtschaftlich und technisch sinnvoll ist, hängt unter anderem vom Gebäudezustand, der Dämmung und dem vorhandenen Heizsystem ab.'),
        ('Wann lohnt sich der Einbau einer Wärmepumpe?', 'Eine Wärmepumpe eignet sich besonders für gut gedämmte Gebäude oder im Rahmen einer energetischen Sanierung. Sie nutzt Umweltenergie aus Luft, Erdreich oder Grundwasser und kann den Energieverbrauch reduzieren. Ob eine Wärmepumpe wirtschaftlich betrieben werden kann, sollte anhand der Gebäudeeigenschaften und des Wärmebedarfs geprüft werden.'),
        ('Gibt es Fördermöglichkeiten für Heizungsmodernisierungen?', 'Für den Austausch alter Heizungsanlagen oder den Einbau energieeffizienter Systeme stehen – abhängig von den jeweils gültigen Förderprogrammen – häufig staatliche Zuschüsse oder zinsgünstige Kredite zur Verfügung. Die Voraussetzungen und Förderhöhen können sich ändern und sollten vor Beginn der Maßnahme geprüft werden.'),
        ('Wie oft sollte eine Heizungsanlage gewartet werden?', 'Regelmäßige Wartungen tragen dazu bei, die Betriebssicherheit und Energieeffizienz einer Heizungsanlage zu erhalten. Viele Hersteller empfehlen eine jährliche Inspektion. Dabei werden Verschleißteile kontrolliert, Einstellungen überprüft und die Anlage gereinigt.'),
        ('Was ist bei einem Heizungsausfall zu tun?', 'Bei einem Heizungsausfall sollten zunächst Stromversorgung, Sicherungen, Thermostateinstellungen und der Anlagendruck kontrolliert werden. Bleibt die Störung bestehen, empfiehlt sich eine fachgerechte Überprüfung, um die Ursache zu ermitteln und Folgeschäden zu vermeiden.'),
        ('Welche Aufgaben übernimmt eine Lüftungsanlage?', 'Moderne Lüftungsanlagen sorgen für einen kontinuierlichen Luftaustausch in Wohn- und Gewerbegebäuden. Sie führen verbrauchte und feuchte Raumluft ab und versorgen Räume mit frischer Außenluft. Viele Systeme verfügen zusätzlich über eine Wärmerückgewinnung, wodurch Heizenergie eingespart werden kann.'),
        ('Warum ist eine kontrollierte Wohnraumlüftung sinnvoll?', 'In modernen, gut gedämmten Gebäuden erfolgt nur wenig natürlicher Luftaustausch. Eine kontrollierte Wohnraumlüftung kann die Luftqualität verbessern, Feuchtigkeit regulieren und das Risiko von Schimmelbildung verringern. Gleichzeitig lassen sich Lüftungswärmeverluste reduzieren.'),
    ]),
    ('Elektrotechnik', [
        ('Welche Elektroinstallationen gehören zum Leistungsumfang?', 'Elektroinstallationen umfassen unter anderem Stromleitungen, Steckdosen, Schalter, Beleuchtung, Verteileranlagen sowie elektrische Anschlüsse für Haushalts- und Gebäudetechnik. Auch Modernisierungen bestehender Anlagen, Erweiterungen und Fehlersuchen gehören zu den typischen Arbeiten.'),
        ('Was ist bei der Installation einer Wallbox zu beachten?', 'Vor der Installation einer Wallbox müssen die vorhandene Elektroinstallation, die verfügbare Anschlussleistung sowie die Absicherung geprüft werden. Je nach Wallbox und Netzanschluss können zusätzliche Anforderungen des Netzbetreibers gelten. Eine fachgerechte Installation gewährleistet einen sicheren Betrieb.'),
        ('Werden Elektroinstallationen auch bei Neubauten und Sanierungen durchgeführt?', 'Ja. Elektroinstallationen gehören sowohl bei Neubauten als auch bei Modernisierungen zu den grundlegenden Gewerken. Dazu zählen die Planung der Stromversorgung, Beleuchtung, Kommunikationsleitungen sowie die Vorbereitung für zukünftige Erweiterungen, beispielsweise Photovoltaik oder Smart-Home-Systeme.'),
    ]),
    ('Ablauf und Angebot', [
        ('Wie läuft ein Projekt typischerweise ab?', 'Nach der ersten Kontaktaufnahme wird das Vorhaben besprochen und bei Bedarf ein Besichtigungstermin vereinbart. Anschließend erfolgt die Angebotserstellung. Nach Auftragserteilung werden die Arbeiten geplant, koordiniert und fachgerecht ausgeführt. Je nach Projektumfang schließen Funktionsprüfung, Einweisung und Dokumentation die Arbeiten ab.'),
        ('Warum sind regelmäßige Wartungen sinnvoll?', 'Regelmäßige Wartungen helfen dabei, Verschleiß frühzeitig zu erkennen, die Betriebssicherheit technischer Anlagen zu erhalten und mögliche Störungen zu vermeiden. Gleichzeitig kann eine fachgerecht gewartete Anlage effizienter arbeiten und eine längere Lebensdauer erreichen.'),
        ('Wie kann ein Angebot angefordert werden?', 'Ein Angebot kann telefonisch, per E-Mail oder über das Kontaktformular angefragt werden. Nach einer ersten Abstimmung und gegebenenfalls einer Besichtigung wird ein individuelles Angebot auf Grundlage des tatsächlichen Leistungsumfangs erstellt.'),
    ]),
]


def faq():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Häufig gestellte Fragen</h1>'
            '<p class="lead e">Antworten zu Badsanierung, Sanitär, Heizung, Lüftung, Elektrotechnik und zum Ablauf eines Auftrags.</p></div></section>') % crumbs([('index.html', 'Start'), ('unternehmen.html', 'Betrieb'), (None, 'FAQ')])
    nav = '<ul class="faq-nav" aria-label="Themen">%s</ul>' % ''.join('<li><a href="#faq-%d">%s</a></li>' % (i, esc(g)) for i, (g, _) in enumerate(FAQ))
    groups = ''.join('<div class="faq-group" id="faq-%d"><h2>%s</h2><div class="qa">%s</div></div>' % (i, esc(g), ''.join(
        '<details><summary>%s<span class="pm" aria-hidden="true"></span></summary><div class="ans"><p>%s</p></div></details>' % (esc(q), esc(a)) for q, a in items)) for i, (g, items) in enumerate(FAQ))
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, it in FAQ for q, a in it]}
    body = '<main id="main">%s<section class="sec--s" style="padding-top:0"><div class="wrap faq-grid">%s<div>%s</div></div></section></main>%s' % (
        hero, nav, groups, cta_band('Ihre Frage war nicht dabei?', 'Rufen Sie uns an oder schreiben Sie uns – wir beantworten sie gern persönlich.'))
    return page('faq.html', 'FAQ – Fragen zu Bad, Heizung und Elektro | W. Pimperl München',
                'Antworten zu Badsanierung und Kosten, Wärmepumpe und Förderung, Heizungsausfall, Lüftung, Wallbox, Elektroinstallation und Projektablauf.', body,
                extra_head='<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False))


def jobs():
    hero = ('<section class="pagehero--full">%s<div class="wrap" data-enter>%s'
            '<h1 class="e">Arbeiten, wo Handwerk noch Spaß macht</h1>'
            '<p class="e">Du bist Anlagenmechaniker SHK (m/w/d), willst eine Ausbildung starten oder als Praktikant ins Handwerk reinschnuppern? Dann schau bei unserem Familienbetrieb vorbei.</p>'
            '<div class="btns e">%s%s</div></div></section>') % (
        img('leben-1', 'Das Team von W. Pimperl bei einem Ausflug', lazy=False, high=True, pos='50% 40%'),
        crumbs([('index.html', 'Start'), ('unternehmen.html', 'Betrieb'), (None, 'Jobangebote')]),
        btn('Vorbeikommen', '#kennenlernen', 'lime'), btn('Anrufen', TEL_HREF, 'ghost'))
    wen = ('<section class="sec" aria-labelledby="wen-h"><div class="wrap"><div class="sec-head"><h2 id="wen-h">Wen wir suchen</h2>'
           '<p>Wir sind ein bodenständiger Handwerksbetrieb mit Herz und Verstand, bei dem Zusammenhalt großgeschrieben wird. Kurz gesagt: Bei uns geht man gern in die Arbeit.</p></div>'
           '<div class="offer"><article><h3>Anlagenmechaniker SHK (m/w/d)</h3><p>Teilzeit oder Vollzeit – ab sofort.</p></article>'
           '<article><h3>Praktikum (m/w/d)</h3><p>Du möchtest das Handwerk kennenlernen? Praktika sind jederzeit nach kurzer Voranmeldung möglich.</p></article></div></div></section>')
    bekommst = ['Leistungsgerechte Bezahlung', 'Eigenes Werkzeug', 'Regionale Aufträge (München, selten Umland)', 'Urlaubs- und Weihnachtsgeld', 'Geregelte Arbeitszeiten', 'Kurzer Freitag (bis 14 Uhr)',
                'Auf Wunsch alle 2 Wochen 4-Tage-Woche', 'Firmenfahrzeug', 'Firmenhandy (auf Wunsch)', 'Fahrtkostenzuschuss', 'Mitarbeiterrabatte', 'Kostenlose Getränke', 'Keine Notdienste']
    warum = ['Ein familiäres, kollegiales Team', 'Sehr gutes Betriebsklima', 'Humor im Arbeitsalltag – hier wird laut gelacht', 'Tolle Betriebsausflüge', 'Legendäre Firmenfeiern', 'Selbstgebackener Geburtstagskuchen']
    zukunft = ['Selbstständiges Arbeiten', 'Abwechslungsreiche Aufgaben', 'Interne und externe Fortbildungen', 'Weiterbildungsmöglichkeiten']
    aufgaben = ['Installation von Heizungsanlagen und Gasgeräten', 'Wartung, Reparaturen und Kundendienst', 'Installation von Gas-, Wasser- und Abwasserleitungen', 'Einbau von Fußbodenheizungen und Solaranlagen', 'Bad- und Küchenumbauten', 'Installation von Lüftungsanlagen']
    wunsch = ['Teamfähigkeit', 'Freundliches Auftreten', 'Selbstständige Arbeitsweise']
    tk = lambda l: '<ul class="ticks">%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in l)
    pack = ('<section class="sec dark" aria-labelledby="bk-h"><div class="wrap"><div class="sec-head"><h2 id="bk-h">Das bekommst du bei uns</h2>'
            '<p class="muted">Gute Arbeit braucht gute Bedingungen.</p></div><ul class="ticks ticks--2" style="max-width:980px;column-gap:56px">%s</ul></div></section>') % ''.join('<li>%s</li>' % esc(x) for x in bekommst)
    cols = ('<section class="sec" aria-label="Team, Zukunft, Aufgaben"><div class="wrap cols3">'
            '<div><h3>Warum unsere Mitarbeiter gern bei uns arbeiten</h3>%s</div><div><h3>Deine Zukunft bei uns</h3>%s</div><div><h3>Deine Aufgaben</h3>%s</div></div>'
            '<div class="wrap" style="margin-top:clamp(48px,6vw,80px)"><h3 style="font-size:1.35rem;margin-bottom:1rem">Das wünschen wir uns von dir</h3><ul class="chips">%s</ul></div></section>') % (
        tk(warum), tk(zukunft), tk(aufgaben), ''.join('<li>%s</li>' % esc(x) for x in wunsch))
    life = [('leben-6', 'Gruppenfoto beim Betriebsausflug', 'm m--w m--t'), ('leben-2', 'Teamschulung im Seminarraum', 'm'), ('leben-3', 'Zwei Monteure nach Abbrucharbeiten', 'm'), ('leben-9', 'Ein Kollege mit Katze auf der Schulter', 'm'), ('leben-7', 'Drei Kollegen unterwegs', 'm')]
    mosaic = '<section class="sec--s" aria-label="Einblicke ins Team"><div class="wrap"><div class="mosaic">%s</div></div></section>' % ''.join('<div class="%s">%s</div>' % (c, img(n, a, sizes='(max-width:1023px) 50vw, 25vw')) for n, a, c in life)
    kennen = ('<section class="sec sec--white" id="kennenlernen" aria-labelledby="kl-h"><div class="wrap contact-band">'
              '<div><h2 id="kl-h">Ganz unkompliziert kennenlernen</h2><p class="lead" style="margin-top:1.2rem">Komm einfach vormittags bei uns im Büro vorbei und lern uns persönlich kennen – ganz ohne Bewerbung. Wir freuen uns auf dich!</p>'
              '<ul class="contact-list"><li>%s<span>%s, %s<small>vormittags im Büro</small></span></li><li>%s<span><a href="%s">%s</a><small>oder kurz anrufen</small></span></li><li>%s<span><a href="mailto:%s">%s</a><small>oder schreiben</small></span></li></ul>'
              '<div class="btns">%s</div></div><div class="contact-photo">%s</div></div></section>') % (
        ic('ort'), ADR1, ADR2, ic('tel'), TEL_HREF, TEL, ic('mail'), MAIL, MAIL, btn('Anfahrt', 'kontakt.html#anfahrt'),
        img('laden', 'Eingang zum Büro von W. Pimperl in der Clemensstraße 65', sizes='(max-width:1023px) 90vw, 40vw'))
    body = '<main id="main">%s%s%s%s%s%s</main>' % (hero, wen, pack, cols, mosaic, kennen)
    return page('jobs.html', 'Jobs: Anlagenmechaniker SHK & Praktikum in München | W. Pimperl',
                'Jobangebote bei W. Pimperl Bad & Design: Anlagenmechaniker SHK (m/w/d) in Teil- oder Vollzeit, Ausbildung und Praktikum in München. Kurzer Freitag, keine Notdienste.', body, og_img='leben-1')


def downloads():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Downloads und Informationen</h1>'
            '<p class="lead e">Infoblätter, Ratgeber und Formulare zum Herunterladen.</p></div></section>') % crumbs([('index.html', 'Start'), ('unternehmen.html', 'Betrieb'), (None, 'Downloads')])
    docs = [('Infoblatt_zur_Pflichtberatung_.pdf', 'Informationen vor dem Einbau einer Gasheizung', 'Infoblatt zur Pflichtberatung beim Einbau von Gasgeräten', '727 KB'),
            ('Ausstellungen.pdf', 'Partner-Ausstellungen', 'Übersicht der Ausstellungen unserer Partner', '110 KB'),
            ('ABB-Ratgeber-1.pdf', 'Aktion Barrierefreies Bad', 'Ratgeber mit Informationen rund um das barrierefreie Bad', '5,7 MB'),
            ('Widerrufsformular.pdf', 'Widerrufsformular', 'Formular zum Widerruf beauftragter Arbeiten', '91 KB')]
    lst = ''.join('<li><a href="assets/docs/%s" download>%s<div><h2>%s</h2><p>%s</p></div><span class="meta">PDF<br>%s</span></a></li>' % (
        f, ic('pdf', 'ic'), esc(t), esc(d), s) for f, t, d, s in docs)
    body = ('<main id="main">%s<section class="sec--s" style="padding-top:0"><div class="wrap wrap--narrow"><ul class="docs">%s</ul>'
            '<div class="prose" style="margin-top:3rem"><h2>Weitere Informationen</h2><p>Zur Schulung „Fachbetrieb Komfort &amp; Barrierefrei“ informiert die <a href="https://akademie.gerontotechnik.de/unternehmen/schulung/kurse/13-fachbetrieb-komfort-barrierefrei" rel="noopener" target="_blank">GGT-Akademie</a>. Antworten auf häufige Fragen finden Sie in unseren <a href="faq.html">FAQ</a>.</p></div>'
            '</div></section></main>%s') % (hero, lst, cta_band())
    return page('downloads.html', 'Downloads & Infos – W. Pimperl Bad & Design',
                'Infoblatt zur Pflichtberatung vor dem Einbau einer Gasheizung, Partner-Ausstellungen, Ratgeber Barrierefreies Bad und Widerrufsformular als PDF.', body, og_img='ausstellung')


def kontakt():
    hero = ('<section class="pagehero--type"><div class="wrap" data-enter>%s<h1 class="e">Kontakt und Anfahrt</h1>'
            '<p class="lead e">Wir freuen uns auf Sie – per Telefon, E-Mail, Formular oder persönlich in der Clemensstraße.</p></div></section>') % crumbs([('index.html', 'Start'), (None, 'Kontakt')])
    def choice(name, val, typ='radio'):
        return '<label class="choice"><input type="%s" name="%s" value="%s"><span>%s</span></label>' % (typ, name, esc(val), esc(val))
    fehler = ('<p class="status is-on is-bad" id="srv-msg" hidden>Ihre Anfrage konnte nicht gesendet werden. Bitte prüfen Sie Ihre Angaben oder rufen Sie uns an: <a class="link" href="%s">%s</a>.</p>'
              '<script>if(/[?&]fehler=/.test(location.search)){document.getElementById("srv-msg").hidden=false}</script>') % (TEL_HREF, TEL)
    form = ('<form class="form" id="anfrage" action="kontakt.php" method="post" novalidate aria-labelledby="f-h">'
            '<h2 id="f-h" style="font-size:clamp(1.7rem,2.6vw,2.3rem);margin-bottom:.6rem">Anfrage senden</h2>'
            '<p class="form__note" style="margin-bottom:1.6rem">Felder mit <span class="req" aria-hidden="true">*</span> sind Pflichtfelder.</p>%s'
            '<div class="fields">'
            '<fieldset class="field field--full"><legend>Anrede</legend><div class="choices">%s%s%s</div></fieldset>'
            '<div class="field field--full"><label for="f-name">Vor- und Nachname <span class="req" aria-hidden="true">*</span></label><input id="f-name" name="name" type="text" autocomplete="name" required aria-describedby="err-name"><p class="err" id="err-name"></p></div>'
            '<div class="field"><label for="f-anschrift">Angebots-/Rechnungsanschrift <span class="req" aria-hidden="true">*</span></label><input id="f-anschrift" name="anschrift" type="text" autocomplete="street-address" required aria-describedby="err-anschrift"><p class="err" id="err-anschrift"></p></div>'
            '<div class="field"><label for="f-bau">Adresse Bauvorhaben <span class="req" aria-hidden="true">*</span></label><input id="f-bau" name="bauvorhaben" type="text" required aria-describedby="err-bauvorhaben"><p class="err" id="err-bauvorhaben"></p></div>'
            '<div class="field"><label for="f-tel">Telefonnummer <span class="req" aria-hidden="true">*</span></label><input id="f-tel" name="telefon" type="tel" autocomplete="tel" required aria-describedby="err-telefon"><p class="err" id="err-telefon"></p></div>'
            '<div class="field"><label for="f-mail">E-Mail-Adresse <span class="req" aria-hidden="true">*</span></label><input id="f-mail" name="email" type="email" autocomplete="email" required aria-describedby="err-email"><p class="err" id="err-email"></p></div>'
            '<fieldset class="field field--full" aria-describedby="err-rolle"><legend>Ich bin <span class="req" aria-hidden="true">*</span></legend><div class="choices">%s%s%s</div><p class="err" id="err-rolle"></p></fieldset>'
            '<div class="field field--full"><label for="f-msg">Nachricht <span class="req" aria-hidden="true">*</span></label><textarea id="f-msg" name="nachricht" required aria-describedby="err-nachricht"></textarea><p class="err" id="err-nachricht"></p></div>'
            '<div class="field field--full"><label class="consent" for="f-ds"><input id="f-ds" type="checkbox" name="datenschutz" value="ja" aria-describedby="err-datenschutz"><span>Ich habe die <a class="link" href="datenschutz.html">Datenschutzerklärung</a> gelesen. Meine Angaben werden zur Bearbeitung der Anfrage verwendet. <span class="req" aria-hidden="true">*</span></span></label><p class="err" id="err-datenschutz"></p></div>'
            '<div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" type="text" tabindex="-1" autocomplete="off"></div><input type="hidden" name="ts" value="">'
            '</div><div class="form__foot"><button class="btn" type="submit">Anfrage senden%s</button><p class="form__note">Oder direkt: <a class="link" href="%s">%s</a></p></div>'
            '<div class="status" id="form-status" tabindex="-1" role="status" aria-live="polite"></div></form>') % (
        fehler, choice('anrede', 'Herr'), choice('anrede', 'Frau'), choice('anrede', 'Divers'),
        choice('rolle', 'Eigentümer/in'), choice('rolle', 'Mieter/in'), choice('rolle', 'Verwalter/in'), ic('pfeil'), TEL_HREF, TEL)
    info = ('<div><ul class="contact-list" style="margin-top:0">'
            '<li>%s<span>%s<small>%s, %s</small></span></li>'
            '<li>%s<span><a href="%s">%s</a><small>Telefonisch sind wir vormittags am besten erreichbar.</small></span></li>'
            '<li>%s<span><a href="mailto:%s">%s</a><small>Wir melden uns zurück.</small></span></li>'
            '<li>%s<span><a href="%s" rel="noopener" target="_blank">Instagram</a> · <a href="%s" rel="noopener" target="_blank">LinkedIn</a><small>Einblicke aus Betrieb und Baustelle</small></span></li></ul>'
            '<div class="minicard" style="margin-top:2.4rem"><p>Planungstermin im Büro mit Ausstellung</p><p style="color:var(--ink);font-size:1.1rem">Sie sind herzlich willkommen, einen Termin zur Planung bei uns im Büro zu vereinbaren.</p></div></div>') % (
        ic('ort'), FIRMA, ADR1, ADR2, ic('tel'), TEL_HREF, TEL, ic('mail'), MAIL, MAIL, ic('insta'), INSTA, LINKEDIN)
    anfahrt = ('<section class="sec sec--white" id="anfahrt" aria-labelledby="an-h"><div class="wrap split">'
               '<div class="split__text"><h2 id="an-h">Anfahrt</h2><p class="lead" style="margin-top:1.2rem">%s, %s – Büro und Ausstellung in München-Schwabing.</p>'
               '<p>Sie erkennen uns am Ladengeschäft mit der grünen Beschriftung „W. Pimperl Bad &amp; Design“. Die Route planen Sie mit Ihrem Kartendienst:</p>'
               '<div class="btns">%s%s</div>'
               '<p class="muted" style="font-size:1rem;margin-top:1.4rem">Die Links öffnen OpenStreetMap bzw. Google Maps in einem neuen Fenster. Auf dieser Seite selbst ist keine Karte eingebunden – so werden beim Seitenaufruf keine Daten an Kartendienste übertragen.</p></div>'
               '<div class="split__img">%s</div></div></section>') % (
        ADR1, ADR2, btn('Route mit OpenStreetMap', OSM).replace('<a ', '<a rel="noopener" target="_blank" '), alink('Google Maps', GMAPS, ' rel="noopener" target="_blank"'),
        img('laden', 'Ladengeschäft von W. Pimperl in der Clemensstraße 65 mit grüner Beschriftung', sizes='(max-width:1023px) 100vw, 46vw', pos='50% 40%'))
    body = '<main id="main">%s<section class="sec--s" style="padding-top:0"><div class="wrap form-grid">%s%s</div></section>%s</main>' % (hero, info, form, anfahrt)
    return page('kontakt.html', 'Kontakt & Anfahrt – W. Pimperl Bad & Design, Clemensstraße 65, München',
                'Kontakt zu W. Pimperl Bad & Design: Clemensstraße 65, 80803 München, Telefon 089 35 65 48 33, info@pimperl.de. Anfrageformular und Anfahrt.', body, og_img='laden')


def danke():
    body = ('<main id="main"><section class="pagehero--type"><div class="wrap" data-enter><h1 class="e">Vielen Dank für Ihre Anfrage</h1>'
            '<p class="lead e">Ihre Nachricht ist bei uns angekommen. Wir melden uns – telefonisch erreichen Sie uns vormittags am besten unter <a class="link" href="%s">%s</a>.</p>'
            '<div class="btns e">%s%s</div></div></section></main>') % (TEL_HREF, TEL, btn('Zur Startseite', 'index.html'), alink('Projekte ansehen', 'galerie.html'))
    return page('danke.html', 'Vielen Dank – W. Pimperl Bad & Design', 'Ihre Anfrage an W. Pimperl Bad & Design wurde gesendet.', body)


def fehler404():
    links = ''.join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t, _, _ in LEISTUNGEN)
    body = ('<main id="main"><section class="pagehero--type"><div class="wrap" data-enter><h1 class="e">Diese Seite gibt es nicht (mehr)</h1>'
            '<p class="lead e">Vielleicht hilft einer dieser Wege weiter – oder Sie rufen uns an: <a class="link" href="%s">%s</a>.</p>'
            '<div class="btns e">%s%s</div></div></section>'
            '<section class="sec--s" style="padding-top:0"><div class="wrap prose"><h2 style="margin-top:0">Unsere Leistungen</h2><ul>%s</ul></div></section></main>') % (
        TEL_HREF, TEL, btn('Zur Startseite', 'index.html'), alink('Kontakt', 'kontakt.html'), links)
    return page('404.html', 'Seite nicht gefunden – W. Pimperl Bad & Design', 'Die angeforderte Seite wurde nicht gefunden.', body)


def impressum():
    body = ('<main id="main"><section class="pagehero--type"><div class="wrap wrap--narrow">%s<h1>Impressum</h1></div></section>'
            '<section class="sec--s" style="padding-top:0"><div class="wrap wrap--narrow prose">'
            '<h2 style="margin-top:0">Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</h2>'
            '<p>Werner Pimperl Bad &amp; Design e.K.<br>Inhaber: Lucas Pimperl<br>Clemensstraße 65<br>80803 München<br>Deutschland</p>'
            '<p>Telefon: <a href="%s">+49 (0)89 35 65 48 33</a><br>E-Mail: <a href="mailto:%s">%s</a></p>'
            '<h2>Registereintrag</h2><p>Eingetragen im Handelsregister.<br>Registergericht: Amtsgericht München<br>Registernummer: HRA 105998</p>'
            '<h2>Umsatzsteuer-Identifikationsnummer</h2><p>Umsatzsteuer-Identifikationsnummer gemäß § 27a Umsatzsteuergesetz: DE309807880</p>'
            '<h2>Berufsrechtliche Angaben</h2><p>Berufsbezeichnung: Installateur- und Heizungsbauermeister (verliehen in der Bundesrepublik Deutschland)</p>'
            '<p>Zuständige Handwerkskammer und Mitgliedschaft:<br>Handwerkskammer für München und Oberbayern<br>Max-Joseph-Straße 4<br>80333 München</p>'
            '<p>Berufsrechtliche Regelungen: Gesetz zur Ordnung des Handwerks (Handwerksordnung, HwO). Die Regelungen können über die Internetseiten des Bundesministeriums der Justiz (gesetze-im-internet.de) eingesehen werden.</p>'
            '<h2>Verbraucherstreitbeilegung gemäß § 36 VSBG</h2><p>Wir sind weder verpflichtet noch bereit, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>'
            '<h2>Haftung für Inhalte</h2><p>Als Diensteanbieter sind wir nach den allgemeinen gesetzlichen Vorschriften für eigene Inhalte auf diesen Webseiten verantwortlich. Die Inhalte unserer Website werden mit größtmöglicher Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte übernehmen wir jedoch keine Gewähr. Gesetzliche Verpflichtungen zur Entfernung oder Sperrung der Nutzung von Informationen nach den allgemeinen Gesetzen bleiben hiervon unberührt. Eine Haftung ist jedoch erst ab dem Zeitpunkt der Kenntnis einer konkreten Rechtsverletzung möglich. Werden uns entsprechende Rechtsverletzungen bekannt, entfernen wir die betreffenden Inhalte unverzüglich.</p>'
            '<h2>Haftung für Links</h2><p>Unsere Website enthält Links zu externen Websites Dritter, auf deren Inhalte wir keinen Einfluss haben. Für diese Inhalte ist ausschließlich der jeweilige Betreiber verantwortlich. Zum Zeitpunkt der Verlinkung wurden die verlinkten Seiten auf mögliche Rechtsverstöße überprüft. Rechtswidrige Inhalte waren dabei nicht erkennbar. Eine dauerhafte inhaltliche Kontrolle der verlinkten Seiten ist ohne konkrete Anhaltspunkte einer Rechtsverletzung nicht zumutbar. Sollten uns Rechtsverletzungen bekannt werden, entfernen wir die betreffenden Links unverzüglich.</p>'
            '<h2>Urheberrecht</h2><p>Die auf dieser Website veröffentlichten Inhalte und Werke unterliegen dem deutschen Urheberrecht. Jede Verwertung außerhalb der gesetzlichen Grenzen des Urheberrechts bedarf der vorherigen schriftlichen Zustimmung des jeweiligen Rechteinhabers. Downloads und Kopien dieser Website sind ausschließlich für den privaten, nicht kommerziellen Gebrauch gestattet. Soweit Inhalte dieser Website nicht vom Betreiber erstellt wurden, werden die Urheberrechte Dritter beachtet und entsprechend gekennzeichnet. Sollten Sie dennoch auf eine Urheberrechtsverletzung aufmerksam werden, bitten wir um einen entsprechenden Hinweis.</p>'
            '<h2>Bildnachweise</h2><p>Soweit nicht anders angegeben, sind sämtliche Texte, Bilder, Fotografien und Grafiken auf dieser Website urheberrechtlich geschützt.<br>Mitarbeiterfotos: Fotostudio Melissa Bungarz, München.<br>Logos der Hersteller und Partnerbetriebe: Eigentum der jeweiligen Unternehmen.</p>'
            '<h2>Datenschutz</h2><p>Informationen zur Verarbeitung personenbezogener Daten finden Sie in unserer <a href="datenschutz.html">Datenschutzerklärung</a>.</p>'
            '</div></section></main>') % (crumbs([('index.html', 'Start'), (None, 'Impressum')]), TEL_HREF, MAIL, MAIL)
    return page('impressum.html', 'Impressum – W. Pimperl Bad & Design e.K.', 'Impressum der Werner Pimperl Bad & Design e.K., Inhaber Lucas Pimperl, Clemensstraße 65, 80803 München.', body)


def datenschutz():
    body = ('<main id="main"><section class="pagehero--type"><div class="wrap wrap--narrow">%s<h1>Datenschutzerklärung</h1><p class="muted">Stand: November 2026 (Entwurf, vor Veröffentlichung prüfen)</p></div></section>'
            '<section class="sec--s" style="padding-top:0"><div class="wrap wrap--narrow prose">'
            '<h2 style="margin-top:0">1. Verantwortlicher</h2><p>Verantwortlicher im Sinne der Datenschutz-Grundverordnung (DSGVO) ist:<br>Lucas Pimperl, Werner Pimperl Bad &amp; Design e.K.<br>Clemensstraße 65, 80803 München, Deutschland<br>Telefon: <a href="%s">089 35 65 48 33</a> · E-Mail: <a href="mailto:%s">%s</a><br>Handelsregister: Amtsgericht München, HRA 105998</p>'
            '<h2>2. Allgemeine Hinweise</h2><p>Der Schutz Ihrer personenbezogenen Daten ist uns ein wichtiges Anliegen. Wir verarbeiten Ihre Daten ausschließlich im Rahmen der gesetzlichen Bestimmungen, insbesondere der DSGVO und des Bundesdatenschutzgesetzes (BDSG). Personenbezogene Daten sind alle Informationen, mit denen Sie persönlich identifiziert werden können.</p>'
            '<h2>3. Besuch unserer Website</h2><p>Sie können unsere Website besuchen, ohne personenbezogene Angaben zu machen. Beim Aufruf erfasst der Hostinganbieter automatisch Informationen in sogenannten Server-Logfiles, insbesondere IP-Adresse, Datum und Uhrzeit des Zugriffs, Browsertyp und -version, verwendetes Betriebssystem, Referrer-URL, aufgerufene Seiten und Dateien sowie die übertragene Datenmenge. Diese Daten dienen ausschließlich dem störungsfreien Betrieb, der Systemsicherheit und der Fehleranalyse. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO (berechtigtes Interesse). Eine Zusammenführung mit anderen Datenquellen erfolgt nicht.</p>'
            '<h2>4. Hosting</h2><p>[Hosting-Anbieter mit Anschrift eintragen.] Der Anbieter verarbeitet personenbezogene Daten im Rahmen der Bereitstellung der Website (insbesondere Server-Logfiles und den Versand des Kontaktformulars) in unserem Auftrag. Mit dem Anbieter besteht ein Vertrag über die Auftragsverarbeitung gemäß Art. 28 DSGVO.</p>'
            '<h2>5. Keine Cookies, kein Tracking, keine eingebundenen Fremddienste</h2><p>Diese Website setzt keine Cookies, verwendet keine Analyse- oder Marketingdienste und bindet keine Inhalte von Drittanbietern ein. Schriften werden von unserem eigenen Server geladen. Links zu Instagram, LinkedIn, OpenStreetMap, Google Maps, KiKA und der GGT-Akademie sind einfache Verweise: Daten werden erst übertragen, wenn Sie einen solchen Link anklicken und die fremde Seite öffnen.</p>'
            '<h2>6. Kontaktaufnahme und Kontaktformular</h2><p>Wenn Sie uns per E-Mail, Telefon, Post oder über das Kontaktformular kontaktieren, verarbeiten wir die von Ihnen übermittelten Daten, soweit dies zur Bearbeitung Ihrer Anfrage erforderlich ist. Im Kontaktformular sind das Anrede (freiwillig), Name, Angebots-/Rechnungsanschrift, Adresse des Bauvorhabens, Telefonnummer, E-Mail-Adresse, Ihre Rolle (Eigentümer/in, Mieter/in oder Verwalter/in) und Ihre Nachricht. Die Angaben werden per E-Mail an uns übermittelt und nicht in einer Datenbank der Website gespeichert.</p>'
            '<p>Die Verarbeitung erfolgt zur Durchführung vorvertraglicher Maßnahmen oder zur Vertragserfüllung gemäß Art. 6 Abs. 1 lit. b DSGVO oder auf Grundlage unseres berechtigten Interesses an einer effizienten Bearbeitung Ihrer Anfrage gemäß Art. 6 Abs. 1 lit. f DSGVO. Die Daten werden gelöscht, sobald sie für den jeweiligen Zweck nicht mehr erforderlich sind und keine gesetzlichen Aufbewahrungspflichten entgegenstehen.</p>'
            '<h2>7. Empfänger personenbezogener Daten</h2><p>Zur Erfüllung unserer gesetzlichen und vertraglichen Pflichten setzen wir externe Dienstleister ein. Hierzu können insbesondere gehören: Hostingdienstleister, IT-Dienstleister, Steuerberater, Kreditinstitute zur Zahlungsabwicklung, Telekommunikationsdienstleister, Post- und Paketdienstleister sowie Behörden, sofern gesetzliche Verpflichtungen bestehen. Eine Weitergabe erfolgt ausschließlich im gesetzlich zulässigen Umfang.</p>'
            '<h2>8. Speicherdauer</h2><p>Wir speichern personenbezogene Daten nur so lange, wie dies für die jeweiligen Zwecke erforderlich ist oder gesetzliche Aufbewahrungspflichten bestehen. Geschäfts- und steuerrechtlich relevante Unterlagen werden entsprechend den gesetzlichen Vorschriften bis zu zehn Jahre aufbewahrt.</p>'
            '<h2>9. Ihre Rechte</h2><p>Sie haben das Recht auf Auskunft (Art. 15 DSGVO), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch gegen Verarbeitungen auf Grundlage berechtigter Interessen (Art. 21). Außerdem können Sie sich bei einer Datenschutz-Aufsichtsbehörde beschweren (Art. 77 DSGVO), etwa beim Bayerischen Landesamt für Datenschutzaufsicht. Wenden Sie sich für alle Anliegen gern an <a href="mailto:%s">%s</a>.</p>'
            '</div></section></main>') % (crumbs([('index.html', 'Start'), (None, 'Datenschutz')]), TEL_HREF, MAIL, MAIL, MAIL, MAIL)
    return page('datenschutz.html', 'Datenschutzerklärung – W. Pimperl Bad & Design e.K.', 'Datenschutzerklärung der Website von W. Pimperl Bad & Design: keine Cookies, kein Tracking, Kontaktformular per E-Mail.', body)
