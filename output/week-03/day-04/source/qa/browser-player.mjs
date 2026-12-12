// Actual headless mobile-viewport playback/download check. Does not listen to audio.
import { createRequire } from 'node:module';
import http from 'node:http';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
const require=createRequire(import.meta.url);
const {chromium}=require('playwright');

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const dist=path.join(root,'qa/mobile-player/dist');
const hash=p=>crypto.createHash('sha256').update(fs.readFileSync(p)).digest('hex');
const server=http.createServer((req,res)=>{
  const name=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  const file=path.resolve(dist,'.'+(name==='/'?'/index.html':name));
  if (!file.startsWith(dist+path.sep) || !fs.existsSync(file)) {res.writeHead(404);res.end();return;}
  const size=fs.statSync(file).size;
  const type={'.html':'text/html','.mp4':'video/mp4','.png':'image/png','.srt':'application/x-subrip'}[path.extname(file)]||'application/octet-stream';
  let start=0,end=size-1,status=200;
  if(req.headers.range){const m=/bytes=(\d+)-(\d*)/.exec(req.headers.range);if(m){start=Number(m[1]);end=m[2]?Math.min(Number(m[2]),end):end;status=206;}}
  const headers={'Content-Type':type,'Content-Length':end-start+1,'Accept-Ranges':'bytes'};
  if(status===206)headers['Content-Range']=`bytes ${start}-${end}/${size}`;
  res.writeHead(status,headers);fs.createReadStream(file,{start,end}).pipe(res);
});
await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(8767,'127.0.0.1',resolve);});
let browser;
try {
  browser=await chromium.launch({executablePath:'/usr/bin/chromium',headless:true,args:['--no-sandbox','--autoplay-policy=no-user-gesture-required']});
  const page=await browser.newPage({viewport:{width:390,height:844},deviceScaleFactor:1,acceptDownloads:true});
  const errors=[];page.on('pageerror',e=>errors.push(String(e)));
  await page.goto(`http://127.0.0.1:${server.address().port}/`,{waitUntil:'networkidle'});
  await page.waitForFunction(()=>document.querySelector('video').readyState>=2);
  const before=await page.$eval('video',v=>({currentTime:v.currentTime,duration:v.duration,readyState:v.readyState,videoWidth:v.videoWidth,videoHeight:v.videoHeight,controls:v.controls,playsInline:v.playsInline,error:v.error?.message||null}));
  await page.$eval('video',v=>v.play());
  await page.waitForFunction(()=>document.querySelector('video').currentTime>1.05,null,{timeout:15000});
  const playing=await page.$eval('video',v=>({currentTime:v.currentTime,paused:v.paused,readyState:v.readyState,error:v.error?.message||null,decodedFrames:v.getVideoPlaybackQuality().totalVideoFrames,droppedFrames:v.getVideoPlaybackQuality().droppedVideoFrames}));
  if(playing.paused||playing.error||playing.decodedFrames<=0)throw Error('Playback did not advance');
  await page.$eval('video',v=>{v.pause();v.currentTime=2.2;});
  await page.waitForFunction(()=>Math.abs(document.querySelector('video').currentTime-2.2)<.03&&!document.querySelector('video').seeking);
  await page.screenshot({path:path.join(root,'qa/browser-mobile-player.png'),fullPage:true});
  const bounds=await page.$eval('video',v=>{const r=v.getBoundingClientRect();return {x:r.x,y:r.y,width:r.width,height:r.height};});
  if(bounds.x<0||bounds.x+bounds.width>390)throw Error('Mobile player overflows viewport');
  const event=page.waitForEvent('download');await page.locator('a.download').click();const download=await event;
  const saved=path.join(root,'qa/browser-downloaded-video.mp4');await download.saveAs(saved);
  if(hash(saved)!==hash(path.join(root,'video.mp4')))throw Error('Downloaded bytes differ');
  if(errors.length)throw Error(errors.join('\n'));
  const result={status:'PASS',test:'Actual Chromium headless play/seek/download at mobile viewport; not a physical phone or auditory review.',chromium:execFileSync('/usr/bin/chromium',['--version'],{encoding:'utf8'}).trim(),playwrightVersion:require('playwright/package.json').version,node:process.version,viewport:{width:390,height:844},before,playing,seekSeconds:2.2,videoBounds:bounds,download:{suggestedFilename:download.suggestedFilename(),sha256:hash(saved),matchesMaster:true},pageErrors:errors,publication:'Ephemeral localhost-only QA server; not deployed or published.'};
  fs.writeFileSync(path.join(root,'qa/browser-player-check.json'),JSON.stringify(result,null,2)+'\n');
  console.log(JSON.stringify(result,null,2));
} finally {if(browser)await browser.close();await new Promise(resolve=>server.close(resolve));}
