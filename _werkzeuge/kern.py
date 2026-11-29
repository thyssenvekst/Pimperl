"""Gemeinsame Bausteine: Bilder, Symbole, Kopf, Menü, Fußzeile, Seitenrahmen."""
import json, os, html, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
META = json.load(open(os.path.join(ROOT, '_werkzeuge', 'bilder.json')))
DOMAIN = 'https://www.pimperl.de/'


def _ver(p):
    return hashlib.md5(open(os.path.join(ROOT, p), 'rb').read()).hexdigest()[:8]
TEL = '089 35 65 48 33'
TEL_HREF = 'tel:+498935654833'
MAIL = 'info@pimperl.de'
ADR1 = 'Clemensstraße 65'
ADR2 = '80803 München'
FIRMA = 'W. Pimperl Bad & Design e.K.'
OSM = 'https://www.openstreetmap.org/search?query=Clemensstra%C3%9Fe%2065%2C%2080803%20M%C3%BCnchen'
GMAPS = 'https://www.google.com/maps/dir/?api=1&destination=Clemensstra%C3%9Fe+65%2C+80803+M%C3%BCnchen'
INSTA = 'https://instagram.com/w.pimperl_sanitar_heizung'
LINKEDIN = 'https://linkedin.com/in/lucas-pimperl-30764534a'


def esc(s):
    return html.escape(s, quote=True)


# ---------- Bilder ----------
def src(name, want=1200):
    m = META[name]
    s = m['sizes']
    pick = next((w for w in s if w >= want), s[-1])
    return 'assets/img/%s-%d.%s' % (name, pick, m['ext'])


def img(name, alt, sizes='100vw', lazy=True, pos=None, cls=None, high=False):
    m = META[name]
    srcset = ', '.join('assets/img/%s-%d.%s %dw' % (name, w, m['ext'], w) for w in m['sizes'])
    w = m['sizes'][-1]
    h = round(m['h'] * w / m['w'])
    a = ['src="%s"' % src(name), 'srcset="%s"' % srcset, 'sizes="%s"' % sizes,
         'width="%d"' % w, 'height="%d"' % h, 'alt="%s"' % esc(alt)]
    if lazy:
        a.append('loading="lazy"')
    if high:
        a.append('fetchpriority="high"')
    a.append('decoding="async"')
    if pos:
        a.append('style="object-position:%s"' % pos)
    if cls:
        a.append('class="%s"' % cls)
    return '<img ' + ' '.join(a) + '>'


def portrait(name):
    return META[name]['h'] > META[name]['w'] * 1.08


# ---------- Symbole (eigene Linienzeichnungen, 24er Raster) ----------
_P = {
    'bad': '<path d="M3 12h18v2.2A4.8 4.8 0 0 1 16.2 19H7.8A4.8 4.8 0 0 1 3 14.2z"/><path d="M6 12V6.3a2.3 2.3 0 0 1 4.4-.9"/><path d="M8 19l-1 2M16 19l1 2"/>',
    'sanitaer': '<path d="M3 8.5h10a3.5 3.5 0 0 1 3.5 3.5v1"/><path d="M7.5 8.5V5.5M5 5.5h5"/><path d="M18.5 18.2a2 2 0 1 1-4 0c0-1.3 2-3.7 2-3.7s2 2.4 2 3.7z"/>',
    'heizung': '<path d="M4 7.5a1.5 1.5 0 0 1 3 0v10a1.5 1.5 0 0 1-3 0zM8.7 7.5a1.5 1.5 0 0 1 3 0v10a1.5 1.5 0 0 1-3 0zM13.4 7.5a1.5 1.5 0 0 1 3 0v10a1.5 1.5 0 0 1-3 0z"/><path d="M16.4 9.5H20M3 20.5h2M15 20.5h2"/><path d="M7 3.5c.6.8-.6 1.4 0 2.2M11.7 3.5c.6.8-.6 1.4 0 2.2"/>',
    'gas': '<path d="M12 2.8c.9 3 5 5.1 5 10.2a5 5 0 0 1-10 0c0-2.6 1.4-4.2 2.5-5.2.3 1.9 1 2.9 2 3.3-.6-2.7-.4-5.6.5-8.3z"/><path d="M12 20.5a2 2 0 0 1-2-2c0-1.2 1-2.2 2-3.3 1 1.1 2 2.1 2 3.3a2 2 0 0 1-2 2z"/>',
    'elektro': '<path d="M13.2 2.5 5.5 13.2h5.7l-1 8.3 7.8-11h-5.8z"/>',
    'fliesen': '<path d="M3.5 3.5h17v17h-17z"/><path d="M3.5 9.2h17M3.5 14.8h17M9.2 3.5v5.7M14.8 3.5v5.7M6.4 9.2v5.6M12 9.2v5.6M17.6 9.2v5.6M9.2 14.8v5.7M14.8 14.8v5.7"/>',
    'weitere': '<path d="M14.6 6.1a4 4 0 0 0-5 5.1L3.5 17.3l3.2 3.2 6.1-6.1a4 4 0 0 0 5.1-5l-2.6 2.6-2.5-.7-.7-2.5z"/>',
    'pfeil': '<path d="M4 12h15.5M13.5 6l6 6-6 6"/>',
    'zurueck': '<path d="M20 12H4.5M10.5 6l-6 6 6 6"/>',
    'tel': '<path d="M5.2 3.5h3.6l1.9 4.7-2.4 1.5a11.5 11.5 0 0 0 6 6l1.5-2.4 4.7 1.9v3.6a1.8 1.8 0 0 1-1.9 1.8A16.5 16.5 0 0 1 3.4 5.4a1.8 1.8 0 0 1 1.8-1.9z"/>',
    'mail': '<path d="M3 5.5h18v13H3z"/><path d="m3.5 6.5 8.5 6.5 8.5-6.5"/>',
    'ort': '<path d="M12 21s-7-6.2-7-11.4a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.6" r="2.4"/>',
    'uhr': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7v5l3.2 2"/>',
    'anfrage': '<path d="M5 3h9.5L19 7.5V21H5z"/><path d="M14.5 3v4.5H19M8.5 12h7M8.5 16h5"/>',
    'runter': '<path d="m6 9 6 6 6-6"/>',
    'x': '<path d="M5 5l14 14M19 5 5 19"/>',
    'pdf': '<path d="M6 2.5h9l4 4v15H6z"/><path d="M15 2.5v4h4"/><path d="M9 12.5h7M9 15.5h7M9 18.5h4"/>',
    'insta': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor" stroke="none"/>',
    'linkedin': '<path d="M5 9.5v9M5 5.6v.2M10 18.5v-9M10 13.2c0-2.4 1.5-3.9 3.5-3.9s3.5 1.3 3.5 3.9v5.3"/>',
    'extern': '<path d="M14 4h6v6M20 4l-9 9M18 14v6H4V6h6"/>',
    'marke': '<path d="M3.5 12.6V4.5a1 1 0 0 1 1-1h8.1l8 8a1.4 1.4 0 0 1 0 2l-7.1 7.1a1.4 1.4 0 0 1-2 0z"/><circle cx="8.3" cy="8.3" r="1.6"/>',
}
STAR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="m12 2.8 2.8 5.9 6.4.8-4.7 4.4 1.2 6.3L12 17.1l-5.7 3.1 1.2-6.3-4.7-4.4 6.4-.8z"/></svg>'


def ic(name, cls=None):
    c = ' class="%s"' % cls if cls else ''
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>') % (c, _P[name])


def stars(n=5, label=True):
    s = '<span class="stars"%s>%s</span>' % (' role="img" aria-label="5 von 5 Sternen"' if label else ' aria-hidden="true"', STAR * n)
    return s


def btn(text, href, kind='', icon=True):
    k = ' btn--' + kind if kind else ''
    return '<a class="btn%s" href="%s">%s%s</a>' % (k, href, esc(text), ic('pfeil') if icon else '')


def alink(text, href, extra=''):
    return '<a class="arrow-link" href="%s"%s>%s%s</a>' % (href, extra, esc(text), ic('pfeil'))


# ---------- Leistungsbereiche ----------
LEISTUNGEN = [
    ('badezimmer.html', 'Badezimmer', 'bad', 'Planung, Sanierung und Neubau – barrierefrei oder fugenlos'),
    ('sanitaer-trinkwasser.html', 'Sanitär & Trinkwasser', 'sanitaer', 'Installation, Trinkwasserchecks, Reparaturen und Wartung'),
    ('heizung-regenerative-energien.html', 'Heizung & regenerative Energien', 'heizung', 'Wärmepumpen, Gas- und Ölheizungen, Solar, Warmwasser'),
    ('gasanlagen.html', 'Gasanlagen', 'gas', 'Planung, Installation, Wartung und Dichtheitsprüfung'),
    ('elektrotechnik.html', 'Elektrotechnik', 'elektro', 'Photovoltaik, Speicher, Wallbox, Smart Home, Installation'),
    ('fliesenarbeiten.html', 'Fliesenarbeiten', 'fliesen', 'Fliesen, Platten und Mosaik – mit unseren Fachpartnern'),
    ('weitere-leistungen.html', 'Weitere Leistungen', 'weitere', 'Lüftung, Komplettsanierung, Baubegleitung, Abbruch'),
]
BETRIEB = [
    ('unternehmen.html', 'Unternehmen & Geschichte'),
    ('team.html', 'Team'),
    ('kundenstimmen.html', 'Kundenstimmen'),
    ('jobs.html', 'Jobangebote'),
    ('faq.html', 'Fragen & Antworten'),
    ('downloads.html', 'Downloads & Infos'),
]
LEISTUNG_FILES = [l[0] for l in LEISTUNGEN] + ['leistungen.html', 'partner-marken.html']


def _cur(page, href):
    return ' aria-current="page"' if page == href else ''


def topbar():
    return ('<div class="topbar"><div class="wrap">'
            '<p class="topbar__left" style="margin:0"><span class="dot" aria-hidden="true"></span>Meisterbetrieb für Sanitär, Heizung und Elektro · München-Schwabing</p>'
            '<p class="topbar__right" style="margin:0"><span>Telefonisch vormittags am besten erreichbar</span>'
            '<a href="%s">%s</a><a href="mailto:%s">%s</a></p></div></div>') % (TEL_HREF, TEL, MAIL, MAIL)


def header(page):
    lcur = ' is-current' if page in LEISTUNG_FILES else ''
    bcur = ' is-current' if page in [b[0] for b in BETRIEB] else ''
    col1 = ''.join('<a href="%s"%s>%s<b>%s</b><i>%s</i></a>' % (h, _cur(page, h), ic(i), esc(t), esc(d)) for h, t, i, d in LEISTUNGEN[:4])
    col2 = ''.join('<a href="%s"%s>%s<b>%s</b><i>%s</i></a>' % (h, _cur(page, h), ic(i), esc(t), esc(d)) for h, t, i, d in LEISTUNGEN[4:])
    col2 += '<a href="partner-marken.html"%s>%s<b>Partner & Marken</b><i>Hersteller und Partnerbetriebe</i></a>' % (_cur(page, 'partner-marken.html'), ic('marke'))
    mega = ('<div class="drop drop--mega" id="drop-leistungen">'
            '<a class="mega__feature" href="leistungen.html">%s<span>Leistungsspektrum<small>Alle Bereiche im Überblick</small></span></a>'
            '<div class="mega__col">%s</div><div class="mega__col">%s</div></div>') % (img('ausstellung', '', sizes='300px'), col1, col2)
    betr = '<div class="drop" id="drop-betrieb">' + ''.join('<a href="%s"%s>%s</a>' % (h, _cur(page, h), esc(t)) for h, t in BETRIEB) + '</div>'
    chev = ic('runter')
    items = [
        '<li class="nav__item"><button class="nav__btn%s" type="button" data-drop aria-expanded="false" aria-controls="drop-leistungen">Leistungen%s</button>%s</li>' % (lcur, chev, mega),
        '<li><a class="nav__link" href="badezimmer.html"%s>Bad</a></li>' % _cur(page, 'badezimmer.html'),
        '<li><a class="nav__link" href="sanitaer-trinkwasser.html"%s>Sanitär</a></li>' % _cur(page, 'sanitaer-trinkwasser.html'),
        '<li><a class="nav__link" href="heizung-regenerative-energien.html"%s>Heizung</a></li>' % _cur(page, 'heizung-regenerative-energien.html'),
        '<li><a class="nav__link" href="elektrotechnik.html"%s>Elektro</a></li>' % _cur(page, 'elektrotechnik.html'),
        '<li><a class="nav__link" href="galerie.html"%s>Galerie</a></li>' % _cur(page, 'galerie.html'),
        '<li class="nav__item"><button class="nav__btn%s" type="button" data-drop aria-expanded="false" aria-controls="drop-betrieb">Betrieb%s</button>%s</li>' % (bcur, chev, betr),
    ]
    kontakt_cur = ' aria-current="page"' if page == 'kontakt.html' else ''
    return ('<header class="site-header"><div class="wrap">'
            '<a class="brand" href="index.html" aria-label="W. Pimperl Bad & Design – zur Startseite"><img src="assets/img/logo-color.png" width="600" height="176" alt="W. Pimperl – Bad & Design, Heizsysteme, Elektrotechnik"></a>'
            '<nav class="nav" aria-label="Hauptnavigation"><ul>%s</ul>'
            '<a class="btn nav__cta" href="kontakt.html"%s>Kontakt</a>'
            '<button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="label">Menü</span><span class="burger__lines" aria-hidden="true"></span><span class="sr-only">Menü öffnen</span></button>'
            '</nav></div></header>') % (''.join(items), kontakt_cur)


def mobile_menu(page):
    def lis(lst):
        return ''.join('<li><a href="%s"%s>%s</a></li>' % (h, _cur(page, h), esc(t)) for h, t in lst)
    leist = [('leistungen.html', 'Leistungsspektrum')] + [(h, t) for h, t, _, _ in LEISTUNGEN] + [('partner-marken.html', 'Partner & Marken')]
    more = [('index.html', 'Startseite'), ('galerie.html', 'Galerie & Projekte'), ('kontakt.html', 'Kontakt & Anfahrt')]
    return ('<div class="menu" id="menu" role="dialog" aria-modal="true" aria-label="Menü" aria-hidden="true" inert>'
            '<div class="menu__top"><img src="assets/img/logo-light.png" width="600" height="176" alt="W. Pimperl Bad & Design">'
            '<button class="menu__close" type="button">Schließen%s</button></div>'
            '<div class="menu__body"><div class="menu__group"><h2>Leistungen</h2><ul>%s</ul></div>'
            '<div class="menu__group"><h2>Betrieb</h2><ul>%s</ul></div>'
            '<div class="menu__group"><h2>Mehr</h2><ul>%s</ul></div>'
            '<div class="menu__contact"><a class="btn btn--lime" href="%s">%s Anrufen: %s</a><a class="btn btn--ghost" href="mailto:%s">%s %s</a></div>'
            '</div></div>') % (ic('x'), lis(leist), lis(BETRIEB), lis(more), TEL_HREF, ic('tel'), TEL, MAIL, ic('mail'), MAIL)


def rail():
    return ('<aside class="rail" aria-label="Schnellkontakt">'
            '<a href="%s">%s<span>%s</span></a>'
            '<a href="mailto:%s">%s<span>%s</span></a>'
            '<a href="kontakt.html#anfrage">%s<span>Anfrage senden</span></a></aside>'
            '<nav class="actionbar" aria-label="Schnellkontakt"><a href="%s">%s Anrufen</a><a href="kontakt.html#anfrage">%s Anfrage</a></nav>') % (
        TEL_HREF, ic('tel'), TEL, MAIL, ic('mail'), MAIL, ic('anfrage'), TEL_HREF, ic('tel'), ic('anfrage'))


def footer():
    leist = ''.join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t, _, _ in LEISTUNGEN)
    leist += '<li><a href="leistungen.html">Leistungsspektrum</a></li><li><a href="galerie.html">Galerie & Projekte</a></li><li><a href="partner-marken.html">Partner & Marken</a></li>'
    betr = ''.join('<li><a href="%s">%s</a></li>' % (h, esc(t)) for h, t in BETRIEB)
    return ('<footer class="site-footer"><div class="wrap">'
            '<div class="foot-top"><div>'
            '<img class="logo" src="assets/img/logo-light.png" width="600" height="176" alt="W. Pimperl Bad & Design, Heizsysteme, Elektrotechnik" loading="lazy">'
            '<address>%s<br>%s<br>%s<br><a href="%s">%s</a><br><a href="mailto:%s">%s</a></address>'
            '<p style="margin:14px 0 0">Telefonisch sind wir vormittags am besten erreichbar.</p>'
            '<div class="social"><a href="%s" rel="noopener" target="_blank" aria-label="Instagram (öffnet neues Fenster)">%s</a><a href="%s" rel="noopener" target="_blank" aria-label="LinkedIn von Lucas Pimperl (öffnet neues Fenster)">%s</a></div>'
            '<div class="foot-badges">'
            '<img src="assets/img/siegel-barrierefrei-295.jpg" width="295" height="531" alt="Fachbetrieb Komfort & Barrierefrei der GGT" loading="lazy">'
            '<img src="assets/img/siegel-innung-300.png" width="300" height="300" alt="Zeichen Sanitär Heizung Klima" loading="lazy">'
            '<img src="assets/img/siegel-shk-netzwerk-476.jpg" width="476" height="152" alt="SHK Netzwerk München" loading="lazy">'
            '</div></div>'
            '<div><h2>Leistungen</h2><ul>%s</ul></div>'
            '<div><h2>Betrieb</h2><ul>%s</ul></div>'
            '<div><h2>Kontakt</h2><ul><li><a href="kontakt.html">Kontakt & Anfahrt</a></li><li><a href="kontakt.html#anfrage">Anfrage senden</a></li><li><a href="jobs.html">Bewerben ohne Bewerbung</a></li><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li></ul></div>'
            '</div>'
            '<div class="foot-bottom"><p style="margin:0">© 2026 %s · Fotos: W. Pimperl Bad & Design; Mitarbeiterfotos: Fotostudio Melissa Bungarz, München</p>'
            '<ul><li><a href="impressum.html">Impressum</a></li><li><a href="datenschutz.html">Datenschutz</a></li></ul></div>'
            '</div></footer>') % (FIRMA, ADR1, ADR2, TEL_HREF, TEL, MAIL, MAIL, INSTA, ic('insta'), LINKEDIN, ic('linkedin'), leist, betr, FIRMA)


def crumbs(items):
    lis = []
    for i, (h, t) in enumerate(items):
        if h and i < len(items) - 1:
            lis.append('<li><a href="%s">%s</a></li>' % (h, esc(t)))
        else:
            lis.append('<li aria-current="page">%s</li>' % esc(t))
    return '<nav class="crumbs" aria-label="Brotkrumen"><ol>%s</ol></nav>' % ''.join(lis)


LOCALBUSINESS = {
    "@context": "https://schema.org", "@type": "Plumber", "name": "W. Pimperl Bad & Design e.K.",
    "url": DOMAIN, "telephone": "+49 89 35654833", "email": MAIL, "foundingDate": "1996",
    "image": DOMAIN + "assets/img/laden-1200.jpg", "logo": DOMAIN + "assets/img/logo-color.png",
    "address": {"@type": "PostalAddress", "streetAddress": "Clemensstraße 65", "postalCode": "80803", "addressLocality": "München", "addressCountry": "DE"},
    "areaServed": "München und Umgebung", "founder": "Werner Pimperl",
    "sameAs": [INSTA, LINKEDIN],
}


def page(file, title, desc, body, og_img='bad-eiche-2', home=False, extra_head='', pre=''):
    ld = '<script type="application/ld+json">%s</script>' % json.dumps(LOCALBUSINESS, ensure_ascii=False) if home else ''
    cls = ' class="home"' if home else ''
    canon = DOMAIN + ('' if file == 'index.html' else file)
    return ('<!doctype html>\n<html lang="de">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<meta name="robots" content="noindex, nofollow">\n'
            '<link rel="canonical" href="%s">\n'
            '<meta property="og:type" content="website"><meta property="og:locale" content="de_DE">\n'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s">\n'
            '<meta property="og:image" content="%s%s">\n'
            '<meta name="theme-color" content="#0e1a25">\n'
            '<link rel="icon" href="assets/img/favicon.png" type="image/png">\n'
            '<link rel="preload" href="assets/fonts/jost-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="preload" href="assets/fonts/eb-garamond-latin.woff2" as="font" type="font/woff2" crossorigin>\n'
            '<link rel="stylesheet" href="assets/css/site.css?v=%s">\n'
            '<script>document.documentElement.classList.add("js")</script>\n%s%s\n</head>\n'
            '<body%s>\n<a class="skip" href="#main">Zum Inhalt springen</a>\n%s\n%s\n%s\n%s\n%s\n%s\n'
            '<script src="assets/js/site.js?v=%s" defer></script>\n</body>\n</html>\n') % (
        esc(title), esc(desc), canon, esc(title), esc(desc), DOMAIN, src(og_img, 1200), _ver('assets/css/site.css'), ld, extra_head, cls,
        pre if home else topbar(), header(file), mobile_menu(file), body, rail(), footer(), _ver('assets/js/site.js'))


def cta_band(title='Wir freuen uns auf Ihre Anfrage.', text=None, photo='laden', alt='Ladengeschäft von W. Pimperl in der Clemensstraße 65 mit grüner Beschriftung'):
    text = text or 'Rufen Sie an, schreiben Sie uns oder kommen Sie für einen Planungstermin in unser Büro mit Ausstellung.'
    return ('<section class="sec sec--white" aria-labelledby="cta-h"><div class="wrap contact-band">'
            '<div><h2 id="cta-h">%s</h2><p class="lead" style="margin-top:1.2rem">%s</p>'
            '<ul class="contact-list">'
            '<li>%s<span><a href="%s">%s</a><small>Telefonisch vormittags am besten erreichbar</small></span></li>'
            '<li>%s<span><a href="mailto:%s">%s</a><small>Wir melden uns zurück</small></span></li>'
            '<li>%s<span>%s, %s<small>Büro und Ausstellung in Schwabing</small></span></li></ul>'
            '<div class="btns">%s%s</div></div>'
            '<div class="contact-photo">%s</div></div></section>') % (
        esc(title), esc(text), ic('tel'), TEL_HREF, TEL, ic('mail'), MAIL, MAIL, ic('ort'), ADR1, ADR2,
        btn('Anfrage senden', 'kontakt.html#anfrage'), alink('Anfahrt', 'kontakt.html#anfahrt'),
        img(photo, alt, sizes='(max-width:1023px) 90vw, 40vw'))


def voices_slider(quotes, heading='Das sagen unsere Kunden'):
    vs = ''.join('<figure class="voice" aria-hidden="true">%s<blockquote><p style="margin:0">%s</p></blockquote><figcaption>%s</figcaption></figure>' % (stars(), esc(q), esc(n)) for q, n in quotes)
    dots = ''.join('<button type="button" aria-label="Stimme %d"></button>' % (i + 1) for i in range(len(quotes)))
    return ('<section class="sec sec--stone" aria-labelledby="voices-h"><div class="wrap voices" data-voices>'
            '<h2 id="voices-h" style="margin-bottom:2.4rem">%s</h2>'
            '<div class="voices__viewport" aria-live="polite">%s</div>'
            '<div class="voices__nav"><button class="round" type="button" data-prev aria-label="Vorherige Stimme">%s</button>'
            '<div class="dots">%s</div><button class="round" type="button" data-next aria-label="Nächste Stimme">%s</button></div>'
            '<p style="margin-top:2rem">%s</p></div></section>') % (esc(heading), vs, ic('zurueck'), dots, ic('pfeil'), alink('Alle Kundenstimmen', 'kundenstimmen.html'))


def people(lst):
    out = []
    for name, role, extra, pic in lst:
        if pic:
            fr = img(pic, 'Porträt ' + name, sizes='(max-width:720px) 45vw, 22vw')
        else:
            ini = ''.join(w[0] for w in name.split()[:2])
            fr = '<span class="initials" role="img" aria-label="Für %s liegt noch kein Foto vor">%s</span>' % (esc(name), esc(ini))
        out.append('<figure class="person"><div class="frame">%s</div><figcaption><b>%s</b><span>%s</span>%s</figcaption></figure>' % (
            fr, esc(name), esc(role), ('<p>%s</p>' % esc(extra)) if extra else ''))
    return '<div class="people">%s</div>' % ''.join(out)


def lightbox():
    return ('<dialog class="lightbox" id="lightbox" aria-label="Bildansicht"><div class="lightbox__in">'
            '<button class="x" type="button" data-close aria-label="Bildansicht schließen">%s</button>'
            '<figure><img src="" alt=""></figure>'
            '<div class="lightbox__bar"><p style="margin:0" data-cap></p><span data-count></span>'
            '<div class="arrows"><button type="button" data-lprev aria-label="Vorheriges Bild">%s</button><button type="button" data-lnext aria-label="Nächstes Bild">%s</button></div></div>'
            '</div></dialog>') % (ic('x'), ic('zurueck'), ic('pfeil'))


def other_services(current):
    idx = [l[0] for l in LEISTUNGEN].index(current)
    prev = LEISTUNGEN[idx - 1]
    nxt = LEISTUNGEN[(idx + 1) % len(LEISTUNGEN)]
    return ('<section class="sec--s" aria-label="Weitere Leistungsbereiche"><div class="wrap"><div class="pager">'
            '<a href="%s"><span>Vorheriger Bereich</span><b>%s</b></a><a href="%s"><span>Nächster Bereich</span><b>%s</b></a></div>'
            '<p style="margin-top:1.6rem;text-align:center">%s</p></div></section>') % (prev[0], esc(prev[1]), nxt[0], esc(nxt[1]), alink('Alle Leistungen im Überblick', 'leistungen.html'))
