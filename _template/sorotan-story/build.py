# Sorotan story profil (Biaya, Cara daftar, Guru, Portal Orang Tua): 4 sampul + 8 story, 1080x1920.
# Isi mengikuti extracourse.id (17 Des 2026). Teks penting di antara y 250 dan y 1580 (aman dari tombol Instagram).
import os
from playwright.sync_api import sync_playwright
CSS='''
@font-face{font-family:PJ;src:url(pj.woff2);font-weight:200 800}@font-face{font-family:DM;src:url(dm.woff2)}@font-face{font-family:DM;font-style:italic;src:url(dmi.woff2)}@font-face{font-family:CV;src:url(cv.woff2);font-weight:400 700}
*{box-sizing:border-box;margin:0;padding:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:PJ;color:#13294B}
.paper{background:radial-gradient(ellipse 900px 1000px at 30% 25%,#fff 0%,#FFFDF8 60%,#F4EFE4 100%)}.sky{background:#DCE5F3}.navy{background:#13294B;color:#fff}
body>*{position:absolute}
.tab{top:0;left:50%;transform:translateX(-50%);background:#fff;border-bottom:6px solid #E8792B;border-radius:0 0 34px 34px;padding:110px 46px 18px 40px;display:flex;align-items:center;gap:18px;box-shadow:0 10px 30px rgba(19,41,75,.14);color:#13294B}
.tab img{height:84px}.tab b{font:400 50px/1 DM;display:block}.tab small{font-size:15px;font-weight:700;letter-spacing:3px;color:#E8792B;display:block;margin-top:8px;white-space:nowrap}
.k{left:84px;top:300px;font:700 60px/1 CV;color:#E8792B;transform:rotate(-3deg);transform-origin:left;white-space:nowrap}
.h{left:80px;right:60px;top:380px;font:400 104px/1.02 DM}.h i{color:#E8792B}
.cta{left:80px;right:80px;top:1440px;height:120px;background:#E8792B;border-radius:26px;color:#fff;font-weight:800;font-size:46px;display:flex;align-items:center;justify-content:center;gap:22px;box-shadow:0 18px 30px -16px rgba(19,41,75,.5)}.cta svg{width:58px;height:58px}
.p{left:84px;right:84px;font-size:38px;line-height:1.42;font-weight:500;color:#4A5A73}.p b{font-weight:800;color:#13294B}.navy .p{color:#C9D6EA}.navy .p b{color:#fff}
.obj{background:#fff;box-shadow:0 3px 0 rgba(0,0,0,.04),0 34px 50px -24px rgba(19,41,75,.5)}
.rc{left:90px;right:90px;top:560px;padding:44px 54px 30px;clip-path:none}
.rc:after{content:"";position:absolute;left:0;right:0;bottom:-21px;height:22px;background:linear-gradient(135deg,#fff 50%,transparent 50%) 0 0/30px 22px,linear-gradient(225deg,#fff 50%,transparent 50%) 0 0/30px 22px}
.rt{display:flex;justify-content:space-between;font-size:24px;font-weight:800;letter-spacing:3px;color:#5F7394;border-bottom:3px dashed #C9D3E3;padding-bottom:22px}
.r{display:flex;justify-content:space-between;align-items:center;padding:17px 0;border-bottom:2px solid #E9EEF6;font-size:40px;font-weight:700}.r small{display:block;font-size:25px;font-weight:600;color:#5F7394}.r em{font:400 62px/1 DM}
.r:last-child{border:0}
.st{left:84px;right:84px;display:flex;gap:34px;align-items:center}.n{flex:none;width:96px;height:96px;border-radius:50%;background:#13294B;color:#fff;font:400 54px/96px DM;text-align:center}.st div:last-child{font-size:38px;line-height:1.35;font-weight:500;color:#4A5A73}.st b{display:block;font-size:45px;font-weight:800;color:#13294B}.navy .n{background:#E8792B}.navy .st b{color:#fff}.navy .st div:last-child{color:#C9D6EA}
.bd{width:430px;height:270px;border-radius:26px;padding:78px 30px 0;text-align:center}.bd:before{content:"";position:absolute;left:50%;top:24px;width:96px;height:18px;margin-left:-48px;border-radius:9px;background:#DCE5F3;box-shadow:inset 0 3px 4px rgba(19,41,75,.3)}.bd b{font:400 43px/1.05 DM;display:block}.bd span{font-size:29px;font-weight:700;color:#C45F17;display:block;margin-top:12px}.bd small{font-size:25px;font-weight:600;color:#4A5A73;display:block;margin-top:6px}
.bb{background:#fff;border-radius:34px 34px 34px 8px;padding:28px 38px;font-size:39px;font-weight:700;box-shadow:0 18px 30px -20px rgba(19,41,75,.5)}.bb small{display:block;font-size:28px;font-weight:600;color:#5F7394;margin-top:2px}
.ph{left:270px;top:640px;width:540px;height:760px;border-radius:64px;background:#0A1830;padding:20px;box-shadow:0 0 0 4px #4A6289,0 40px 60px -20px rgba(0,0,0,.6)}.sc{background:#EEF2F8;height:100%;border-radius:46px;padding:34px 28px;color:#13294B}.sc h4{font-size:33px;font-weight:800;margin-bottom:22px}.sc p{background:#fff;border-radius:20px;padding:21px 24px;margin-bottom:15px;font-size:33px;font-weight:700;display:flex;align-items:center;gap:20px}.sc svg{width:46px;height:46px;color:#E8792B;flex:none}
.cv{left:290px;top:710px;width:500px;height:500px;color:#fff}
'''
I=lambda d,s=5:f'<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="{s}" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
O='stroke="#E8792B"'
WA='<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2z"/><path fill="currentColor" d="M8.6 6.9c-.5 0-1.500.9-1.500 2.300 0 2.600 4 7.200 7.400 7.200 1.400 0 2.400-.8 2.400-1.900 0-.5-2.100-1.600-2.500-1.600-.5 0-.9 1.200-1.400 1.200-.8 0-3.100-2.200-3.100-2.900 0-.4.900-.9.900-1.400 0-.4-1-2.900-1.400-2.900z"/></svg>'
TAB='<div class=tab><img src=compass.png><div><b>ExtraCourse</b><small>LES PRIVAT SD · SMP · SMA · UMUM</small></div></div>'
CTA=f'<div class=cta>{WA}0812-2069-3313</div>'
def S(bg,k,h,b,cta=CTA): return bg,f'{TAB}<div class=k>{k}</div><div class=h>{h}</div>{b}{cta}'
def st(y,n,b,t): return f'<div class=st style="top:{y}px"><div class=n>{n}</div><div><b>{b}</b>{t}</div></div>'
def r(a,s,p): return f'<div class=r><div>{a}<small>{s}</small></div><em>{p}</em></div>'
def bd(x,y,a,m,s): return f'<div class="bd obj" style="left:{x}px;top:{y}px"><b>{a}</b><span>{m}</span><small>{s}</small></div>'
def bb(x,y,a,s): return f'<div class=bb style="left:{x}px;top:{y}px">{a}<small>{s}</small></div>'
ic=dict(cal='<rect x=14 y=20 width=72 height=66 rx=8 /><path d="M14 42h72M34 10v18M66 10v18"/>',hadir='<rect x=14 y=14 width=72 height=72 rx=10 /><path d="M32 52l13 13 24-30"/>',naik='<path d="M14 78l24-24 16 14 32-40M66 26h20v20"/>',lap='<path d="M24 10h36l18 18v62H24zM38 46h26M38 62h26"/>',tag='<path d="M22 10h56v80l-14-9-14 9-14-9-14 9zM36 34h28M36 52h28"/>')
P=lambda i,t:f'<p>{I(ic[i],7)}{t}</p>'
pages={
'1-biaya-sampul':('navy',f'<div class=cv>{I(f"<path d=\'M14 46V16h30l42 42-30 30z\'/><circle cx=32 cy=34 r=5 {O}/><path {O} d=\'M50 70l18-18M42 60l14-14\'/>")}</div>'),
'1-biaya-1':S('paper','sekali pertemuan 90 menit','Biaya <i>per jenjang</i>',f'<div class="rc obj"><div class=rt><span>JENJANG</span><span>90 MENIT</span></div>{r("SD","B. Inggris, Matematika, IPA","Rp60.000")}{r("SMP / MTs","B. Inggris, Matematika, IPA","Rp70.000")}{r("SMA / SMK","B. Inggris, Matematika, IPA","Rp75.000")}{r("Persiapan UTBK","SMA","Rp95.000")}{r("Persiapan TOEFL","umum dan mahasiswa","Rp110.000")}</div>'),
'1-biaya-2':S('paper','bayarnya kapan?','Di <i>akhir bulan,</i><br>bukan di awal',st(720,1,'Les berjalan dulu','Tidak ada pembayaran di awal bulan.')+st(930,2,'Dihitung per pertemuan','Sesuai jumlah pertemuan yang berjalan bulan itu.')+st(1140,3,'Tagihan dan laporan','Dikirim bersama di akhir bulan lewat WhatsApp.')),
'2-cara-daftar-sampul':('navy',f'<div class=cv>{I(f"<rect x=20 y=18 width=60 height=72 rx=7 /><path d=\'M38 18v-6h24v12H38zM50 44h18M50 66h18\'/><path {O} d=\'M30 44l4 4 8-9M30 66l4 4 8-9\'/>")}</div>'),
'2-cara-daftar-1':S('sky','mulai dari satu chat','Cara <i>daftar les</i>',st(590,1,'Chat WhatsApp','Ceritakan kebutuhan belajar anak.')+st(790,2,'Pilih program','Mapel, dan guru ke rumah atau online.')+st(990,3,'Isi formulir','Formulir pendaftaran ada di extracourse.id.')+st(1190,4,'Sepakati jadwal dan guru','Setelah itu, les dimulai.')),
'2-cara-daftar-2':S('sky','supaya cepat dibantu','Cukup tulis<br><i>empat hal ini</i>',bb(84,690,'Jenjang dan kelas anak','contoh: SMP kelas 8')+bb(230,860,'Mapel yang dibutuhkan','contoh: Matematika')+bb(84,1030,'Daerah rumah, atau online','contoh: Depok, Sleman')+bb(230,1200,'Hari dan jam yang cocok','contoh: Selasa sore')),
'3-guru-sampul':('navy',f'<div class=cv>{I(f"<circle cx=50 cy=28 r=16 /><path d=\'M18 88c0-22 14-34 32-34s32 12 32 34\'/><path {O} d=\'M36 74h28M50 74v14\'/>")}</div>'),
'3-guru-1':S('paper','yang mendampingi anak','Kenalan dengan<br><i>guru kami</i>',bd(84,650,'Patrick Adtya P.S.','Bahasa Inggris','rumah dan online')+bd(566,650,'Gloria Patri Inka','Bahasa Inggris','rumah dan online')+bd(84,950,'Tumpal Divito S.','Matematika, IPA','rumah dan online')+bd(566,950,'Gisela Gratia','Bahasa Inggris','rumah dan online')+'<div class=p style="top:1275px;font-size:35px;line-height:1.4"><b>Khusus kelas online Bahasa Inggris:</b><br>Fidelis Elleny Averina dan Brigitta Rosemarie</div>'),
'3-guru-2':S('paper','kalau belum cocok?','Boleh <i>ganti guru,</i><br>tanpa biaya',st(720,1,'Sampaikan ke admin','Cukup lewat WhatsApp.')+st(930,2,'Kami carikan guru lain','Disesuaikan dengan kebutuhan anak dan jadwal guru.')+st(1140,3,'Tanpa biaya tambahan','Tarif tetap mengikuti jenjang anak.')),
'4-portal-sampul':('navy',f'<div class=cv>{I(f"<rect x=28 y=8 width=44 height=84 rx=9 /><path d=\'M45 18h10\'/><path {O} d=\'M38 52l9 9 16-19\'/>")}</div>'),
}
pages['4-portal-orang-tua-1']=S('navy','pantau les dari HP','Portal <i>Orang Tua</i>',f'<div class=ph style="top:560px"><div class=sc><h4>Contoh tampilan</h4>{P("cal","Jadwal")}{P("hadir","Kehadiran")}{P("naik","Perkembangan belajar")}{P("lap","Laporan bulanan")}{P("tag","Tagihan")}</div></div>')
pages['4-portal-orang-tua-2']=S('navy','cara membukanya','Satu link pribadi<br><i>untuk tiap keluarga</i>',st(720,1,'Anak terdaftar','Setelah pendaftaran selesai diproses.')+st(930,2,'Link dikirim admin','Lewat WhatsApp orang tua.')+st(1140,3,'Buka kapan saja','Jadwal sampai tagihan ada di satu halaman.'))
pages['5-game-sampul']=('navy',f'<div class=cv>{I(f"<path d=\'M32 28h36c14 0 20 12 23 30 2 12-2 20-10 20-8 0-11-8-17-14H36c-6 6-9 14-17 14-8 0-12-8-10-20 3-18 9-30 23-30z\'/><path {O} d=\'M35 38v16M27 46h16\'/><path {O} stroke-width=8 d=\'M62 51h.1M72 41h.1\'/>")}</div>')
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920})
    for n,(bg,h) in pages.items():
        open('p.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style><body class={bg}>{h}');g.goto('file://'+os.path.abspath('p.html'));g.evaluate('document.fonts.ready');g.wait_for_timeout(150)
        g.screenshot(path=f'out/sorotan-{n}.png')
    b.close()
