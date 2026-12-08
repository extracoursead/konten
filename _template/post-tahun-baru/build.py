# Selamat Tahun Baru 2027 (1 Jan 2027): satu gambar, latar kertas terang.
# Benda nyata: kalender meja Januari 2027 dengan tanggal 1 dilingkari dan tanggal 4 diberi catatan
# "semester genap mulai". Render: python3 build.py  (butuh Playwright + font di ../gf/)
import os
from playwright.sync_api import sync_playwright

NAME = '2027-01-01-selamat-tahun-baru'
CSS_FRAME = open('frame_style.css').read()
DEFS = open('defs.html').read()
FONTS = """
@font-face{font-family:'Plus Jakarta Sans';src:url('../gf/PlusJakartaSans.ttf');font-weight:200 800}
@font-face{font-family:'DM Serif Display';src:url('../gf/DMSerifDisplay-Regular.ttf')}
@font-face{font-family:'DM Serif Display';font-style:italic;src:url('../gf/DMSerifDisplay-Italic.ttf')}
@font-face{font-family:'Caveat';src:url('../gf/Caveat.ttf');font-weight:400 700}
"""
CSS = r"""
.slide.white{background:radial-gradient(ellipse 900px 800px at 30% 20%,#FFFFFF 0%,#FFFDF8 60%,#F6F1E6 100%)}
.kick{position:absolute;font-family:'Caveat';font-weight:700;color:#E8792B;transform:rotate(-3deg);transform-origin:left;white-space:nowrap}
.h{position:absolute;font-family:'DM Serif Display';color:#13294B;line-height:1.0}
.h i{color:#E8792B;font-style:italic}
.p{position:absolute;color:#4A5A73;font-weight:500;line-height:1.45}
.p b{color:#13294B;font-weight:800}
/* kalender meja */
.cal{position:absolute;left:470px;top:560px;width:540px;height:600px;transform:rotate(3deg)}
.cal .stand{position:absolute;left:-14px;right:-14px;bottom:-34px;height:70px;background:linear-gradient(#2A4774,#13294B);border-radius:10px;
  box-shadow:0 30px 50px -18px rgba(19,41,75,.55)}
.cal .sheet{position:absolute;inset:0;background:#FFFFFF;border-radius:14px;overflow:hidden;
  box-shadow:0 2px 0 rgba(0,0,0,.04),0 30px 60px -22px rgba(19,41,75,.45)}
.cal .sheet::after{content:"";position:absolute;inset:0;opacity:.45;mix-blend-mode:multiply;pointer-events:none;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .3 0 0 0 .08 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.cal .head{height:132px;background:#13294B;color:#fff;display:flex;align-items:flex-end;justify-content:space-between;padding:0 38px 22px}
.cal .head .m{font-family:'DM Serif Display';font-size:64px;line-height:1}
.cal .head .y{font-size:30px;font-weight:700;letter-spacing:4px;color:#DCE5F3}
.cal .rings{position:absolute;top:-22px;left:0;right:0;display:flex;justify-content:space-around;padding:0 70px;z-index:3}
.cal .rings b{width:16px;height:52px;border-radius:9px;background:linear-gradient(90deg,#7C8798,#E3E7EE 45%,#8E99AA)}
.cal .dow,.cal .grid{display:grid;grid-template-columns:repeat(7,1fr);padding:0 26px}
.cal .dow{margin-top:20px;font-size:20px;font-weight:800;color:#8FA3C4;text-align:center;letter-spacing:1px}
.cal .grid{row-gap:6px;margin-top:10px}
.cal .grid span{height:74px;display:flex;align-items:center;justify-content:center;font-size:31px;font-weight:600;color:#13294B;position:relative}
.cal .grid span.sun{color:#C45F17}
.cal .grid span.mark1::before{content:"";position:absolute;width:66px;height:62px;border:4px solid #E8792B;border-radius:50% 46% 52% 48%;transform:rotate(-8deg)}
.cal .grid span.mark4::after{content:"";position:absolute;left:14px;right:14px;bottom:14px;height:6px;background:#24408E;border-radius:4px;transform:rotate(-2deg)}
.note{position:absolute;font-family:'Caveat';font-weight:700;color:#24408E;line-height:1.05}
.sig{position:absolute;font-family:'Caveat';font-weight:700;color:#E8792B}
"""

days = ['', '', '', '', 1, 2, 3] + list(range(4, 32))
cells = []
for i, d in enumerate(days):
    cls = []
    if i % 7 == 6: cls.append('sun')
    if d == 1: cls.append('mark1')
    if d == 4: cls.append('mark4')
    cells.append(f'<span class="{" ".join(cls)}">{d}</span>')
cal = f'''<div class="cal">
<div class="stand"></div>
<div class="rings"><b></b><b></b><b></b><b></b><b></b></div>
<div class="sheet">
<div class="head"><div class="m">Januari</div><div class="y">2027</div></div>
<div class="dow"><span>SEN</span><span>SEL</span><span>RAB</span><span>KAM</span><span>JUM</span><span>SAB</span><span>MIN</span></div>
<div class="grid">{''.join(cells)}</div>
</div></div>'''

arrow = '''<svg style="position:absolute;left:200px;top:812px;width:320px;height:80px;overflow:visible;z-index:5" viewBox="0 0 320 80">
<path d="M6 40 C90 62 200 62 300 44" fill="none" stroke="#24408E" stroke-width="5" stroke-linecap="round"/>
<path d="M278 30 L304 44 L280 60" fill="none" stroke="#24408E" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
</svg>'''

body = f'''
<div class="kick" style="left:80px;top:190px;font-size:60px">1 Januari 2027</div>
<div class="h" style="left:76px;top:262px;font-size:118px">Selamat<br>Tahun Baru <i>2027</i></div>
<div class="p" style="left:80px;top:540px;width:360px;font-size:33px">Terima kasih sudah <b>belajar bersama kami</b> sepanjang 2026.</div>
<div class="note" style="left:80px;top:705px;font-size:50px;transform:rotate(-3deg)">Senin 4 Januari:<br>semester genap<br>mulai</div>
{arrow}
{cal}
<div class="sig" style="left:80px;top:1000px;font-size:46px;line-height:1.05;transform:rotate(-2deg)">dari kami<br>di ExtraCourse</div>
'''
slide = f'''<section class="slide white">
<div class="corner l"><b>Tahun Baru</b><br>1 Januari 2027</div>
<div class="tab"><img src="assets/compass.png" alt=""><div><div class="word">ExtraCourse</div><div class="sub">LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>
{body}
<div class="bar"><span><i><svg><use href="#i-wa"/></svg></i>0812-2069-3313</span><span><i><svg><use href="#i-ig"/></svg></i>@extracourse_</span><span><i><svg><use href="#i-pin"/></svg></i>Jogja</span></div>
</section>'''
html = f'<!doctype html><html lang="id"><head><meta charset="utf-8"><style>{FONTS}{CSS_FRAME}{CSS}</style></head><body>{DEFS}{slide}</body></html>'
open('slides.html', 'w').write(html)
os.makedirs('out', exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(viewport={'width': 1200, 'height': 1400})
    p.goto('file://' + os.path.abspath('slides.html')); p.evaluate('document.fonts.ready'); p.wait_for_timeout(800)
    p.query_selector('section.slide').screenshot(path=f'out/{NAME}.png')
    b.close()
print('ok')
