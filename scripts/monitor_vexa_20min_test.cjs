// Observes the real recording; never submits a fixture transcript to the pipeline.
const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),dir=path.join(root,'artifacts/vexa_20min_test');
const capture=JSON.parse(fs.readFileSync(path.join(dir,'capture_state.json')));
const session=JSON.parse(fs.readFileSync(path.join(root,'.env.vexa-test-session.json')));
const base='http://127.0.0.1:8001',id=capture.capture.meeting_id;
const headers={Authorization:'Bearer '+session.token,'Content-Type':'application/json'};
async function request(method,p){const r=await fetch(base+p,{method,headers,signal:AbortSignal.timeout(60000)});const data=await r.json();if(!r.ok)throw Error(p+' HTTP '+r.status);return data;}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
async function main(){
 let stopped=false,hostStartedAt=null;
 for(let tick=0;tick<160;tick++){
  const hostMode=process.env.SYNORA_AUDIO_MODE==='host';
  const hostFile=path.join(dir,'host_audio_playback.json');
  const audio=hostMode?(fs.existsSync(hostFile)?JSON.parse(fs.readFileSync(hostFile)):{status:'waiting_for_host_playback'}):JSON.parse(fs.readFileSync(path.join(dir,'audio_participant_state.json')));
  if(hostMode&&audio.status==='playing'&&!hostStartedAt)hostStartedAt=Date.now();
  const status=await request('GET','/vexa/meetings/'+id);
  fs.appendFileSync(path.join(dir,'capture_observations.jsonl'),JSON.stringify({at:new Date().toISOString(),audio_status:audio.status,capture:status})+'\n');
  fs.writeFileSync(path.join(dir,'latest_capture_status.json'),JSON.stringify(status,null,2));
  console.log(new Date().toISOString(),audio.status,status.status,status.entries_count);
  if(audio.status==='playback_complete'&&!stopped){
   if(hostMode&&(!hostStartedAt||Date.now()-hostStartedAt<1180000||audio.current_time<1198))throw Error('Host playback finished without an observed full 20-minute run; inspect playback timeline.');
   const stop=await request('POST','/vexa/meetings/'+id+'/stop');
   fs.writeFileSync(path.join(dir,'stop_response.json'),JSON.stringify(stop,null,2));stopped=true;
  }
  if(status.processed){
   for(const [label,p] of Object.entries({meeting:'/meetings/'+id,transcript:'/meetings/'+id+'/transcript',canvas:'/meetings/'+id+'/canvas',state:'/projects/'+capture.known_project.id+'/state',candidates:'/projects/'+capture.known_project.id+'/intelligence/candidates',projects:'/projects'})){
    try{const data=await request('GET',p);fs.writeFileSync(path.join(dir,'result_'+label+'.json'),JSON.stringify(data,null,2));}catch(e){console.error(label,e.message);}
   }
   const retry=await request('POST','/vexa/meetings/'+id+'/process');
   fs.writeFileSync(path.join(dir,'idempotent_retry.json'),JSON.stringify(retry,null,2));
   console.log('Real capture pipeline completed; result artifacts saved.');return;
  }
  if(status.status==='failed'){console.error('Capture failed:',status.error);return;}
  if(audio.status==='failed'&&!stopped){console.error('Audio guest failed; capture remains open for recovery.');return;}
  await sleep(20000);
 }
 throw Error('Observation time limit reached; inspect saved state.');
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
