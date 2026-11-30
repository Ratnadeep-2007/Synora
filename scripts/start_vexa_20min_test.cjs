const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),dir=path.join(root,'artifacts/vexa_20min_test');
function env(file){return Object.fromEntries(fs.readFileSync(path.join(root,file),'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(x=>/^[A-Z_]+=/.test(x)).map(x=>{let i=x.indexOf('=');return[x.slice(0,i),x.slice(i+1).replace(/^['"]|['"]$/g,'')]}));}
async function main(){
 const credentials=env('.env.sample-admin'),config=env('.env.vexa-live-test');
 const response=await fetch(config.NEON_AUTH_BASE_URL+'/sign-in/email',{method:'POST',headers:{Origin:credentials.SAMPLE_FRONTEND_URL,'Content-Type':'application/json'},body:JSON.stringify({email:credentials.SAMPLE_ADMIN_EMAIL,password:credentials.SAMPLE_ADMIN_PASSWORD}),signal:AbortSignal.timeout(30000)});
 if(!response.ok)throw Error('Sample auth HTTP '+response.status);
 const login=await response.json();if(!login.token)throw Error('No auth session');
 fs.writeFileSync(path.join(root,'.env.vexa-test-session.json'),JSON.stringify({token:login.token}));
 const headers={Authorization:'Bearer '+login.token,'Content-Type':'application/json'};
 async function call(method,p,body){const r=await fetch('http://127.0.0.1:8001'+p,{method,headers,body:body?JSON.stringify(body):undefined,signal:AbortSignal.timeout(60000)});let t=await r.text();if(!r.ok)throw Error(`${p}: ${r.status} ${t.slice(0,300)}`);return JSON.parse(t);}
 const access=await call('GET','/auth/workspace-access');console.log('Workspace:',JSON.stringify(access));
 const projects=await call('GET','/projects');
 if(!projects.some(x=>x.name==='Harbor Inventory Demo'))throw Error('Known project absent');
 if(projects.some(x=>x.name==='Nimbus Cold Chain'))throw Error('Unknown project already exists');
 const result=await call('POST','/vexa/meetings/start',{meeting_url:'https://meet.google.com/dei-ubns-dup'});
 const state={started_at:new Date().toISOString(),meeting_url:'https://meet.google.com/dei-ubns-dup',known_project:projects.find(x=>x.name==='Harbor Inventory Demo'),unknown_project:'Nimbus Cold Chain',capture:result,api:'http://127.0.0.1:8001'};
 fs.writeFileSync(path.join(dir,'capture_state.json'),JSON.stringify(state,null,2));console.log('Capture:',JSON.stringify(result));
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
