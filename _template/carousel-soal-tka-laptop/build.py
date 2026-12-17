# IG 15 Jan 2027: MathCheck bentuk soal TKA. Carousel 6 slide, latar biru muda (terang).
# Benda nyata: laptop ujian; satu cerita soal yang sama ditanyakan dalam 3 bentuk. Render: python3 build.py
# Huruf: simpan file woff2 (pj, dm, dmi, cv, kl) dari paket npm @fontsource di folder ini sebelum render.
import os
from playwright.sync_api import sync_playwright
NAME='2027-01-15-mathcheck-bentuk-soal-tka'
DEFS=open('defs.html').read()
CSS='''@font-face{font-family:'Plus Jakarta Sans';src:url(pj.woff2);font-weight:200 800}@font-face{font-family:'DM Serif Display';src:url(dm.woff2)}@font-face{font-family:'DM Serif Display';font-style:italic;src:url(dmi.woff2)}@font-face{font-family:'Caveat';src:url(cv.woff2);font-weight:400 700}@font-face{font-family:'Kalam';src:url(kl.woff2)}
'''+open('frame_style.css').read()+'''
body{padding:0;gap:0;display:block}
.slide.sky{background:radial-gradient(ellipse 900px 900px at 30% 20%,#E9F0FA 0%,#DCE5F3 65%,#CFDBEE 100%)}
.kick{position:absolute;left:80px;top:178px;font:700 56px/1 Caveat;color:#C45F17;transform:rotate(-3deg);transform-origin:left;white-space:nowrap}
.h{position:absolute;left:76px;top:244px;font:400 88px/1.02 'DM Serif Display';color:#13294B}.h i{color:#C45F17}
.p{position:absolute;color:#3D4D67;font-weight:500;font-size:32px;line-height:1.42}.p b{color:#13294B;font-weight:800}
.ink{position:absolute;font:700 50px/1.05 Caveat;color:#24408E}
.lap{position:absolute}.lid{position:absolute;left:0;right:0;top:0;background:#1B2230;border-radius:30px 30px 8px 8px;padding:24px 22px 26px;box-shadow:0 0 0 3px #8C96A3,0 30px 50px -20px rgba(19,41,75,.55)}
.lid:before{content:"";position:absolute;left:50%;top:8px;width:9px;height:9px;margin-left:-4px;border-radius:50%;background:#4B5568}
.base{position:absolute;left:-40px;right:-40px;height:34px;background:linear-gradient(#E3E7EC,#AEB7C3 60%,#8A94A2);border-radius:4px 4px 26px 26px;box-shadow:0 26px 30px -12px rgba(19,41,75,.45)}.base:after{content:"";position:absolute;left:50%;top:0;width:170px;height:11px;margin-left:-85px;background:#8C96A3;border-radius:0 0 12px 12px}
.sc{background:#fff;border-radius:6px;height:100%;overflow:hidden;color:#13294B}
.sb{background:#13294B;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:13px 28px;font-size:23px;font-weight:700}.sb span:last-child{color:#BFD0EA;font-weight:600}
.in{padding:20px 28px}
.stim{display:flex;gap:18px}.stim div{flex:1;background:#EEF2F8;border-radius:14px;padding:13px 20px;font-size:27px;font-weight:600;line-height:1.3}.stim b{display:block;font-weight:800;font-size:29px}
.q{font-size:30px;font-weight:800;line-height:1.3;margin:18px 0 6px}.q em{font-style:normal;background:#FCE3CF;border-radius:6px;padding:0 8px}
.o{display:flex;gap:18px;align-items:center;font-size:29px;font-weight:600;padding:9px 0;line-height:1.25}
.b{flex:none;width:36px;height:36px;border:3px solid #5F7394;border-radius:7px;position:relative}.r{border-radius:50%}.on{background:#24408E;border-color:#24408E}
.b.on:not(.r):after{content:"";position:absolute;left:9px;top:2px;width:9px;height:18px;border:solid #fff;border-width:0 5px 5px 0;transform:rotate(42deg)}.r.on:after{content:"";position:absolute;inset:8px;border-radius:50%;background:#fff}
table{width:100%;border-collapse:collapse;font-size:28px;font-weight:600}th{font-size:23px;color:#5F7394;font-weight:800;width:96px}th:first-child{text-align:left;width:auto}td{border-top:2px solid #E1E8F2;padding:13px 0;line-height:1.25}td+td{text-align:center}td .b{margin:auto}
.li{position:absolute;left:80px;right:80px;display:flex;gap:30px}.n{flex:none;width:78px;height:78px;border-radius:50%;background:#13294B;color:#fff;font:400 44px/78px 'DM Serif Display';text-align:center}.li b{display:block;font-size:39px;font-weight:800;color:#13294B}.li span{font-size:32px;line-height:1.4;color:#3D4D67;font-weight:500}
.note{position:absolute;background:#FFFDF6;box-shadow:0 22px 34px -18px rgba(19,41,75,.5);font-family:Kalam;color:#24408E}
.btn{position:absolute;left:80px;right:80px;background:#E8792B;color:#fff;border-radius:22px;display:flex;align-items:center;justify-content:space-between;padding:26px 44px}.btn small{display:block;font-size:27px;font-weight:600}.btn b{font-size:58px;font-weight:800;line-height:1.1}.btn svg{width:76px;height:76px}
.src{position:absolute;left:80px;right:80px;font-size:21px;line-height:1.35;color:#4A5A73;font-weight:500}
'''
def lap(x,y,w,h,body,bar='Bentuk soal',rot=0): return f'<div class=lap style="left:{x}px;top:{y}px;width:{w}px;height:{h+34}px;transform:rotate({rot}deg)"><div class=lid style="height:{h}px"><div class=sc><div class=sb><span>Matematika</span><span>{bar}</span></div><div class=in>{body}</div></div></div><div class=base style="top:{h}px"></div></div>'
ST='<div class=stim><div><b>Paket A</b>4 buku tulis Rp18.000</div><div><b>Paket B</b>6 buku tulis Rp24.000</div></div>'
def o(t,on=0,r=0): return f'<div class=o><div class="b {"r" if r else ""} {"on" if on else ""}"></div><div>{t}</div></div>'
def tr(t,v): return f'<tr><td>{t}</td><td><div class="b r {"on" if v else ""}"></div></td><td><div class="b r {"" if v else "on"}"></div></td></tr>'
arrow=lambda x,y,w,h,d:f'<svg class=abs style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;overflow:visible" viewBox="0 0 {w} {h}"><path d="{d}" fill="none" stroke="#24408E" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
mc=o('Harga per buku Paket B lebih murah.',1)+o('Selisih harga per buku Rp500.',1)+o('Untuk 12 buku, Paket A lebih hemat.')+o('Dua Paket B harganya Rp48.000.',1)
K='<div class=kick>%s</div><div class=h>%s</div>'
S=[
('Bentuk soal TKA',K%('soal Matematika TKA SD dan SMP:','Jawaban benarnya<br><i>bisa lebih dari satu</i>')+'<div class=p style="left:80px;top:446px;font-size:36px"><b>Anak Anda sudah tahu?</b></div>'+lap(110,520,860,535,ST+'<div class=q>Pilih <em>semua</em> pernyataan yang benar.</div>'+mc,'Contoh soal',-1.5)+'<div class=ink style="left:110px;top:1140px;transform:rotate(-3deg)">satu cerita, tiga cara bertanya. geser</div>'+arrow(790,1136,130,40,'M4 24 C40 12,80 12,122 20 M98 4 L124 20 L100 38')),
('Bentuk 1',K%('bentuk 1: pilihan ganda','Pilih <i>satu</i> jawaban')+'<div class=p style="left:80px;top:362px;width:920px">Bentuk yang paling dikenal anak. Cukup satu hitungan untuk menjawabnya.</div>'+lap(100,480,880,540,ST+'<div class=q>Berapa harga satu buku di Paket A?</div>'+o('Rp4.000',0,1)+o('Rp4.500',1,1)+o('Rp5.000',0,1)+o('Rp6.000',0,1),'Pilihan ganda')+'<div class=ink style="left:110px;top:1120px;transform:rotate(-2deg)">18.000 : 4 buku = 4.500</div>'),
('Bentuk 2',K%('bentuk 2: pilihan ganda kompleks','Pilih <i>semua</i> yang benar')+'<div class=p style="left:80px;top:362px;width:920px">Ceritanya sama, tetapi tiap pernyataan harus dihitung. Yang benar bisa dua, bisa tiga.</div>'+lap(100,490,880,530,ST+'<div class=q>Pilih <em>semua</em> pernyataan yang benar.</div>'+mc,'Pilihan ganda kompleks')+'<div class=ink style="left:110px;top:1096px;transform:rotate(-2deg);font-size:46px">12 buku: Paket A Rp54.000, Paket B Rp48.000<br>jadi pernyataan ketiga salah</div>'),
('Bentuk 3',K%('bentuk 3: kategori','Benar atau salah,<br><i>dijawab semua</i>')+lap(100,475,880,545,ST+f'<div class=q>Tentukan Benar atau Salah.</div><table><tr><th>Pernyataan</th><th>Benar</th><th>Salah</th></tr>{tr("Uang Rp50.000 cukup untuk 12 buku.",1)}{tr("Paket A + Paket B harganya Rp42.000.",1)}{tr("3 Paket A sama harganya dengan 2 Paket B.",0)}</table>','Kategori')+'<div class=ink style="left:110px;top:1096px;transform:rotate(-2deg);font-size:46px">tidak ada yang boleh dilewati:<br>setiap pernyataan perlu jawaban</div>'),
('Untuk orang tua',K%('latihan di rumah','Tiga kebiasaan<br><i>sebelum menjawab</i>')+'<div class=li style="top:480px"><div class=n>1</div><div><b>Baca perintahnya dulu</b><span>Pilih satu, pilih semua yang benar, atau tentukan benar dan salah?</span></div></div><div class=li style="top:660px"><div class=n>2</div><div><b>Jangan berhenti di yang pertama</b><span>Sudah ketemu satu yang benar? Periksa sisanya sampai habis.</span></div></div><div class=li style="top:840px"><div class=n>3</div><div><b>Jelaskan yang salah</b><span>Minta anak menunjukkan di mana letak salahnya, bukan hanya menebak.</span></div></div><div class=note style="left:80px;top:1040px;width:920px;padding:24px 36px;font-size:34px;line-height:1.35;transform:rotate(-.6deg)">Coba sekarang: 5 Paket A atau 3 Paket B, mana yang dapat lebih banyak buku? Berapa selisih harganya?</div>'),
('Penutup',K%('TKA Matematika SD dan SMP','Paham soalnya,<br><i>bukan hafal jawabannya</i>')+'<div class=p style="left:80px;top:460px;width:900px;font-size:34px">Guru ExtraCourse melatih anak membaca perintah, menghitung tiap pernyataan, lalu membahas kesalahannya satu per satu. Les privat Matematika di Jogja, <b>guru datang ke rumah atau online.</b></div><div class=btn style="top:740px"><div><small>Konsultasi dulu lewat WhatsApp</small><b>0812-2069-3313</b></div><svg><use href="#i-wa"/></svg></div><div class=p style="left:80px;top:930px">Info lengkap: <b>extracourse.id</b></div><div class=p style="left:80px;top:1000px;width:900px;font-size:29px">Jawaban slide 5: 5 Paket A = 20 buku, Rp90.000.<br>3 Paket B = 18 buku, Rp72.000. Selisihnya Rp18.000.</div><div class=src style="top:1140px">Bentuk soal mengikuti penjelasan Pusmendik, Kemendikdasmen. Contoh soal dan tampilan layar dibuat ExtraCourse, bukan soal resmi TKA.</div>')]
TAB='<div class=tab><img src=compass.png><div><div class=word>ExtraCourse</div><div class=sub>LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>'
BAR='<div class=bar><span><i><svg><use href="#i-wa"/></svg></i>0812-2069-3313</span><span><i><svg><use href="#i-ig"/></svg></i>@extracourse_</span><span><i><svg><use href="#i-pin"/></svg></i>Jogja</span></div>'
open('p.html','w').write(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{DEFS}'+''.join(f'<section class="slide sky"><div class="corner l"><b>MathCheck</b><br>{c}</div><div class="corner r">{i+1} / 6</div>{TAB}{b}{BAR}</section>' for i,(c,b) in enumerate(S)))
os.makedirs('out',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1350});g.goto('file://'+os.path.abspath('p.html'));g.wait_for_timeout(400)
    for i,e in enumerate(g.query_selector_all('.slide')): e.screenshot(path=f'out/{NAME}-0{i+1}.png')
    b.close()
