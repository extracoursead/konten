# Story IG 5 Jan 2027: Isra Mikraj 1448 H. 1080x1920, gambar penuh sampai tepi; teks di y 250-1580.
import os,random,math
from playwright.sync_api import sync_playwright
random.seed(11)
def arch(m,top): # m = jarak dari sisi layar
    l,r=m,1080-m; s=top+560
    return f"M{l} 2000 V{s} C{l} {top+330} {540-(540-m)*.42} {top+190} 540 {top} C{540+(540-m)*.42} {top+190} {r} {top+330} {r} {s} V2000 Z"
st='';pts=[]
_n=0
while len(pts)<44 and _n<60000:
    _n+=1
    x,y=random.randint(125,955),random.randint(380,1250)
    if math.hypot(x-540,y-600)<130 or (690<y<1110 and 150<x<930) or (y>1120 and 330<x<750) or (y>1120 and (x<270 or x>810)) or abs(x-540)>(y-382)*.95-40 or any(math.hypot(x-a,y-b)<48 for a,b in pts): continue
    pts.append((x,y)); st+=f'<circle cx="{x}" cy="{y}" r="{random.choice([2,3,3.5,4.5])}" fill="#FFFDF8" opacity="{random.choice([.5,.7,.95])}"/>'
def dome(x,y,w): return f'M{x-w} {y} C{x-w*1.12} {y-w*.75} {x-w*.35} {y-w*1.05} {x} {y-w*1.5} C{x+w*.35} {y-w*1.05} {x+w*1.12} {y-w*.75} {x+w} {y} Z'
def minar(x,b,h,w): return f'M{x-w} {b} V{b-h} H{x-w-13} V{b-h-24} H{x-w+5} V{b-h-100} L{x} {b-h-200} L{x+w-5} {b-h-100} V{b-h-24} H{x+w+13} V{b-h} H{x+w} V{b} Z'
win=lambda x,y,w,h:f'<path d="M{x-w} {y} V{y-h*.6} Q{x-w} {y-h} {x} {y-h*1.2} Q{x+w} {y-h} {x+w} {y-h*.6} V{y} Z" fill="#F3B37A"/>'
svg=f'''<svg viewBox="0 0 1080 1920" width=1080 height=1920><defs>
<filter id=s x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx=0 dy=10 stdDeviation=18 flood-color="#071226" flood-opacity=".65"/></filter>
<linearGradient id=n gradientUnits=userSpaceOnUse x1=0 y1=350 x2=0 y2=1500><stop offset=0 stop-color="#0B1A33"/><stop offset=.5 stop-color="#1E3E70"/><stop offset=1 stop-color="#86A3CE"/></linearGradient><clipPath id=c><path d="{arch(92,382)}"/></clipPath></defs>
<rect width=1080 height=1920 fill="#13294B"/><path d="{arch(34,300)}" fill="#FFFDF8" filter="url(#s)"/><path d="{arch(62,342)}" fill="#DCE5F3" filter="url(#s)"/>
<g clip-path="url(#c)"><rect width=1080 height=1920 fill="url(#n)"/>{st}
<path d="M540 514 A86 86 0 1 0 613 646 A73 73 0 1 1 540 514 Z" fill="#FFFDF8" transform="rotate(8 540 600)" filter="url(#s)"/>
<path d="M0 1500 Q280 1390 560 1470 T1080 1420 V1920 H0 Z" fill="#6586B8"/>
<g transform="translate(0 72)"><g fill="#17325C" filter="url(#s)"><path d="{minar(196,1920,560,27)}"/><path d="{minar(884,1920,560,27)}"/><path d="{dome(540,1470,172)}"/><path d="{dome(330,1570,76)}"/><path d="{dome(750,1570,76)}"/><path d="M372 1466 H708 V1570 H372 Z"/><path d="M196 1566 H884 V1848 H196 Z"/><rect x=535 y=1150 width=10 height=70 /></g>
{win(540,1790,44,130)}{win(405,1780,27,88)}{win(675,1780,27,88)}{win(298,1780,27,88)}{win(782,1780,27,88)}
</g><rect x=0 y=1848 width=1080 height=24 fill="#DCE5F3"/><rect x=0 y=1872 width=1080 height=24 fill="#B4C6E2"/><rect x=0 y=1896 width=1080 height=24 fill="#8FA9D0"/></g></svg>'''
html=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:DM;src:url(dm.woff2)}}@font-face{{font-family:DM;font-style:italic;src:url(dmi.woff2)}}@font-face{{font-family:PJ;src:url(pj.woff2);font-weight:200 800}}
*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;overflow:hidden;position:relative;font-family:PJ;color:#fff;text-align:center}}body>*{{position:absolute}}svg{{left:0;top:0}}
.tab{{top:150px;left:50%;transform:translateX(-50%);background:#fff;border-bottom:5px solid #E8792B;border-radius:24px;padding:14px 34px 12px 28px;display:flex;align-items:center;gap:18px;color:#13294B;text-align:left;box-shadow:0 10px 30px rgba(0,0,0,.3)}}.tab img{{height:70px}}.tab b{{font:400 44px/1 DM;display:block}}.tab small{{font-size:14px;font-weight:700;letter-spacing:2.2px;color:#E8792B;display:block;margin-top:8px;white-space:nowrap}}
.t{{left:0;right:0}}</style>
{svg}<div class=tab><img src=compass.png><div><b>ExtraCourse</b><small>LES PRIVAT SD · SMP · SMA · UMUM</small></div></div>
<div class=t style="top:730px;font-size:40px;font-weight:600;color:#DCE5F3">Selamat memperingati</div><div class=t style="top:788px;font:400 148px/1 DM">Isra <i style="color:#F3A15F">Mikraj</i></div><div class=t style="top:954px;font-size:42px;font-weight:700">Nabi Muhammad SAW</div><div class=t style="top:1020px;font-size:32px;font-weight:600;color:#DCE5F3">27 Rajab 1448 H &nbsp;·&nbsp; Selasa, 5 Januari 2027</div>'''
open('p.html','w').write(html)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('file://'+os.path.abspath('p.html'));g.wait_for_timeout(500);g.screenshot(path='2027-01-05-isra-mikraj-story.png');b.close()
