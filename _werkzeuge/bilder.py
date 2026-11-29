"""Erzeugt optimierte Bildgrößen aus den Originaldateien der alten Website (_alt/img) per macOS-sips.
Aufruf: python3 -I _werkzeuge/bilder.py   (aus dem Projektordner)"""
import os, subprocess, json
SRC = '_alt/img'; OUT = 'assets/img'
# name: (quell-id, ext, breiten)
B = (700, 1200, 1920)
IMG = {
 # Projekte Bad
 'bad-eiche-1': ('i678d793f7a98b2c4','jpg',B), 'bad-eiche-2': ('ie5e12556d82bb160','jpg',B),
 'bad-eiche-3': ('i2bd15150a6515da1','jpg',B), 'bad-eiche-4': ('i10a4df95734eb061','jpg',B),
 'bad-glas-1': ('i511f80e0837809d8','jpg',B), 'bad-glas-2': ('i118020d53f6e724f','jpg',B), 'bad-glas-3': ('i864013dd0cd9bce5','jpg',B),
 'bad-fenster-1': ('i67ccc03981b3c7cf','jpg',B), 'bad-fenster-2': ('i321ea3d370172036','jpg',B), 'bad-fenster-3': ('if3d79b9908a4706c','jpg',B),
 # Heizung, Gas
 'fbh-1': ('i8b9ffe513994fb3d','jpg',B), 'fbh-2': ('i3148fc29e5a90377','jpg',B),
 'estrich-1': ('i0b66e24b13bdb447','jpg',B), 'estrich-2': ('i5d6a340ac3e57a94','jpg',B),
 'waermepumpe': ('iabea8b3579dc9957','jpg',B),
 'gastherme-junkers': ('i9cd498ed25f21937','png',(600,)), 'gastherme-vaillant': ('ie84bfb5cab2966b5','jpg',(600,)),
 # Betrieb
 'ausstellung': ('ibdf80b77a062e602','jpg',B), 'armaturenwand': ('i0ada36682fcb5693','jpg',B),
 'laden': ('ib9869ca0340b467d','jpg',B), 'team-gruppe': ('ie4449571c5f07c7e','jpg',B), 'team-breit': ('i17268bc8b7d0f714','jpg',B),
 'gen-gruender': ('i623b137c49deee2d','jpg',(700,1200)), 'gen-heute': ('ie6269a544281f9c1','jpg',(700,1200)),
 'award-buehne': ('icae8b3d205556fe9','jpg',B), 'award-trophaeen': ('i998c63138ef623ea','jpg',B), 'ehrenurkunde': ('i593086f981d65af8','jpg',(700,)),
 'tobi-1': ('iac77dd4d605cef04','jpg',(700,1200)), 'tobi-2': ('i06e413c152ecb863','jpg',(700,)), 'tobi-3': ('i8f277f6ff639ee27','jpg',(700,)),
 'ralf-25': ('i4c63a3018cbd9481','jpg',(700,)),
 # Teamleben
 'leben-1': ('ie063a40c00b9f87b','jpg',(700,1200)), 'leben-2': ('i38b0643266795972','jpg',(700,1200)), 'leben-3': ('i3d38a53572d6b95a','jpg',(700,1200)),
 'leben-4': ('i4149811c7711dd18','jpg',(700,)), 'leben-5': ('i008907a1a6d47de3','jpg',(700,)), 'leben-6': ('id77892d2293e02c3','jpg',(700,1200)),
 'leben-7': ('i26e82d39391990b8','jpg',(700,1200)), 'leben-8': ('i0052c26c5e579ed9','jpg',(700,)), 'leben-9': ('i3cc3f2cb8c7c1db3','jpg',(700,)),
 # Porträts
 'p-lucas': ('iaeb5fb8b780d3140','jpg',(480,960)), 'p-werner': ('ifa671d0c82ff5d28','jpg',(480,960)), 'p-heidi': ('i046a4bb529e57129','jpg',(480,960)),
 'p-julia': ('i44f1ec0a43a9cb4a','jpg',(480,960)), 'p-ralf': ('icd21c358272a2940','jpg',(480,960)), 'p-andreas': ('i074f5e7d84959f15','jpg',(480,960)),
 'p-baran': ('ib92703e0621ccabd','jpg',(480,960)), 'p-kassem': ('i775b605085c555d3','jpg',(500,)), 'p-yakoub': ('if25f0ed5090c5ec1','jpg',(480,960)),
 'p-dmitri': ('i899f2e3ff270d669','jpg',(480,960)), 'p-max': ('ic698ebe734aef20c','jpg',(480,960)), 'p-timo': ('i82c8c96f703d2325','jpg',(480,960)),
 'p-lukas': ('i94aae80d2fc26f6e','jpg',(500,)),
 # Siegel
 'siegel-shk-netzwerk': ('i91208a9fe9fdf34b','jpg',(480,)), 'siegel-barrierefrei': ('ic4b469e865bf006a','jpg',(300,)), 'siegel-innung': ('i6487b45823fa5e94','png',(300,)),
 # Marken
 'm-vaillant': ('ieb99d623cbf2b4d9','jpg',(360,)), 'm-buderus': ('i6ca4a0d550f3d1b9','png',(360,)), 'm-junkers-bosch': ('i641f6e88e9b55a0d','png',(360,)),
 'm-wolf': ('i73f6cf8362a259e7','png',(360,)), 'm-weishaupt': ('i9de4070573b87ea8','jpg',(360,)), 'm-ideal-standard': ('ib17147f141100588','jpg',(360,)),
 'm-ceraflex': ('i9e24f76744167a48','jpg',(360,)), 'm-hewi': ('i88afec5946319e90','png',(360,)), 'm-villeroy-boch': ('icc3ac3de482857cd','png',(360,)),
 'm-bette': ('i01106444ba4dfe2c','jpg',(360,)), 'm-geberit': ('i3b6424bd2eed4057','jpg',(360,)), 'm-grohe': ('ib24df56c42f55bf3','png',(360,)),
 'm-keuco': ('i409bc970a38ba8af','jpg',(360,)), 'm-hansa': ('icc5e4aae5322b4b7','jpg',(360,)), 'm-watercryst': ('ic9d05a77998c0e07','png',(360,)),
 'pa-elements': ('i24845195e4964915','png',(360,)), 'pa-guel-koc': ('ib32e8ff83ec7247b','png',(360,)), 'pa-stein': ('i3b4b8fe3ec15e0bb','png',(360,)), 'pa-alma': ('i93e038f20ac19773','png',(360,)),
}
def dims(p):
    o = subprocess.run(['sips','-g','pixelWidth','-g','pixelHeight',p],capture_output=True,text=True).stdout.split()
    return int(o[o.index('pixelWidth:')+1]), int(o[o.index('pixelHeight:')+1])
meta = {}
os.makedirs(OUT, exist_ok=True)
for name,(iid,ext,widths) in IMG.items():
    src = f'{SRC}/{iid}.{ext}'; w,h = dims(src); done=[]
    outext = 'png' if ext=='png' and (name.startswith(('m-','pa-','siegel'))) else 'jpg'
    for tw in widths:
        tw2 = min(tw, w)
        if done and tw2 <= done[-1]: continue
        dst = f'{OUT}/{name}-{tw2}.{outext}'
        if not os.path.exists(dst):
            cmd = ['sips','--resampleWidth',str(tw2),src,'--out',dst]
            if outext=='jpg': cmd[1:1] = ['-s','format','jpeg','-s','formatOptions','50']
            subprocess.run(cmd,capture_output=True)
        done.append(tw2)
    meta[name] = {'w':w,'h':h,'sizes':done,'ext':outext}
json.dump(meta, open('_werkzeuge/bilder.json','w'), indent=0)
print(len(meta),'Bilder')
