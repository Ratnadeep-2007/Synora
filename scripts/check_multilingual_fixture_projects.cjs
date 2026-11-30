const fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
function env(file){return Object.fromEntries(fs.readFileSync(path.join(root,file),'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(x=>/^[A-Z_]+=/.test(x)).map(x=>{let i=x.indexOf('=');return[x.slice(0,i),x.slice(i+1).replace(/^['"]|['"]$/g,'')]}));}
async function main(){
 const credentials=env('.env.sample-admin'),config=env('.env.vexa-live-test');
 const r=await fetch(config.NEON_AUTH_BASE_URL+'/sign-in/email',{method:'POST',headers:{Origin:credentials.SAMPLE_FRONTEND_URL,'Content-Type':'application/json'},body:JSON.stringify({email:credentials.SAMPLE_ADMIN_EMAIL,password:credentials.SAMPLE_ADMIN_PASSWORD}),signal:AbortSignal.timeout(30000)});
 if(!r.ok)throw Error('Sign-in HTTP '+r.status);
 const login=await r.json();if(!login.token)throw Error('No session returned');
 const projectsResponse=await fetch('https://synora-oduz.onrender.com/projects',{headers:{Authorization:'Bearer '+login.token,Origin:credentials.SAMPLE_FRONTEND_URL},signal:AbortSignal.timeout(90000)});
 if(!projectsResponse.ok)throw Error('Project read HTTP '+projectsResponse.status);
 const projects=await projectsResponse.json();
 const check={verified_at:new Date().toISOString(),source:'Authenticated production GET /projects',known_project:'Harbor Inventory Demo',known_exists:projects.some(x=>x.name==='Harbor Inventory Demo'),unknown_projects:['BhashaBridge Learning Studio','ArogyaRoute Rural Shuttle'],unknown_names_already_initialized:projects.filter(x=>['BhashaBridge Learning Studio','ArogyaRoute Rural Shuttle'].includes(x.name)).map(x=>x.name),projects:projects.map(x=>({id:x.id,name:x.name}))};
 fs.writeFileSync(path.join(root,'artifacts/multilingual_5min_20261017/project_snapshot.json'),JSON.stringify(check,null,2));
 console.log(JSON.stringify({known_exists:check.known_exists,unknown_names_already_initialized:check.unknown_names_already_initialized}));
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
