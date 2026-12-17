# Story IG 5 Jan 2027: Isra Mikraj 1448 H. 1080x1920, navy. Jendela lengkung, langit malam potongan kertas.
import os,random,math
from playwright.sync_api import sync_playwright
random.seed(27)
A="M190 1210 V760 C190 560 380 470 540 330 C700 470 890 560 890 760 V1210 Z"
def inset(k): # lengkung lebih kecil dari pusat (540,800)
    import re
    n=[float(x) for x in re.findall(r'[\d.]+',A)]
    s=lambda x:540+(x-540)*k; t=lambda y:1210-(1210-y)*k
    return f"M{s(190)} 1210 V{t(760)} C{s(190)} {t(560)} {s(380)} {t(470)} 540 {t(330)} C{s(700)} {t(470)} {s(890)} {t(560)} {s(890)} {t(760)} V1210 Z"
st=''
pts=[]
while len(pts)<46:
    x,y=random.randint(230,850),random.randint(420,960)
    if math.hypot(x-620,y-685)<130 or any(math.hypot(x-a,y-b)<42 for a,b in pts): continue
    pts.append((x,y)); r=random.choice([2,2.5,3,4]); st+=f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFDF8" opacity="{random.choice([.5,.7,.9])}"/>'
def dome(x,y,w): return f'M{x-w} {y} C{x-w*1.12} {y-w*.75} {x-w*.35} {y-w*1.05} {x} {y-w*1.5} C{x+w*.35} {y-w*1.05} {x+w*1.12} {y-w*.75} {x+w} {y} Z'
def minar(x,b,h,w): return f'M{x-w} {b} V{b-h} H{x-w-8} V{b-h-16} H{x-w+3} V{b-h-60} L{x} {b-h-120} L{x+w-3} {b-h-60} V{b-h-16} H{x+w+8} V{b-h} H{x+w} V{b} Z'
win=lambda x,y,w=15,h=44:f'<path d="M{x-w} {y} V{y-h*.6} Q{x-w} {y-h} {x} {y-h*1.2} Q{x+w} {y-h} {x+w} {y-h*.6} V{y} Z" fill="#F3B37A"/>'
svg=f'''<svg viewBox="0 0 1080 1920" width=1080 height=1920><defs>
<filter id=s x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=0 dy=14 stdDeviation=14 flood-color="#050D1C" flood-opacity=".6"/></filter>
<filter id=g><feTurbulence type=fractalNoise baseFrequency=".8" numOctaves=3 /><feColorMatrix values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .5 -.12"/></filter>
<linearGradient id=n gradientUnits=userSpaceOnUse x1=0 y1=450 x2=0 y2=1130><stop offset=0 stop-color="#0B1A33"/><stop offset=.5 stop-color="#274B80"/><stop offset=1 stop-color="#8FABD3"/></linearGradient>
<clipPath id=c><path d="{inset(.86)}"/></clipPath></defs>
<path d="{A}" fill="#FFFDF8" filter="url(#s)"/><path d="{inset(.93)}" fill="#DCE5F3" filter="url(#s)"/>
<g clip-path="url(#c)"><rect width=1080 height=1920 fill="url(#n)"/>{st}
<path d="M665 560 A82 82 0 1 0 735 686 A70 70 0 1 1 665 560 Z" fill="#FFFDF8" transform="translate(-45 40) rotate(8 665 640)" filter="url(#s)"/>
<path d="M150 1075 Q330 1000 520 1050 T930 1020 V1230 H150 Z" fill="#6586B8" filter="url(#s)"/>
<g fill="#17325C" filter="url(#s)"><path d="{minar(318,1230,250,17)}"/><path d="{minar(762,1230,250,17)}"/><path d="{dome(540,1065,108)}"/><path d="{dome(405,1112,48)}"/><path d="{dome(675,1112,48)}"/><path d="M345 1110 H735 V1230 H345 Z"/><path d="M432 1063 H648 V1112 H432 Z"/><rect x=537 y=870 width=6 height=40 /></g>
{win(540,1200,24,70)}{win(455,1190)}{win(625,1190)}{win(385,1190)}{win(695,1190)}
<path d="M150 1188 Q400 1168 560 1186 T930 1178 V1230 H150 Z" fill="#13294B"/></g>
<rect x=160 y=1208 width=760 height=30 rx=5 fill="#FFFDF8" filter="url(#s)"/>
<rect width=1080 height=1920 filter="url(#g)" opacity=".16" style="mix-blend-mode:overlay"/></svg>'''
html=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:DM;src:url(dm.woff2)}}@font-face{{font-family:DM;font-style:italic;src:url(dmi.woff2)}}@font-face{{font-family:PJ;src:url(pj.woff2);font-weight:200 800}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;background:radial-gradient(ellipse 900px 1000px at 50% 42%,#1F3F70,#13294B 72%);position:relative;font-family:PJ;color:#fff;text-align:center}}body>*{{position:absolute}}svg{{left:0;top:0}}
.tab{{top:0;left:50%;transform:translateX(-50%);background:#fff;border-bottom:6px solid #E8792B;border-radius:0 0 34px 34px;padding:100px 46px 18px 40px;display:flex;align-items:center;gap:18px;color:#13294B;text-align:left}}.tab img{{height:84px}}.tab b{{font:400 50px/1 DM;display:block}}.tab small{{font-size:15px;font-weight:700;letter-spacing:3px;color:#E8792B;display:block;margin-top:8px;white-space:nowrap}}
.a{{left:0;right:0;top:1290px;font-size:36px;font-weight:600;color:#DCE5F3}}.h{{left:0;right:0;top:1342px;font:400 120px/1.02 DM}}.h i{{color:#F3A15F}}.b{{left:0;right:0;top:1476px;font-size:37px;font-weight:600}}.d{{left:0;right:0;top:1538px;font-size:29px;font-weight:500;color:#B5C4DC}}</style>
{svg}<div class=tab><img src=compass.png><div><b>ExtraCourse</b><small>LES PRIVAT SD · SMP · SMA · UMUM</small></div></div>
<div class=a>Selamat memperingati</div><div class=h>Isra <i>Mikraj</i></div><div class=b>Nabi Muhammad SAW</div><div class=d>27 Rajab 1448 H &nbsp;·&nbsp; Selasa, 5 Januari 2027</div>'''
open('p.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath('p.html'));g.wait_for_timeout(500);g.screenshot(path='2027-01-05-isra-mikraj-story.png');b.close()
