"""Erzeugt alle Seiten der Website W. Pimperl Bad & Design.
Aufruf aus dem Projektordner: python3 -I _werkzeuge/build.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kern import ROOT, DOMAIN
import seiten_a as A, seiten_b as B

pages = {
    'index.html': A.index, 'leistungen.html': A.leistungen, 'badezimmer.html': A.badezimmer,
    'galerie.html': B.galerie, 'unternehmen.html': B.unternehmen, 'team.html': B.team,
    'partner-marken.html': B.partner, 'kundenstimmen.html': B.kundenstimmen, 'faq.html': B.faq,
    'jobs.html': B.jobs, 'downloads.html': B.downloads, 'kontakt.html': B.kontakt,
    'impressum.html': B.impressum, 'datenschutz.html': B.datenschutz, 'danke.html': B.danke, '404.html': B.fehler404,
}
for f in A.TECH:
    pages[f] = (lambda ff: (lambda: A.tech(ff)))(f)
for f, fn in pages.items():
    open(os.path.join(ROOT, f), 'w', encoding='utf-8').write(fn())
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for f in pages:
    if f in ('danke.html', '404.html'):
        continue
    sm.append('  <url><loc>%s%s</loc></url>' % (DOMAIN, '' if f == 'index.html' else f))
sm.append('</urlset>')
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write('\n'.join(sm) + '\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write('# Entwurf: vor dem Livegang "Disallow: /" entfernen\nUser-agent: *\nDisallow: /\n\nSitemap: %ssitemap.xml\n' % DOMAIN)
print(len(pages), 'Seiten erzeugt')
