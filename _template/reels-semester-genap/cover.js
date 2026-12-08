const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/reel.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>{render(330);document.querySelectorAll('.cap').forEach(c=>c.style.opacity=0);
 document.getElementById('hook').style.top='290px';document.getElementById('h1').style.fontSize='150px';document.getElementById('h2').style.fontSize='104px';
 const r=document.getElementById('rapor');r.style.top='920px';document.getElementById('stk').style.top='1380px';});
require('fs').mkdirSync('out',{recursive:true});
await p.screenshot({path:'out/2027-01-04-semester-genap-cek-1-hal-cover.png'});await b.close()})();
