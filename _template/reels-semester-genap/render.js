const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/reel.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const N=630;require('fs').mkdirSync('out',{recursive:true});
const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-i','-','-i','music.mp3','-filter_complex','[1:a]atrim=0:21,afade=t=in:d=0.3,afade=t=out:st=19.4:d=1.6,volume=0.9[a]','-map','0:v','-map','[a]','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','out/2027-01-04-semester-genap-cek-1-hal.mp4'],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<N;f++){await p.evaluate(f=>render(f),f);const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();ff.on('close',()=>b.close());})();
