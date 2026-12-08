# IG 6 Jan 2027: Pendaftaran semester genap dibuka (bahan iklan A). Carousel 5 slide, latar putih (terang).
# Benda nyata: formulir pendaftaran di papan klip, dicentang pulpen biru. Isi mengikuti extracourse.id
# (program, tarif per 90 menit, cara les, ganti guru tanpa biaya). Render: python3 build.py
import os
from playwright.sync_api import sync_playwright

NAME = '2027-01-06-pendaftaran-semester-genap'
CSS_FRAME = open('frame_style.css').read()
DEFS = open('defs.html').read()
FONTS = """
@font-face{font-family:'Plus Jakarta Sans';src:url('../gf/PlusJakartaSans.ttf');font-weight:200 800}
@font-face{font-family:'DM Serif Display';src:url('../gf/DMSerifDisplay-Regular.ttf')}
@font-face{font-family:'DM Serif Display';font-style:italic;src:url('../gf/DMSerifDisplay-Italic.ttf')}
@font-face{font-family:'Caveat';src:url('../gf/Caveat.ttf');font-weight:400 700}
"""
CSS = r"""
.slide.white{background:radial-gradient(ellipse 900px 800px at 30% 20%,#FFFFFF 0%,#FFFDF8 60%,#F4EFE4 100%)}
.kick{position:absolute;font-family:'Caveat';font-weight:700;color:#E8792B;transform:rotate(-3deg);transform-origin:left;white-space:nowrap}
.h{position:absolute;font-family:'DM Serif Display';color:#13294B;line-height:1.0}
.h i{color:#E8792B}
.p{position:absolute;color:#4A5A73;font-weight:500;line-height:1.45}
.p b{color:#13294B;font-weight:800}
.board{position:absolute;background:#B07D4F;border-radius:24px;box-shadow:0 34px 50px -20px rgba(30,35,50,.5),inset 0 2px 0 rgba(255,255,255,.25),inset 0 -6px 12px rgba(0,0,0,.25)}
.board::before{content:"";position:absolute;inset:0;border-radius:inherit;opacity:.55;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='400'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.004 .09' numOctaves='3' seed='4'/%3E%3CfeColorMatrix values='0 0 0 0 .35 0 0 0 0 .2 0 0 0 0 .08 0 0 0 .6 0'/%3E%3C/filter%3E%3Crect width='400' height='400' filter='url(%23n)'/%3E%3C/svg%3E")}
.form{position:absolute;left:30px;right:30px;top:64px;bottom:30px;background:#FFFFFF;box-shadow:0 3px 6px rgba(0,0,0,.18);padding:56px 44px 0}
.form::after{content:"";position:absolute;inset:0;pointer-events:none;opacity:.45;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .3 0 0 0 .07 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.metal{position:absolute;left:50%;top:-24px;width:280px;height:96px;margin-left:-140px;border-radius:16px 16px 24px 24px;z-index:3;
 background:linear-gradient(180deg,#F4F6F8 0%,#C3CAD3 45%,#8C96A3 100%);box-shadow:0 10px 14px -6px rgba(0,0,0,.45),inset 0 2px 0 #fff}
.ftitle{font-weight:800;font-size:26px;letter-spacing:3px;color:#13294B;text-align:center}
.fsub{font-size:19px;font-weight:600;color:#8FA3C4;text-align:center;margin-top:6px}
.frow{margin-top:30px;border-top:2px solid #E3E9F3;padding-top:22px}
.flab{font-size:19px;font-weight:800;letter-spacing:2px;color:#8FA3C4}
.opts{display:flex;flex-wrap:wrap;gap:14px 30px;margin-top:14px}
.opt{display:flex;align-items:center;gap:12px;font-size:28px;font-weight:600;color:#13294B}
.opt .bx{width:34px;height:34px;border:3px solid #13294B;border-radius:6px;position:relative;flex:none}
.opt .bx svg{position:absolute;left:-6px;top:-14px;width:52px;height:52px;overflow:visible}
.card{position:absolute;background:#fff;border-radius:22px;box-shadow:0 2px 0 rgba(0,0,0,.04),0 26px 44px -24px rgba(19,41,75,.45);padding:40px 44px}
.card h3{font-family:'DM Serif Display';font-weight:400;font-size:58px;color:#13294B;line-height:1}
.card .lv{display:flex;flex-wrap:wrap;gap:12px;margin-top:22px}
.card .lv span{background:#DCE5F3;color:#13294B;font-weight:700;font-size:26px;border-radius:40px;padding:10px 22px}
.card .lv span.o{background:#FCE3CF;color:#C45F17}
.li{position:absolute;left:90px;right:90px;display:flex;gap:30px;align-items:flex-start}
.li .n{flex:none;width:78px;height:78px;border-radius:50%;background:#13294B;color:#fff;font-family:'DM Serif Display';font-size:44px;display:flex;align-items:center;justify-content:center}
.li .t{font-size:34px;line-height:1.35;color:#4A5A73;font-weight:500;padding-top:6px}
.li .t b{color:#13294B;font-weight:800}
.price{position:absolute;left:90px;right:90px;display:flex;align-items:baseline;justify-content:space-between;border-bottom:3px dashed #C9D3E3;padding:24px 4px}
.price .lv{font-size:40px;font-weight:700;color:#13294B}
.price .lv small{display:block;font-size:24px;font-weight:600;color:#8FA3C4;margin-top:4px}
.price .rp{font-family:'DM Serif Display';font-size:72px;color:#13294B}
.note{position:absolute;font-family:'Caveat';font-weight:700;color:#24408E;line-height:1.05}
.sticky{position:absolute;background:#FFE07A;box-shadow:0 2px 0 rgba(0,0,0,.05),0 22px 40px -14px rgba(10,20,40,.45),inset 0 -30px 40px -30px rgba(0,0,0,.12);padding:26px 30px}
.btn{position:absolute;display:inline-flex;align-items:center;gap:22px;background:#E8792B;color:#fff;border-radius:22px;padding:26px 40px;font-weight:800;font-size:56px}
.btn svg{width:62px;height:62px}
"""
TICK = '<svg viewBox="0 0 52 52"><path d="M8 28 L21 42 L48 6" fill="none" stroke="#24408E" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def opt(label, on=False): return f'<div class="opt"><div class="bx">{TICK if on else ""}</div>{label}</div>'
BAR = '<div class="bar"><span><i><svg><use href="#i-wa"/></svg></i>0812-2069-3313</span><span><i><svg><use href="#i-ig"/></svg></i>@extracourse_</span><span><i><svg><use href="#i-pin"/></svg></i>Jogja</span></div>'
TAB = '<div class="tab"><img src="assets/compass.png" alt=""><div><div class="word">ExtraCourse</div><div class="sub">LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>'
def slide(i, body):
    return f'<section class="slide white"><div class="corner l"><b>Pendaftaran</b><br>Semester genap</div><div class="corner r">{i} / 5</div>{TAB}{body}{BAR}</section>'

s1 = f'''
<div class="kick" style="left:80px;top:190px;font-size:58px">semester genap mulai 4 Januari 2027</div>
<div class="h" style="left:76px;top:262px;font-size:94px">Pendaftaran semester<br><i>genap dibuka</i></div>
<div class="board" style="left:230px;top:500px;width:740px;height:680px;transform:rotate(-2.5deg)"><div class="metal"></div><div class="form">
 <div class="ftitle">FORMULIR PENDAFTARAN</div><div class="fsub">Contoh pengisian</div>
 <div class="frow"><div class="flab">JENJANG</div><div class="opts">{opt("SD")}{opt("SMP",True)}{opt("SMA/SMK")}{opt("Umum")}</div></div>
 <div class="frow"><div class="flab">MATA PELAJARAN</div><div class="opts">{opt("Bahasa Inggris",True)}{opt("Matematika",True)}</div></div>
 <div class="frow"><div class="flab">TEMPAT LES</div><div class="opts">{opt("Guru ke rumah",True)}{opt("Online")}</div></div>
</div></div>
<div class="note" style="left:70px;top:900px;font-size:48px;transform:rotate(-6deg);width:160px">geser<br>untuk<br>detail &rarr;</div>
'''
s2 = f'''
<div class="kick" style="left:80px;top:190px;font-size:56px">pilih mapel dan jenjang</div>
<div class="h" style="left:76px;top:262px;font-size:92px">Dua mapel utama,<br><i>SD sampai SMA/SMK</i></div>
<div class="card" style="left:80px;right:80px;top:520px;height:250px"><h3>Bahasa Inggris</h3><div class="lv"><span>SD</span><span>SMP/MTs</span><span>SMA/SMK</span><span class="o">TOEFL</span><span class="o">Persiapan TKA</span></div></div>
<div class="card" style="left:80px;right:80px;top:810px;height:250px"><h3>Matematika</h3><div class="lv"><span>SD</span><span>SMP/MTs</span><span>SMA/SMK</span><span class="o">Persiapan TKA</span></div></div>
<div class="p" style="left:86px;top:1100px;width:900px;font-size:32px">Guru <b>datang ke rumah</b> di Jogja dan sekitarnya, atau <b>online</b> dari mana saja. IPA SD–SMP sesuai ketersediaan guru.</div>
'''
s3 = '''
<div class="kick" style="left:80px;top:190px;font-size:56px">cara les di ExtraCourse</div>
<div class="h" style="left:76px;top:262px;font-size:96px">Satu anak,<br><i>satu guru</i></div>
<div class="li" style="top:530px"><div class="n">1</div><div class="t"><b>90 menit</b> per pertemuan. Jadwal dan berapa kali seminggu disepakati bersama keluarga.</div></div>
<div class="li" style="top:690px"><div class="n">2</div><div class="t">Kelas <b>privat</b>, atau kelompok kecil paling banyak 4 anak dengan jenjang yang sama.</div></div>
<div class="li" style="top:850px"><div class="n">3</div><div class="t">Guru melapor <b>setiap pertemuan</b>. Orang tua menerima laporan bulanan lewat <b>Portal Orang Tua</b>.</div></div>
<div class="li" style="top:1010px"><div class="n">4</div><div class="t">Bayar <b>di akhir bulan</b>, sesuai pertemuan yang benar-benar terlaksana.</div></div>
'''
s4 = '''
<div class="kick" style="left:80px;top:190px;font-size:56px">biaya per pertemuan (90 menit)</div>
<div class="h" style="left:76px;top:262px;font-size:96px">Jelas dari awal,<br><i>dibayar belakangan</i></div>
<div class="price" style="top:520px"><div class="lv">SD</div><div class="rp">Rp60.000</div></div>
<div class="price" style="top:650px"><div class="lv">SMP/MTs</div><div class="rp">Rp70.000</div></div>
<div class="price" style="top:780px"><div class="lv">SMA/SMK<small>termasuk persiapan TKA</small></div><div class="rp">Rp75.000</div></div>
<div class="p" style="left:94px;top:940px;width:520px;font-size:28px">TOEFL dan kelas untuk mahasiswa atau umum: tanya lewat WA.</div>
<div class="sticky" style="left:630px;top:920px;width:370px;height:270px;transform:rotate(4deg)"><div class="note" style="position:static;font-size:42px">Anak kurang cocok?<br>Boleh <span style="color:#C8302A">ganti guru</span>,<br>tanpa biaya tambahan.</div></div>
'''
s5 = '''
<div class="kick" style="left:80px;top:190px;font-size:56px">cara daftar</div>
<div class="h" style="left:76px;top:262px;font-size:96px">Mulai dari<br><i>satu chat WA</i></div>
<div class="li" style="top:520px"><div class="n">1</div><div class="t"><b>Ceritakan kebutuhan anak</b>: jenjang, mapel, dan waktu yang memungkinkan.</div></div>
<div class="li" style="top:680px"><div class="n">2</div><div class="t">Kami <b>cocokkan guru dan jadwal</b>, lalu Bapak/Ibu mengisi formulir pendaftaran.</div></div>
<div class="li" style="top:840px"><div class="n">3</div><div class="t"><b>Les dimulai.</b> Laporan belajar dan tagihan datang di akhir bulan.</div></div>
<div class="btn" style="left:90px;top:1020px"><svg><use href="#i-wa"/></svg>0812-2069-3313</div>
<div class="p" style="left:96px;top:1150px;font-size:32px;font-weight:700;color:#13294B">extracourse.id</div>
'''
slides = [s1, s2, s3, s4, s5]
html = '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + FONTS + CSS_FRAME + CSS + '</style></head><body>' + DEFS + ''.join(slide(i+1, s) for i, s in enumerate(slides)) + '</body></html>'
open('slides.html', 'w').write(html)
os.makedirs('out', exist_ok=True)
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(viewport={'width': 1200, 'height': 1400})
    p.goto('file://' + os.path.abspath('slides.html')); p.evaluate('document.fonts.ready'); p.wait_for_timeout(800)
    for i, el in enumerate(p.query_selector_all('section.slide')):
        el.screenshot(path=f'out/{NAME}-{i+1:02d}.png')
    b.close()
print('ok')

# ---- versi status WA (1080x1920) ----
sw = f'''<section class="slide white" style="height:1920px">{TAB}
<div class="kick" style="left:80px;top:250px;font-size:62px">semester genap mulai 4 Januari 2027</div>
<div class="h" style="left:76px;top:330px;font-size:104px">Pendaftaran<br>semester genap<br><i>dibuka</i></div>
<div class="board" style="left:200px;top:760px;width:740px;height:500px;transform:rotate(-2.5deg)"><div class="metal"></div><div class="form">
 <div class="ftitle">FORMULIR PENDAFTARAN</div><div class="fsub">Contoh pengisian</div>
 <div class="frow"><div class="flab">MATA PELAJARAN</div><div class="opts">{opt("Bahasa Inggris",True)}{opt("Matematika",True)}</div></div>
 <div class="frow"><div class="flab">TEMPAT LES</div><div class="opts">{opt("Guru ke rumah",True)}{opt("Online")}</div></div>
</div></div>
<div class="p" style="left:86px;top:1360px;width:900px;font-size:40px">Les privat <b>SD · SMP · SMA/SMK</b> di Jogja, mulai <b>Rp60.000</b> per 90 menit. Bayar di akhir bulan.</div>
<div class="btn" style="left:86px;top:1560px"><svg><use href="#i-wa"/></svg>0812-2069-3313</div>
<div class="p" style="left:92px;top:1690px;font-size:36px;font-weight:700;color:#13294B">extracourse.id</div>
</section>'''
html2 = '<!doctype html><html lang="id"><head><meta charset="utf-8"><style>' + FONTS + CSS_FRAME + CSS + '</style></head><body>' + DEFS + sw + '</body></html>'
open('slides.html', 'w').write(html2)
with sync_playwright() as pw:
    b = pw.chromium.launch(); p = b.new_page(viewport={'width': 1200, 'height': 2000})
    p.goto('file://' + os.path.abspath('slides.html')); p.evaluate('document.fonts.ready'); p.wait_for_timeout(800)
    p.query_selector('section.slide').screenshot(path=f'out/{NAME}-status-wa.png')
    b.close()
print('ok wa')
