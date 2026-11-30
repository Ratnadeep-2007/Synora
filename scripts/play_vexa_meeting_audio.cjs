// A real Meet guest supplies the audio through a synthetic microphone.
// The Vexa bot must capture it from the meeting; no recording is injected into Vexa.
const fs=require('node:fs'),path=require('node:path');
const linux=process.platform==='linux';
const {chromium}=require(linux?'/app/node_modules/.pnpm/node_modules/playwright-extra':'C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
if(linux)chromium.use(require('/app/node_modules/.pnpm/node_modules/puppeteer-extra-plugin-stealth')());
const dir=process.env.SYNORA_AUDIO_ARTIFACT_DIR||path.resolve(__dirname,'../artifacts/vexa_20min_test');
const stateFile=path.join(dir,'audio_participant_state.json');
let state={started_at:new Date().toISOString(),status:'launching',preroll_seconds:120,discussion_seconds:1200};
const save=()=>fs.writeFileSync(stateFile,JSON.stringify(state,null,2));
async function main(){
 const browser=await chromium.launch({...(!linux?{channel:'msedge'}:{}),headless:!linux,ignoreDefaultArgs:['--enable-automation'],args:[
  ...(linux?['--no-sandbox','--disable-dev-shm-usage']:[]),
  '--disable-blink-features=AutomationControlled',
  '--use-fake-device-for-media-stream','--use-fake-ui-for-media-stream',
  '--use-file-for-fake-audio-capture='+path.join(dir,'meeting_with_120s_preroll.wav'),
  '--autoplay-policy=no-user-gesture-required',
 ]});
 const context=await browser.newContext({permissions:['microphone','camera'],viewport:{width:1440,height:1000}});
 await context.addInitScript(()=>{
  Object.defineProperty(navigator,'webdriver',{get:()=>undefined});
  const original=navigator.mediaDevices?.getUserMedia.bind(navigator.mediaDevices);
  if(!original)return;
  navigator.mediaDevices.getUserMedia=async constraints=>{
   const stream=await original(constraints);
   if(constraints.audio&&stream.getAudioTracks().length){
    const probe={startedAt:Date.now(),maxRms:0,lastRms:0};
    window.__synoraAudioProbe=probe;
    try{
     const audio=new AudioContext();const analyser=audio.createAnalyser();
     const source=audio.createMediaStreamSource(new MediaStream(stream.getAudioTracks().map(t=>t.clone())));
     const silence=audio.createGain();silence.gain.value=0;
     source.connect(analyser);analyser.connect(silence);silence.connect(audio.destination);
     const values=new Float32Array(analyser.fftSize);
     setInterval(()=>{analyser.getFloatTimeDomainData(values);const rms=Math.sqrt(values.reduce((s,x)=>s+x*x,0)/values.length);probe.lastRms=rms;probe.maxRms=Math.max(probe.maxRms,rms);},500);
    }catch{}
   }
   return stream;
  };
 });
 const page=await context.newPage();
 try{
  save();
  await page.goto('https://meet.google.com/dei-ubns-dup',{waitUntil:'domcontentloaded',timeout:90000});
  const name=page.locator('input[placeholder="Your name"]:visible,input[aria-label="Your name"]:visible').first();
  try {await name.waitFor({state:'visible',timeout:45000});await name.fill('Synora Audio Test');}
  catch(e){state.page_text=(await page.locator('body').innerText()).slice(0,2500);await page.screenshot({path:path.join(dir,'audio_guest_failure.png')});save();throw e;}
  const camera=page.getByRole('button',{name:/turn off camera/i});
  if(await camera.count())await camera.first().click();
  const join=page.getByRole('button',{name:/^(Ask to join|Join now)$/i});
  await page.screenshot({path:path.join(dir,'audio_guest_prejoin.png')});
  if(!await join.count()){
   state.status='cannot_join';state.page_text=(await page.locator('body').innerText()).slice(0,2500);save();
   throw Error('Google Meet did not offer a guest join button; see audio_participant_state.json');
  }
  await join.first().click();state.status='awaiting_admission';state.join_requested_at=new Date().toISOString();save();
  console.log('Audio guest requested admission. Admit Synora Audio Test.',new Date().toISOString());
  let joined=false;
  for(let tick=0;tick<100;tick++){
   await page.waitForTimeout(15000);
   const leave=page.getByRole('button',{name:/leave call/i});
   if(await leave.count()){
    if(!joined){joined=true;state.joined_at=new Date().toISOString();console.log('Audio guest joined:',state.joined_at);}
    state.status='joined';
   }
   state.probe=await page.evaluate(()=>window.__synoraAudioProbe||null);
   state.checked_at=new Date().toISOString();save();
   await page.screenshot({path:path.join(dir,'audio_guest_latest.png')});
   console.log('Audio participant:',state.status,'capture seconds:',state.probe?Math.round((Date.now()-state.probe.startedAt)/1000):'unknown','peak:',state.probe?.maxRms??'unavailable');
   if(!joined&&tick>=7){
    await page.screenshot({path:path.join(dir,'audio_guest_waiting.png')});
    state.page_text=(await page.locator('body').innerText()).slice(0,1500);save();
    throw Error('Audio guest was not admitted within two minutes; discussion must be restarted to preserve its beginning.');
   }
   if(joined&&state.probe&&Date.now()-state.probe.startedAt>=1325000){
    state.status='playback_complete';save();
    await page.screenshot({path:path.join(dir,'audio_playback_complete.png')});
    if(await leave.count())await leave.first().click();
    console.log('Full twenty minute discussion finished.');return;
   }
  }
  throw Error('Playback observation timed out');
 }finally{await browser.close();}
}
main().catch(e=>{state.status='failed';state.error=e.message;save();console.error(e.message);process.exitCode=1;});
