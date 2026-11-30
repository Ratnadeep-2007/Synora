// Restricted local player: exposes only the generated fixture and playback status.
const http=require('node:http'),fs=require('node:fs'),path=require('node:path');
const dir=path.resolve(__dirname,'../artifacts/vexa_20min_test');
const audio=path.join(dir,'meeting_20min_three_speakers.wav');
const stateFile=path.join(dir,'host_audio_playback.json');
let state={status:'ready',discussion_seconds:1200};
const html=`<!doctype html><html lang="en"><meta charset="utf-8"><title>Synora meeting audio test</title><style>body{font:18px system-ui;max-width:760px;margin:70px auto;padding:24px;color:#171717;background:#fafafa}h1{font-size:30px}audio{width:100%;margin:24px 0}li{margin:12px 0}.status{padding:16px;border:1px solid #ddd;border-radius:10px}</style><h1>Synora: 20-minute meeting test</h1><p>Three synthetic voices discuss Harbor Inventory Demo and Nimbus Cold Chain.</p><ol><li>In Google Meet, click <strong>Present now → A tab</strong>.</li><li>Select this tab and enable <strong>Share tab audio</strong>.</li><li>Mute your microphone, then press play below.</li></ol><audio id="audio" controls preload="metadata" src="/discussion.wav"></audio><p class="status" id="status">Ready. Share this tab with audio before pressing play.</p><p>Keep the meeting and this tab open until playback finishes.</p><script>const a=document.getElementById('audio'),s=document.getElementById('status');async function report(event){s.textContent=event+' — '+Math.floor(a.currentTime)+' / 1200 seconds';await fetch('/status',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({status:event,current_time:a.currentTime,duration:a.duration||1200,at:new Date().toISOString()})})}a.addEventListener('play',()=>report('playing'));a.addEventListener('pause',()=>report(a.ended?'playback_complete':'paused'));a.addEventListener('ended',()=>report('playback_complete'));setInterval(()=>{if(!a.paused)report('playing')},5000)</script></html>`;
http.createServer((req,res)=>{
 if(req.method==='GET'&&req.url==='/'){res.writeHead(200,{'Content-Type':'text/html;charset=utf-8'});return res.end(html);}
 if(req.method==='GET'&&req.url==='/status'){res.writeHead(200,{'Content-Type':'application/json'});return res.end(JSON.stringify(state));}
 if(req.method==='POST'&&req.url==='/status'){
  let body='';req.on('data',chunk=>{body+=chunk;if(body.length>4096)req.destroy()});req.on('end',()=>{try{state=JSON.parse(body);fs.writeFileSync(stateFile,JSON.stringify(state,null,2));res.writeHead(200);res.end('ok')}catch{res.writeHead(400);res.end()}});return;
 }
 if(req.method==='GET'&&req.url==='/discussion.wav'){
  const size=fs.statSync(audio).size,range=/^bytes=(\d+)-(\d*)$/.exec(req.headers.range||'');
  const start=range?Number(range[1]):0,end=range&&range[2]?Math.min(Number(range[2]),size-1):size-1;
  if(start>=size||end<start){res.writeHead(416);return res.end();}
  res.writeHead(range?206:200,{'Content-Type':'audio/wav','Accept-Ranges':'bytes','Content-Length':end-start+1,...(range?{'Content-Range':'bytes '+start+'-'+end+'/'+size}:{})});
  return fs.createReadStream(audio,{start,end}).pipe(res);
 }
 res.writeHead(404);res.end();
}).listen(8002,'127.0.0.1',()=>console.log('Audio player: http://127.0.0.1:8002'));
