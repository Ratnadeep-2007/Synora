const fs = require('node:fs');
const path = require('node:path');
const dir=path.resolve(__dirname,'../artifacts/vexa_20min_test');
const fixture=JSON.parse(fs.readFileSync(path.join(dir,'ground_truth.json'),'utf8'));
function data(bytes){
 let format, pcm;
 for(let offset=12;offset+8<=bytes.length;){
  const name=bytes.toString('ascii',offset,offset+4), size=bytes.readUInt32LE(offset+4);
  if(name==='fmt ')format={channels:bytes.readUInt16LE(offset+10),rate:bytes.readUInt32LE(offset+12),bits:bytes.readUInt16LE(offset+22)};
  if(name==='data')pcm=bytes.subarray(offset+8,offset+8+size);
  offset+=8+size+(size%2);
 }
 if(!pcm||format.channels!==1||format.rate!==48000||format.bits!==16)throw Error('Unexpected PCM format');
 return pcm;
}
function header(length){const b=Buffer.alloc(44);b.write('RIFF');b.writeUInt32LE(36+length,4);b.write('WAVE',8);b.write('fmt ',12);b.writeUInt32LE(16,16);b.writeUInt16LE(1,20);b.writeUInt16LE(1,22);b.writeUInt32LE(48000,24);b.writeUInt32LE(96000,28);b.writeUInt16LE(2,32);b.writeUInt16LE(16,34);b.write('data',36);b.writeUInt32LE(length,40);return b;}
const turns=fixture.entries.map(e=>data(fs.readFileSync(path.join(dir,`turn_${String(e.index).padStart(2,'0')}.wav`))));
const total=turns.reduce((n,b)=>n+b.length,0),target=1200*96000;
if(total>target)throw Error('Speech exceeds 20 minutes; resynthesize faster rather than truncating it.');
const gap=Math.floor((target-total)/turns.length/2)*2;
const pcm=Buffer.alloc(target);let cursor=0;
turns.forEach((turn,i)=>{fixture.entries[i].start_seconds=cursor/96000;turn.copy(pcm,cursor);cursor+=turn.length;fixture.entries[i].end_seconds=cursor/96000;cursor+=gap;});
fs.writeFileSync(path.join(dir,'meeting_20min_three_speakers.wav'),Buffer.concat([header(target),pcm]));
const pre=120*96000;
const file=fs.openSync(path.join(dir,'meeting_with_120s_preroll.wav'),'w');
fs.writeSync(file,header(target+pre));fs.writeSync(file,Buffer.alloc(pre));fs.writeSync(file,pcm);fs.closeSync(file);
fixture.audio={sample_rate:48000,channels:1,bits:16,duration_seconds:1200,speech_seconds:total/96000,gap_seconds:gap/96000,transport_preroll_seconds:120};
fs.writeFileSync(path.join(dir,'ground_truth.json'),JSON.stringify(fixture,null,2));
const stamp=n=>`${String(Math.floor(n/60)).padStart(2,'0')}:${String(Math.floor(n%60)).padStart(2,'0')}`;
fs.writeFileSync(path.join(dir,'ground_truth_transcript.txt'),fixture.entries.map(e=>`[${stamp(e.start_seconds)}] ${e.speaker}: ${e.text}`).join('\n\n')+'\n');
console.log(JSON.stringify(fixture.audio));
