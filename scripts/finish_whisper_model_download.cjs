const fs=require('node:fs'),path=require('node:path'),crypto=require('node:crypto');
const {Readable}=require('node:stream'),{pipeline}=require('node:stream/promises');
const dir=path.resolve(__dirname,'../artifacts/vexa_20min_test/whisper_model_assets');
const target=path.join(dir,'model.bin');
const url='https://huggingface.co/Systran/faster-whisper-small.en/resolve/main/model.bin';
async function main(){
 const head=await fetch(url,{method:'HEAD',redirect:'manual'});
 const total=Number(head.headers.get('x-linked-size'));
 const expectedHash=(head.headers.get('x-linked-etag')||'').replaceAll('"','');
 if(!total||!/^[a-f0-9]{64}$/.test(expectedHash))throw Error('Missing upstream model integrity metadata');
 const prefix=fs.statSync(target).size;
 if(prefix>total)throw Error('Local model is larger than upstream model');
 const count=6,chunk=Math.ceil((total-prefix)/count);
 const parts=await Promise.all(Array.from({length:count},async(_,i)=>{
  const start=prefix+i*chunk,end=Math.min(total-1,start+chunk-1);
  if(start>end)return null;
  const file=path.join(dir,'model-part-'+i+'.download');
  const r=await fetch(url,{headers:{Range:'bytes='+start+'-'+end},signal:AbortSignal.timeout(180000)});
  if(r.status!==206||r.headers.get('content-range')!=='bytes '+start+'-'+end+'/'+total)throw Error('Invalid range response for part '+i);
  await pipeline(Readable.fromWeb(r.body),fs.createWriteStream(file));
  if(fs.statSync(file).size!==end-start+1)throw Error('Incomplete model part '+i);
  console.log('Model part completed:',i);return file;
 }));
 for(const part of parts.filter(Boolean)){fs.appendFileSync(target,fs.readFileSync(part));fs.unlinkSync(part);}
 const hash=crypto.createHash('sha256');
 for await(const chunk of fs.createReadStream(target))hash.update(chunk);
 if(fs.statSync(target).size!==total||hash.digest('hex')!==expectedHash)throw Error('Model integrity verification failed');
 console.log('Full Whisper model downloaded and SHA-256 verified:',total,'bytes');
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
