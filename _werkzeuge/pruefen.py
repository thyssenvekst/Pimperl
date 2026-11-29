"""Prüft alle Seiten: interne Links und Anker, Bilder/srcset, eine h1, Überschriftenfolge, alt, Meta."""
import os, re, sys, glob
from html.parser import HTMLParser
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class P(HTMLParser):
    def __init__(s): super().__init__(); s.ids=set(); s.links=[]; s.imgs=[]; s.heads=[]; s.meta={}; s.title=0; s.lang=None; s.labels=set(); s.inputs=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if 'id' in a: s.ids.add(a['id'])
        if t=='html': s.lang=a.get('lang')
        if t=='a' and a.get('href'): s.links.append(a['href'])
        if t in ('link','script') and (a.get('href') or a.get('src')): s.links.append(a.get('href') or a.get('src'))
        if t=='img': s.imgs.append(a)
        if t in ('button',) and a.get('data-full'): s.links.append(a['data-full'])
        if re.match(r'h[1-6]$',t): s.heads.append(int(t[1]))
        if t=='meta' and a.get('name'): s.meta[a['name']]=a.get('content','')
        if t=='title': s.title+=1
        if t=='label' and a.get('for'): s.labels.add(a['for'])
        if t in ('input','textarea','select') and a.get('type') not in ('hidden','radio','checkbox'): s.inputs.append(a.get('id'))
pages={}; bad=[]
for f in sorted(glob.glob(os.path.join(ROOT,'*.html'))):
    p=P(); p.feed(open(f,encoding='utf-8').read()); pages[os.path.basename(f)]=p
for name,p in pages.items():
    if p.heads.count(1)!=1: bad.append(f'{name}: {p.heads.count(1)} h1')
    for a,b in zip(p.heads,p.heads[1:]):
        if b>a+1: bad.append(f'{name}: Überschrift springt h{a}->h{b}'); break
    if not p.meta.get('description'): bad.append(f'{name}: keine description')
    if p.title!=1 or p.lang!='de': bad.append(f'{name}: title/lang')
    for i in p.inputs:
        if i and i not in p.labels and i!='f-web': bad.append(f'{name}: Feld ohne label {i}')
    for im in p.imgs:
        if 'alt' not in im: bad.append(f'{name}: img ohne alt {im.get("src")}')
        for u in [im.get('src','')]+[x.strip().split(' ')[0] for x in im.get('srcset','').split(',') if x.strip()]:
            if u and not u.startswith(('http','data:')) and not os.path.exists(os.path.join(ROOT,u.split('?')[0])): bad.append(f'{name}: Bild fehlt {u}')
    for l in p.links:
        if l.startswith(('http','mailto:','tel:','javascript')): continue
        path,_,frag=l.partition('#'); path=path.split('?')[0]
        target=path or name
        if path and not os.path.exists(os.path.join(ROOT,path)): bad.append(f'{name}: Link tot {l}'); continue
        if frag and target.endswith('.html') and frag not in pages.get(target,P()).ids: bad.append(f'{name}: Anker fehlt {l}')
print(len(pages),'Seiten geprüft'); print('\n'.join(sorted(set(bad))) or 'keine Fehler')
ext=sorted({l for p in pages.values() for l in p.links if l.startswith('http')})
print('Externe Links:', len(ext)); print('\n'.join(ext))
