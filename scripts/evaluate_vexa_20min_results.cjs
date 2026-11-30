const fs=require('node:fs'),path=require('node:path');
const dir=path.resolve(__dirname,'../artifacts/vexa_20min_test');
const read=name=>JSON.parse(fs.readFileSync(path.join(dir,name),'utf8'));
function tokens(text){return text.toLowerCase().replace(/[^a-z0-9 ]/g,' ').split(/\s+/).filter(Boolean)}
// Align the reference within the capture: host speech before/after the fixture
// is excluded, but errors within the aligned span remain counted.
function alignedDistance(reference,hypothesis){let prev=new Uint32Array(hypothesis.length+1);for(let i=1;i<=reference.length;i++){let next=new Uint32Array(hypothesis.length+1);next[0]=i;for(let j=1;j<=hypothesis.length;j++)next[j]=Math.min(prev[j]+1,next[j-1]+1,prev[j-1]+(reference[i-1]===hypothesis[j-1]?0:1));prev=next;}return Math.min(...prev);}
const transcript=read('result_transcript.json'),fixture=read('ground_truth.json'),playback=read('host_audio_playback.json');
const entries=[...(transcript.entries||[])].sort((a,b)=>String(a.start_time).localeCompare(String(b.start_time)));
const actual=entries.map(x=>x.text).join(' '),completed=fixture.entries.filter(x=>x.end_seconds<=playback.current_time);
const reference=tokens(completed.map(x=>x.text).join(' ')),hypothesis=tokens(actual);
const canvas=read('result_canvas.json'),artifact=canvas.artifact||{},elements=(artifact.elements||[]).filter(e=>!e.isDeleted);
const state=read('result_state.json'),projects=read('result_projects.json');
const evaluation={
 captured_playback_seconds:playback.current_time,fixture_seconds:fixture.duration_seconds,
 complete_fixture_turns:completed.length,transcript_entries:entries.length,
 recognized_speaker_labels:[...new Set(entries.map(x=>x.participant_display_name||x.participant_id||'unknown'))],
 approximate_word_error_rate:alignedDistance(reference,hypothesis)/reference.length,
 word_error_method:'Semiglobal word alignment against the 56 complete played fixture turns; excludes unmatched capture prefix/suffix. This is an approximate diagnostic, not a diarization or semantic-routing score.',
 recognized_terms:Object.fromEntries(Object.entries({harbor:/harbou?r\s+inventory/i,nimbus:/nimbus/i,postgresql:/postgre/i,mongodb:/mongo/i,offline:/offline/i,budget:/fifty\s+thousand|50[,.]?000/i}).map(([k,r])=>[k,r.test(actual)])),
 unknown_project_was_created:projects.some(p=>/nimbus\s+cold\s+chain/i.test(p.name)),
 known_memory_version:state.current_version,
 known_memory_mentions_unknown_project:/nimbus|cold chain/i.test(JSON.stringify(state)),
 canvas:{elements:elements.length,text_elements:elements.filter(x=>x.type==='text').length,text_elements_without_fixed_sizing:elements.filter(x=>x.type==='text'&&x.autoResize!==false).length,version:artifact.version,reason:canvas.reason},
};
fs.writeFileSync(path.join(dir,'evaluation.json'),JSON.stringify(evaluation,null,2));
fs.writeFileSync(path.join(dir,'actual_captured_transcript.txt'),entries.map(x=>'['+x.start_time+'] '+(x.participant_display_name||'Unknown Speaker')+': '+x.text).join('\n\n'));
fs.writeFileSync(path.join(dir,'meeting_canvas.excalidraw'),JSON.stringify({type:'excalidraw',version:2,source:'Synora real Vexa capture',elements:artifact.elements||[],appState:{viewBackgroundColor:'#ffffff'},files:{}},null,2));
console.log(JSON.stringify(evaluation,null,2));
