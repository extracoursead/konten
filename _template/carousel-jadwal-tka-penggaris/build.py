# IG 8 Jan 2027: jadwal + persiapan TKA SD/SMP 2027 (bahan iklan B). Carousel 6 slide navy + status WA.
# Benda nyata: penggaris kayu = garis waktu Jan-Apr (1 hari = 7,5 px, posisi tanggal sesuai skala).
# Huruf: pj, dm, dmi, cv, kl (.woff2) dari paket npm @fontsource.
import os
from playwright.sync_api import sync_playwright
NAME='2027-01-08-jadwal-tka-sd-smp'
DEFS=open('defs.html').read()
CSS='''@font-face{font-family:'Plus Jakarta Sans';src:url(pj.woff2);font-weight:200 800}@font-face{font-family:'DM Serif Display';src:url(dm.woff2)}@font-face{font-family:'DM Serif Display';font-style:italic;src:url(dmi.woff2)}@font-face{font-family:'Caveat';src:url(cv.woff2);font-weight:400 700}@font-face{font-family:'Kalam';src:url(kl.woff2)}
'''+open('frame_style.css').read()+'''
body{padding:0;gap:0;display:block}.slide.navy{background:radial-gradient(ellipse 900px 900px at 40% 35%,#1C3A66 0%,#13294B 70%)}
.wa{height:1920px}.wa .tab{padding-top:100px}
.kick{position:absolute;left:80px;top:178px;font:700 56px/1 Caveat;color:#F3A15F;transform:rotate(-3deg);transform-origin:left;white-space:nowrap}
.h{position:absolute;left:76px;top:244px;font:400 90px/1.02 'DM Serif Display';color:#fff}.h i{color:#F3A15F}
.p{position:absolute;left:80px;width:920px;color:#DCE5F3;font-weight:500;font-size:33px;line-height:1.42}.p b{color:#fff;font-weight:800}
.ink{position:absolute;font:700 46px/1.05 Caveat;color:#F3A15F}
.rul{position:absolute;left:80px;width:920px;height:150px;border-radius:8px;background:linear-gradient(180deg,#EBCB92,#DDB575 55%,#C99C58);box-shadow:0 26px 34px -14px rgba(0,0,0,.6),inset 0 3px 0 rgba(255,255,255,.4),inset 0 -5px 8px rgba(90,55,10,.35);color:#4A2F0B}
.rul:before{content:"";position:absolute;inset:0;border-radius:8px;opacity:.5;mix-blend-mode:multiply;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='900' height='150'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.004 .12' numOctaves='3' seed='7'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .28 0 0 0 0 .1 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='900' height='150' filter='url(%23n)'/%3E%3C/svg%3E")}
.rul u{position:absolute;top:0;width:3px;background:#4A2F0B;opacity:.75}.rul em{position:absolute;bottom:20px;font:800 30px/1 'Plus Jakarta Sans';font-style:normal}
.mk{position:absolute;background:#E8792B;border-radius:6px;height:20px;box-shadow:0 2px 4px rgba(0,0,0,.3)}
.fl{position:absolute;background:#FFFDF6;color:#13294B;border-radius:12px;padding:14px 22px;box-shadow:0 18px 26px -12px rgba(0,0,0,.6);white-space:nowrap}.fl b{display:block;font-size:34px;font-weight:800}.fl span{font-size:26px;font-weight:600;color:#4A5A73}
.st{position:absolute;width:4px;background:#FFFDF6}
.card{position:absolute;left:80px;width:920px;background:#FFFDF6;color:#13294B;box-shadow:0 26px 40px -18px rgba(0,0,0,.6);border-radius:10px}
.rw{display:flex;justify-content:space-between;align-items:center;padding:19px 44px;border-bottom:2px solid #E5E3DA;font-size:33px;font-weight:600}.rw:last-child{border:0}.rw b{font-size:35px;font-weight:800}.rw.hi{background:#FCE3CF}.rw.hi span{font-weight:800}
.qa{position:absolute;left:80px;width:920px;border-left:8px solid #E8792B;padding:2px 0 2px 34px}.qa b{display:block;font-size:40px;font-weight:800;color:#fff}.qa span{font-size:33px;line-height:1.4;color:#DCE5F3;font-weight:500}.qa span i{font-style:normal;font-weight:800;color:#fff}
.ck{display:flex;gap:28px;padding:26px 40px;align-items:flex-start;border-bottom:2px solid #E5E3DA}.ck:last-child{border:0}.bx{flex:none;width:50px;height:50px;border:4px solid #13294B;border-radius:9px;margin-top:4px}.ck b{display:block;font-size:37px;font-weight:800}.ck span{font-size:30px;line-height:1.35;font-weight:500;color:#4A5A73}
.sg{position:absolute;left:80px;width:920px;display:flex}.sg>div:first-child{flex:none;width:250px;border-radius:8px 0 0 8px;background:linear-gradient(90deg,#EBCB92,#D9AF6C);color:#4A2F0B;font:400 46px/1 'DM Serif Display';display:flex;align-items:center;justify-content:center}.sg>div:last-child{flex:1;background:#FFFDF6;border-radius:0 10px 10px 0;color:#13294B;padding:24px 34px}.sg b{display:block;font-size:37px;font-weight:800}.sg span{font-size:30px;line-height:1.36;font-weight:500;color:#4A5A73}
.btn{position:absolute;left:80px;width:920px;background:#E8792B;color:#fff;border-radius:22px;display:flex;align-items:center;justify-content:space-between;padding:26px 44px}.btn small{display:block;font-size:27px;font-weight:600}.btn b{font-size:58px;font-weight:800;line-height:1.1}.btn svg{width:76px;height:76px}
.src{position:absolute;left:80px;width:920px;font-size:22px;line-height:1.4;color:#B5C4DC;font-weight:500}
'''
K='<div class=kick>%s</div><div class=h>%s</div>'
PX=7.5; X0=10
def ruler(top):
    t=''
    for d in range(0,121): t+=f'<u style="left:{X0+d*PX-1}px;height:{54 if d in(0,31,59,90,120) else 34 if d%5==0 else 20}px;{"" if d%5==0 or d in(0,31,59,90,120) else "width:2px;opacity:.45"}"></u>'
    for m,d in(('Januari',0),('Februari',31),('Maret',59),('April',90)): t+=f'<em style="left:{X0+d*PX+10}px">{m}</em>'
    mk=lambda a,b:f'<div class=mk style="left:{X0+a*PX}px;width:{(b-a+1)*PX}px;top:62px"></div>'
    return f'<div class=rul style="top:{top}px">{t}{mk(5,37)}{mk(87,90)}{mk(94,97)}</div>'
def time(top):
    x=lambda d:80+X0+d*PX
    return (f'<div class=st style="left:{x(21)}px;top:{top-70}px;height:132px"></div><div class=st style="left:{x(89)-2}px;top:{top-70}px;height:132px"></div><div class=st style="left:{x(96)-2}px;top:{top+80}px;height:130px"></div>'
      +ruler(top).replace('class=rul','class=rul')+f'<div class=fl style="left:110px;top:{top-170}px"><b>Pendaftaran</b><span>6 Januari – 7 Februari</span></div><div class=fl style="left:620px;top:{top-170}px"><b>TKA SMP/MTs</b><span>29 Maret – 1 April</span></div><div class=fl style="left:690px;top:{top+200}px"><b>TKA SD/MI</b><span>5 – 8 April</span></div>')
row=lambda a,b,h='':f'<div class="rw {h}"><span>{a}</span><b>{b}</b></div>'
ck=lambda a,b:f'<div class=ck><div class=bx></div><div><b>{a}</b><span>{b}</span></div></div>'
qa=lambda y,a,b:f'<div class=qa style="top:{y}px"><b>{a}</b><span>{b}</span></div>'
sg=lambda y,m,a,b:f'<div class=sg style="top:{y}px"><div>{m}</div><div><b>{a}</b><span>{b}</span></div></div>'
S=[
('TKA 2027',K%('untuk orang tua kelas 6 dan kelas 9:','TKA 2027 sudah<br><i>ada jadwalnya</i>')+time(680)+'<div class=p style="top:1085px;font-size:36px"><b>Daftarnya lewat sekolah.</b><br>Geser untuk tanggal lengkap dan persiapannya.</div>'),
('Tanggal',K%('catat dulu','Tanggal <i>penting</i>')+'<div class=card style="top:400px">'+row('Pendaftaran','6 Jan – 7 Feb','hi')+row('Simulasi','1 – 4 Feb')+row('Gladi bersih SMP/MTs','15 – 18 Feb')+row('Gladi bersih SD/MI','22 – 25 Feb')+row('TKA SMP/MTs','29 Mar – 1 Apr','hi')+row('TKA SD/MI','5 – 8 Apr','hi')+row('TKA susulan','19 – 22 Apr')+row('Pengumuman hasil','14 Mei')+'</div><div class=src style="top:1130px">Paparan Kemendikdasmen, 9 November 2026, dikutip detikcom dan kumparan. Jadwal bisa berubah, pastikan lagi ke sekolah anak.</div>'),
('Tanya jawab',K%('yang sering ditanyakan','Perlu ikut <i>atau tidak?</i>')+qa(410,'Wajib?','<i>Tidak wajib</i>, dan tidak menentukan kelulusan. Kelulusan tetap diputuskan sekolah.')+qa(640,'Hasilnya dipakai untuk apa?','Bisa menjadi salah satu komponen <i>jalur prestasi</i> saat mendaftar SMP atau SMA/SMK. Aturannya mengikuti daerah masing-masing.')+qa(915,'Apa yang diujikan?','<i>Matematika dan Bahasa Indonesia.</i> Tambahan IPA dan Bahasa Inggris masih berupa usulan.')),
('Persiapan berkas',K%('mulai dari yang mudah','Cek tiga hal ini<br><i>ke sekolah</i>')+'<div class=card style="top:490px">'+ck('Data anak','NISN aktif, nama dan tanggal lahir sama dengan dokumen.')+ck('Surat pernyataan','Ditandatangani orang tua atau wali. Tanyakan formulirnya.')+ck('Pas foto terbaru','Tanyakan ukuran dan bentuk berkasnya.')+'</div><div class=ink style="left:100px;top:1010px;transform:rotate(-2deg)">anak tidak mendaftar sendiri,<br>sekolah yang mendaftarkan</div>'),
('Rencana belajar',K%('Matematika, sedikit demi sedikit','Tiga bulan, <i>tiga tahap</i>')+sg(420,'Januari','Cari yang belum kuat','Pakai rapor dan ulangan semester lalu. Pilih satu atau dua materi dulu.')+sg(640,'Februari','Kenali bentuk soalnya','Ada soal yang jawaban benarnya lebih dari satu. Ikuti simulasi di sekolah.')+sg(860,'Maret','Latihan dengan waktu','Kerjakan satu paket dalam 75 menit, lalu bahas yang salah.')+'<div class=src style="top:1110px">75 menit per mata uji mengikuti pelaksanaan TKA 2026.</div>'),
('Penutup',K%('kelas 6 dan kelas 9','Matematikanya<br><i>kami dampingi</i>')+'<div class=p style="top:470px;font-size:35px">Guru mulai dari materi yang belum kuat, lalu berlatih soal bentuk TKA. Orang tua menerima laporan setiap bulan.<br><br>Les privat di Jogja dan sekitarnya, <b>guru datang ke rumah atau online.</b></div><div class=btn style="top:820px"><div><small>Ceritakan kebutuhan anak lewat WhatsApp</small><b>0812-2069-3313</b></div><svg><use href="#i-wa"/></svg></div><div class=p style="top:1010px"><b>Rp60.000</b> (SD) dan <b>Rp70.000</b> (SMP) per pertemuan 90 menit, dibayar di akhir bulan. Info lengkap: <b>extracourse.id</b></div>')]
TAB='<div class=tab><img src=compass.png><div><div class=word>ExtraCourse</div><div class=sub>LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>'
BAR='<div class=bar><span><i><svg><use href="#i-wa"/></svg></i>0812-2069-3313</span><span><i><svg><use href="#i-ig"/></svg></i>@extracourse_</span><span><i><svg><use href="#i-pin"/></svg></i>Jogja</span></div>'
WA=f'<section class="slide navy wa">{TAB}<div class=kick style="top:310px">untuk orang tua kelas 6 dan 9:</div><div class=h style="top:380px;font-size:98px">TKA 2027 sudah<br><i>ada jadwalnya</i></div>{time(850)}<div class=p style="top:1250px;font-size:37px">Pendaftaran <b>lewat sekolah</b>. Yang diujikan Matematika dan Bahasa Indonesia.</div><div class=btn style="top:1430px"><div><small>Les Matematika persiapan TKA</small><b>0812-2069-3313</b></div><svg><use href="#i-wa"/></svg></div><div class=src style="top:1620px">Jadwal: paparan Kemendikdasmen 9 November 2026, dikutip detikcom dan kumparan. Bisa berubah, pastikan ke sekolah.</div></section>'
open('p.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{DEFS}'+''.join(f'<section class="slide navy"><div class="corner l"><b>TKA SD dan SMP</b><br>{c}</div><div class="corner r">{i+1} / 6</div>{TAB}{b}{BAR}</section>' for i,(c,b) in enumerate(S))+WA)
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1350});g.goto('file://'+os.path.abspath('p.html'));g.wait_for_timeout(400)
    for i,e in enumerate(g.query_selector_all('.slide')): e.screenshot(path=f'out/{NAME}-'+(f'0{i+1}' if i<6 else 'status-wa')+'.png')
    b.close()
