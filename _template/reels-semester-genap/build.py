# Reels 4 Jan 2027: "Semester genap mulai. Cek 1 hal ini minggu ini." (untuk orang tua)
# Lanjutan posting rapor 18 Des: baca catatan guru di rapor, pilih SATU target, sampaikan ke guru les.
# Latar navy (sampul gelap; urutan grid: 1 Jan terang, 4 Jan gelap). Tanpa rekaman baru.
# Render: python3 build.py && node render.js && node cover.js   (font di ../gf/, music.mp3 dari Drive MUSIC FOR IG:
# leberch-up-from-ash-inspiring-piano-613749.mp3)

HEAD = r"""<!doctype html><html lang="id"><head><meta charset="utf-8"><style>
@font-face{font-family:'PJ';src:url('../gf/PlusJakartaSans.ttf');font-weight:200 800}
@font-face{font-family:'DMS';src:url('../gf/DMSerifDisplay-Regular.ttf')}
@font-face{font-family:'DMS';font-style:italic;src:url('../gf/DMSerifDisplay-Italic.ttf')}
@font-face{font-family:'Caveat';src:url('../gf/Caveat.ttf');font-weight:400 700}
:root{--navy:#13294B;--orange:#E8792B;--soft:#F3A15F;--sky:#DCE5F3;--ball:#24408E;--slate:#4A5A73}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#000}
#s{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:'PJ',sans-serif;color:#fff;
  background:radial-gradient(ellipse 900px 1100px at 60% 45%,#22406E 0%,#13294B 60%,#0E2040 100%)}
#s::before{content:"";position:absolute;inset:0;opacity:.4;mix-blend-mode:soft-light;pointer-events:none;z-index:1;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.8' numOctaves='3'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='.5'/%3E%3C/svg%3E")}
.abs{position:absolute}
.tab{position:absolute;top:0;left:50%;transform:translateX(-50%);background:#fff;z-index:50;border-bottom:6px solid var(--orange);
  border-radius:0 0 34px 34px;padding:14px 46px 16px 40px;display:flex;align-items:center;gap:18px;box-shadow:0 10px 30px rgba(0,0,0,.3)}
.tab img{height:84px}.tab .word{font-family:'DMS';font-size:50px;line-height:1;color:var(--navy)}
.tab .sub{font-size:15px;font-weight:700;letter-spacing:3px;color:var(--orange);margin-top:8px}
.hand{font-family:'Caveat';font-weight:700}
/* rapor */
.rapor{position:absolute;left:70px;top:860px;width:940px;height:1200px;background:#FFFDF8;color:var(--navy);z-index:10;
  box-shadow:0 40px 70px -26px rgba(0,0,0,.65);transform-origin:50% 100%}
.rapor::after{content:"";position:absolute;inset:0;opacity:.45;mix-blend-mode:multiply;pointer-events:none;
  background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .38 0 0 0 0 .3 0 0 0 .08 0'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)'/%3E%3C/svg%3E")}
.rapor .t{position:absolute;left:0;right:0;top:44px;text-align:center;font-weight:800;font-size:36px;letter-spacing:3px}
.rapor .ex{position:absolute;left:0;right:0;top:96px;text-align:center;font-size:24px;font-weight:600;color:#8FA3C4}
.rapor table{position:absolute;left:40px;right:40px;top:160px;width:860px;border-collapse:collapse;font-size:31px}
.rapor th{background:#EEF2F8;font-size:21px;letter-spacing:2px;text-align:left;padding:12px 14px;border:2px solid #C9D3E3}
.rapor td{padding:16px 14px;border:2px solid #C9D3E3;vertical-align:top;line-height:1.4}
.rapor td.n{text-align:center;font-weight:800;font-size:38px;width:100px}
.rapor td.m{font-weight:700;width:200px}
.hl{background:linear-gradient(rgba(255,196,80,.75),rgba(255,196,80,.75)) no-repeat left/0% 100%;padding:0 3px}
.sticky{position:absolute;left:520px;top:1440px;width:440px;height:290px;background:#FFE07A;z-index:20;padding:26px 30px;
  box-shadow:0 2px 0 rgba(0,0,0,.05),0 26px 40px -14px rgba(0,0,0,.6),inset 0 -30px 40px -30px rgba(0,0,0,.15)}
.sticky .k{font-family:'Caveat';font-weight:700;color:var(--ball);font-size:52px;line-height:1.02}
.sticky .k b{color:#C8302A}
/* caption */
.cap{position:absolute;left:80px;width:840px;top:660px;z-index:30;opacity:0}
.cap .num{display:inline-block;font-family:'DMS';font-size:64px;color:var(--soft);margin-right:14px;vertical-align:-6px}
.cap .txt{font-size:46px;font-weight:700;line-height:1.25}
.cap .txt i{font-style:normal;color:var(--soft)}
#end .btn{display:inline-flex;align-items:center;gap:22px;background:var(--orange);color:#fff;border-radius:22px;padding:26px 40px;font-weight:800;font-size:58px}
</style></head><body>
<svg width="0" height="0" style="position:absolute"><defs>
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.3c0-.1-.2-.2-.5-.3z"/></symbol>
</defs></svg>
"""

BODY = r"""<div id="s">
<div class="tab"><img src="assets/compass.png"><div><div class="word">ExtraCourse</div><div class="sub">LES PRIVAT SD · SMP · SMA · UMUM</div></div></div>

<div id="hook" class="abs" style="left:80px;right:80px;top:250px;z-index:30">
  <div id="h1" style="font-family:'DMS';font-size:128px;line-height:.98">Semester genap<br>mulai.</div>
  <div id="h2" class="hand" style="font-size:92px;color:var(--soft);margin-top:16px;transform:rotate(-2deg);transform-origin:left">Cek 1 hal ini dulu.</div>
</div>

<div class="rapor" id="rapor">
  <div class="t">LAPORAN HASIL BELAJAR</div>
  <div class="ex">Contoh, bukan rapor siswa sungguhan</div>
  <table>
    <tr><th>MATA PELAJARAN</th><th>NILAI</th><th>CATATAN GURU</th></tr>
    <tr><td class="m">Matematika</td><td class="n">74</td><td>Menunjukkan penguasaan operasi bilangan. <span class="hl" id="hlA">Perlu bimbingan dalam menyelesaikan soal cerita pecahan.</span></td></tr>
    <tr><td class="m">Bahasa Inggris</td><td class="n">80</td><td>Mampu memahami teks pendek. Perlu bimbingan menulis kalimat lampau.</td></tr>
    <tr><td class="m">Bahasa Indonesia</td><td class="n">82</td><td>Mampu menyampaikan gagasan secara lisan dengan runtut.</td></tr>
    <tr><td class="m">IPA</td><td class="n">78</td><td>Memahami ciri makhluk hidup. Perlu latihan membaca data pada tabel.</td></tr>
  </table>
</div>

<div class="sticky" id="stk"><div class="k">Target semester genap:<br><b>soal cerita pecahan</b><br><span style="font-size:36px">(satu dulu)</span></div></div>

<div class="cap" id="c1"><span class="num">1</span><span class="txt">Baca lagi <i>catatan guru</i> di rapor, bukan hanya angkanya.</span></div>
<div class="cap" id="c2"><span class="num">2</span><span class="txt">Pilih <i>satu target</i> saja untuk semester ini.</span></div>
<div class="cap" id="c3"><span class="num">3</span><span class="txt">Ceritakan target itu ke <i>guru les</i> di pertemuan pertama.</span></div>

<div id="end" class="abs" style="inset:0;z-index:45;opacity:0">
  <div class="abs" style="inset:0;background:radial-gradient(ellipse 900px 1100px at 60% 45%,#22406E 0%,#13294B 60%,#0E2040 100%)"></div>
  <div class="abs" style="left:80px;right:140px;top:600px;color:#fff">
    <div class="el hand" style="font-size:72px;color:var(--soft);transform:rotate(-2deg)">satu target, satu rencana</div>
    <div class="el" style="font-family:'DMS';font-size:108px;line-height:1.03;margin-top:22px">Guru kami menyusun<br>rencana belajar<br><i style="color:var(--soft)">dari target itu.</i></div>
    <div class="el" style="font-size:42px;font-weight:600;line-height:1.4;margin-top:44px;color:var(--sky)">Les privat SD · SMP · SMA di Jogja.<br>Guru datang ke rumah atau online.</div>
    <div class="el" style="margin-top:64px;display:flex;flex-direction:column;gap:22px">
      <div class="btn" style="width:max-content"><svg style="width:64px;height:64px"><use href="#i-wa"/></svg>0812-2069-3313</div>
      <div style="font-weight:700;font-size:48px;margin-left:8px">extracourse.id</div>
    </div>
  </div>
</div>
</div>
"""

JS = r"""<script>
const N=630;
const clamp=x=>Math.max(0,Math.min(1,x)), ease=x=>1-Math.pow(1-clamp(x),3);
const back=x=>{x=clamp(x);const c=1.6;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const $=id=>document.getElementById(id);
document.querySelectorAll('.el').forEach(e=>e.dataset.base=e.style.transform||'');
function ws(el,p,dy=30){const e=ease(p);el.style.opacity=e;el.style.transform=(el.dataset.base||'')+` translateY(${(1-e)*dy}px)`;}
function cap(id,a,b){const el=$(id);const p=Math.min(clamp((f_-a)/12),1-clamp((f_-b)/10));el.style.opacity=p;el.style.transform=`translateY(${(1-ease((f_-a)/12))*24}px)`;}
let f_=0;
function render(f){f_=f;
  // hook
  ws($('h1'),f/14,40);
  const h2=$('h2');const p2=clamp((f-18)/16);h2.style.opacity=p2;h2.style.clipPath=`inset(-20px ${100-100*ease(p2)}% -20px -10px)`;
  // rapor masuk
  const r=$('rapor');const pr=(f-70)/18;r.style.opacity=clamp(pr*3);r.style.transform=`translateY(${(1-ease(pr))*500}px) rotate(${-1.5+(1-ease(pr))*-4}deg)`;
  // highlight
  $('hlA').style.backgroundSize=`${100*ease((f-120)/30)}% 100%`;
  // sticky
  const ps=(f-290)/12;const s=$('stk');s.style.opacity=clamp(ps*4);s.style.transform=`rotate(4deg) scale(${1.25-0.25*back(ps)})`;
  // caption
  cap('c1',105,270); cap('c2',282,420); cap('c3',432,540);
  // end
  $('end').style.opacity=clamp((f-540)/12);
  [...document.querySelectorAll('.el')].forEach((el,i)=>ws(el,(f-546-i*6)/12));
}
render(0);
</script></body></html>"""

open('reel.html', 'w').write(HEAD + BODY + JS)
print('ok')
