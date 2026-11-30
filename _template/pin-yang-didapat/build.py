style=open('style.txt').read()
defs=open('defs.txt').read()
ff=''.join(f"@font-face{{font-family:'Plus Jakarta Sans';font-weight:{w};src:url(fonts/plus-jakarta-sans-latin-{w}-normal.woff2)}}" for w in (500,600,700,800))
ff+="@font-face{font-family:'DM Serif Display';font-weight:400;src:url(fonts/dm-serif-display-latin-400-normal.woff2)}"
frame_top='''<div class="corner l"><b>Kenapa</b><br>ExtraCourse</div>
  <div class="tab"><img src="assets/compass.png" alt=""><div><div class="word">ExtraCourse</div><div class="sub">LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>
  <div class="corner r"><b>{n}</b> / 7</div>'''
bar='''<div class="bar"><span><i><svg><use href="#i-wa"/></svg></i>0812-2069-3313</span><span><i><svg><use href="#i-ig"/></svg></i>@extracourse_</span><span><i><svg><use href="#i-pin"/></svg></i>Jogja</span></div>'''
extra='''
.head{font-weight:800;letter-spacing:-.025em;line-height:1.04}
.pearl{position:absolute;left:64px;top:170px;width:140px;height:140px;border-radius:50%;
  background:radial-gradient(circle at 35% 30%,#FFFFFF 0 18%,#E6F7F2 30%,#9FE8D6 70%,#37D6B5 100%);
  box-shadow:0 0 0 14px rgba(55,214,181,.28);display:flex;align-items:center;justify-content:center;font-size:72px;font-weight:800;color:var(--ink)}
.ttl{position:absolute;left:240px;top:168px;width:790px;min-height:150px;display:flex;align-items:center;font-size:66px;font-weight:800;line-height:1.04;letter-spacing:-.03em}
.txt{position:absolute;left:64px;top:370px;width:950px;font-size:42px;font-weight:600;line-height:1.28;letter-spacing:-.01em}
.txt b{font-weight:800}
.note{position:absolute;left:64px;width:950px;font-size:28px;font-weight:600;line-height:1.3;opacity:.85}
.card{position:absolute;background:#FFFFFF;color:var(--ink);border-radius:28px;box-shadow:0 18px 0 rgba(8,26,53,.25)}
.card .lab{font-size:22px;font-weight:800;letter-spacing:2px;color:#0E9C84}
.card .h{font-size:34px;font-weight:800;letter-spacing:-.01em;margin-top:6px}
.card .row{display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:600;padding:14px 0;border-bottom:2px solid #E3ECF5}
.card .row:last-child{border-bottom:0}
.card .ln{height:16px;border-radius:8px;background:#DCE5F3;margin-top:16px}
.tagc{position:absolute;top:-22px;right:28px;background:#E8792B;color:#fff;font-size:22px;font-weight:800;padding:6px 16px;border-radius:14px;letter-spacing:1px}
.btn{display:inline-block;font-size:26px;font-weight:800;padding:10px 22px;border-radius:22px;margin-right:12px}
.tile{display:inline-flex;align-items:center;justify-content:center;width:150px;height:100px;border-radius:20px;background:#DCE5F3;font-size:32px;font-weight:800;margin:0 14px 14px 0}
'''
def seabed(f1,f2):
    return f'<svg class="sea" height="320" viewBox="0 0 1080 320" aria-hidden="true"><path fill="{f1}" d="M0 140 C200 100 380 120 560 150 S880 110 1080 140 V320 H0Z"/><path fill="{f2}" d="M0 220 C220 190 400 205 600 232 S900 196 1080 222 V320 H0Z"/></svg>'
def bubbles(x,y,c="#FFFFFF"):
    return f'<svg class="abs" style="left:{x}px;top:{y}px" width="120" height="220" aria-hidden="true"><g fill="none" stroke="{c}" stroke-width="5"><circle cx="60" cy="180" r="24"/><circle cx="30" cy="96" r="14"/><circle cx="80" cy="30" r="10"/></g></svg>'
chest_closed='''<svg class="abs" style="left:560px;top:700px" width="460" height="400" viewBox="0 0 460 400" aria-hidden="true">
 <ellipse cx="230" cy="372" rx="210" ry="22" fill="#0B2545" opacity=".18"/>
 <path d="M40 170 Q40 70 230 70 Q420 70 420 170 Z" fill="#1C5E96"/>
 <rect x="40" y="170" width="380" height="190" rx="18" fill="#16487A"/>
 <rect x="40" y="160" width="380" height="26" fill="#0B2545"/>
 <rect x="110" y="70" width="26" height="290" fill="#0B2545"/><rect x="324" y="70" width="26" height="290" fill="#0B2545"/>
 <rect x="196" y="176" width="68" height="78" rx="12" fill="#E8792B"/><circle cx="230" cy="208" r="11" fill="#0B2545"/><rect x="225" y="214" width="10" height="24" fill="#0B2545"/>
</svg>'''
chest_open='''<svg class="abs" style="left:300px;top:610px" width="480" height="460" viewBox="0 0 480 460" aria-hidden="true">
 <circle cx="240" cy="230" r="190" fill="#37D6B5" opacity=".14"/><circle cx="240" cy="230" r="120" fill="#37D6B5" opacity=".16"/>
 <path d="M60 210 L100 60 Q240 20 380 60 L420 210 Z" fill="#1C5E96"/>
 <rect x="40" y="230" width="400" height="190" rx="18" fill="#2677B0"/>
 <rect x="40" y="222" width="400" height="26" fill="#0B2545"/>
 <rect x="118" y="230" width="26" height="190" fill="#0B2545"/><rect x="336" y="230" width="26" height="190" fill="#0B2545"/>
 <circle cx="170" cy="220" r="28" fill="#E6F7F2"/><circle cx="215" cy="200" r="32" fill="#FFFFFF"/><circle cx="265" cy="204" r="30" fill="#9FE8D6"/><circle cx="310" cy="222" r="26" fill="#FFFFFF"/>
 <rect x="206" y="262" width="68" height="70" rx="12" fill="#E8792B"/><circle cx="240" cy="292" r="10" fill="#0B2545"/>
</svg>'''
# illustrations (contoh, data fiktif)
ill={
'1':'''<div class="card" style="left:150px;top:640px;width:780px;padding:34px 40px">
  <div class="tagc">CONTOH</div>
  <div class="lab">LAPORAN KELAS PERTAMA</div>
  <div class="h">Kesan awal tutor</div><div class="ln" style="width:92%"></div><div class="ln" style="width:70%"></div>
  <div class="h" style="margin-top:24px">Rencana bulan pertama</div><div class="ln" style="width:85%"></div>
  <div style="margin-top:28px"><span class="btn" style="background:#37D6B5">Lanjut</span><span class="btn" style="background:#DCE5F3">Ganti tutor</span></div>
</div>''',
'2':'''<svg class="abs" style="left:330px;top:600px" width="420" height="520" viewBox="0 0 420 520" aria-hidden="true">
 <rect x="60" y="10" width="300" height="500" rx="44" fill="#0B2545"/><rect x="80" y="40" width="260" height="440" rx="26" fill="#EAF3FB"/>
 <rect x="104" y="70" width="150" height="22" rx="11" fill="#37D6B5"/>
 <rect x="104" y="114" width="212" height="70" rx="14" fill="#FFFFFF"/><rect x="104" y="198" width="212" height="70" rx="14" fill="#FFFFFF"/>
 <rect x="104" y="282" width="212" height="70" rx="14" fill="#FFFFFF"/><rect x="104" y="366" width="212" height="70" rx="14" fill="#FFFFFF"/>
 <rect x="120" y="136" width="120" height="14" rx="7" fill="#DCE5F3"/><rect x="120" y="220" width="150" height="14" rx="7" fill="#DCE5F3"/>
 <rect x="120" y="304" width="100" height="14" rx="7" fill="#DCE5F3"/><rect x="120" y="388" width="140" height="14" rx="7" fill="#DCE5F3"/>
</svg>''',
'3':'''<div class="card" style="left:170px;top:680px;width:740px;padding:34px 40px">
  <div class="tagc">CONTOH</div>
  <div class="lab">LAPORAN BELAJAR · DESEMBER</div>
  <div class="row"><span>Kemajuan</span><span style="width:56%"><div class="ln" style="margin:0"></div></span></div>
  <div class="row"><span>Kendala</span><span style="width:56%"><div class="ln" style="margin:0;width:70%"></div></span></div>
  <div class="row"><span>Saran tutor</span><span style="width:56%"><div class="ln" style="margin:0;width:85%"></div></span></div>
</div>''',
'4':'''<div class="card" style="left:150px;top:640px;width:780px;padding:34px 40px">
  <div class="lab">PAKET KOSAKATA SENIN</div>
  <div class="h" style="margin-bottom:22px">"meminjamkan" dalam bahasa Inggris?</div>
  <span class="tile">borrow</span><span class="tile" style="background:#37D6B5">lend</span><span class="tile">rent</span><span class="tile">owe</span>
</div>''',
'5':'''<div class="card" style="left:200px;top:610px;width:680px;padding:34px 40px">
  <div class="tagc">CONTOH</div>
  <div class="lab">TAGIHAN · RINCI PER PERTEMUAN</div>
  <div class="row"><span>Pertemuan 1</span><span>Terlaksana</span></div>
  <div class="row"><span>Pertemuan 2</span><span>Terlaksana</span></div>
  <div class="row" style="color:#7A8BA3"><span>Pertemuan 3</span><span>Batal, tidak ditagih</span></div>
</div>''',
}
S=[]
S.append(f'''<section class="slide d1" id="s1">
  {seabed("#4FA9D8","#2677B0")}
  {frame_top.format(n=1)}
  <div class="abs head" style="left:64px;top:180px;font-size:118px;width:960px">Bukan cuma<br>90 menit les.</div>
  <div class="abs" style="left:64px;top:470px;width:900px;font-size:50px;font-weight:700;line-height:1.22;letter-spacing:-.015em">5 hal yang Bapak/Ibu dapat<br>di ExtraCourse.</div>
  <div class="abs" style="left:64px;top:650px;display:flex;align-items:center;gap:18px;font-size:42px;font-weight:800">Geser <svg width="80" height="34" viewBox="0 0 80 34"><path d="M2 17 H72 M56 3 L74 17 L56 31" fill="none" stroke="#0B2545" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
  {bubbles(120,820,"#FFFFFF")}
  {chest_closed}
  {bar}
</section>''')
items=[
 ("d2","1","Laporan kelas pertama",'Setelah pertemuan pertama, tutor menulis <b>kesan awal</b> dan <b>rencana belajar bulan pertama</b>. Bapak/Ibu ikut menilai: lanjut, atau <b>ganti tutor tanpa biaya</b>.',None),
 ("d3","2","Portal Orang Tua",'Jadwal dan tutor, riwayat pertemuan, catatan tutor, laporan, sampai tagihan, dalam <b>satu link</b>. Dibuka dari HP, tanpa unduh aplikasi.',None),
 ("d4","3","Laporan belajar bulanan",'Setiap awal bulan: <b>kemajuan</b>, <b>kendala</b>, dan <b>saran</b> dari tutor untuk anak, ditulis dari catatan tiap pertemuan.','Untuk siswa dengan 3 pertemuan atau lebih dalam sebulan.'),
 ("d5","4","Latihan di luar jam les",'Siswa Bahasa Inggris dapat akun <b>game kosakata ExtraCourse</b>: paket baru setiap Senin, sesuai jenjang, cukup 15 menit sehari.',None),
 ("d6","5","Bayar setelah les berjalan",'Tagihan dikirim awal bulan berikutnya, hanya untuk <b>pertemuan yang benar-benar terlaksana</b>, rinci per pertemuan.',None),
]
for i,(d,num,t,txt,note) in enumerate(items):
    n=i+2
    notehtml=f'<div class="note" style="top:575px">{note}</div>' if note else ''
    S.append(f'''<section class="slide {d}" id="s{n}">
  {seabed("rgba(8,26,53,.22)","rgba(8,26,53,.35)")}
  {frame_top.format(n=n)}
  <div class="pearl">{num}</div>
  <div class="ttl">{t}</div>
  <div class="txt">{txt}</div>
  {notehtml}
  {ill[num]}
  {bar}
</section>''')
S.append(f'''<section class="slide d7" id="s7">
  {seabed("#10345F","#16487A")}
  {frame_top.format(n=7)}
  <div class="abs head" style="left:64px;top:170px;width:960px;font-size:80px">Semester genap mulai<br><span style="color:var(--sea)">Senin, 4 Januari 2027.</span></div>
  <div class="abs" style="left:64px;top:390px;width:940px;font-size:42px;font-weight:600;line-height:1.26">Ceritakan dulu kebutuhan anak, kami bantu pilihkan tutor dan jadwalnya. Pendaftaran tetap dilayani selama libur.</div>
  {chest_open}
  <div class="abs" style="left:64px;top:1090px;width:952px;text-align:center;font-size:40px;font-weight:800">WA 0812-2069-3313 · extracourse.id</div>
  {bar}
</section>''')
html=f'''<!doctype html><html lang="id"><head><meta charset="utf-8"><title>PIN 30 Des</title>
{style.replace('<style>','<style>'+ff)}{extra}</style></head><body>
{defs}
{"".join(S)}
</body></html>'''
open('slides.html','w').write(html)
