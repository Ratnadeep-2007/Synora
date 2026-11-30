// Live read-only deployment checks; authenticates with the existing demo account.
const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
const root=path.resolve(__dirname,'..'),dir=path.join(root,'artifacts/render_check_20261018');fs.mkdirSync(dir,{recursive:true});
const origin='https://synora-frontend.onrender.com',base='https://synora-oduz.onrender.com';
const report={checked_at:new Date().toISOString(),frontend:origin,backend:base,api:[],browser:{checks:[],failed_requests:[],http_errors:[],console_errors:[]}};
const env=file=>Object.fromEntries(fs.readFileSync(path.join(root,file),'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(x=>/^[A-Z_]+=/.test(x)).map(x=>{const i=x.indexOf('=');return[x.slice(0,i),x.slice(i+1).replace(/^['"]|['"]$/g,'')]}));
const credentials=env('.env.sample-admin'),config=env('.env.vexa-live-test');
const save=()=>fs.writeFileSync(path.join(dir,'results.json'),JSON.stringify(report,null,2));
async function probe(method,url,{headers={},body,expected=200,saveData=false}={}){
 const start=Date.now();try{
  const r=await fetch(url,{method,headers:{Origin:origin,...headers},body:body?JSON.stringify(body):undefined,signal:AbortSignal.timeout(90000)});
  const text=await r.text();let data;try{data=JSON.parse(text)}catch{data=null}
  const result={method,url,status:r.status,expected,passed:r.status===expected,milliseconds:Date.now()-start,cors:r.headers.get('access-control-allow-origin')};
  if(saveData)result.data=data;
  report.api.push(result);save();console.log(method,new URL(url).pathname,r.status,result.milliseconds+'ms');
  return {response:r,data};
 }catch(e){report.api.push({method,url,passed:false,error:e.message,milliseconds:Date.now()-start});save();throw e;}
}
async function apiChecks(){
 const warm=await Promise.allSettled([
  probe('GET',base+'/health',{saveData:true}),
  probe('OPTIONS',base+'/projects',{headers:{'Access-Control-Request-Method':'GET','Access-Control-Request-Headers':'authorization,content-type'}}),
  probe('GET',base+'/projects',{expected:401}),
 ]);for(const x of warm)if(x.status==='rejected')console.error('API probe:',x.reason.message);
 const login=await fetch(config.NEON_AUTH_BASE_URL+'/sign-in/email',{method:'POST',headers:{Origin:origin,'Content-Type':'application/json'},body:JSON.stringify({email:credentials.SAMPLE_ADMIN_EMAIL,password:credentials.SAMPLE_ADMIN_PASSWORD}),signal:AbortSignal.timeout(30000)});
 report.auth={status:login.status,passed:login.ok};save();
 if(!login.ok)throw Error('Demo sign-in HTTP '+login.status);
 const session=await login.json();if(!session.token)throw Error('Sign-in returned no token');
 const headers={Authorization:'Bearer '+session.token};
 const results=await Promise.allSettled([
  probe('GET',base+'/auth/workspace-access',{headers,saveData:true}),
  probe('GET',base+'/projects',{headers}),
  probe('GET',base+'/vexa/meetings/active',{headers}),
 ]);for(const x of results)if(x.status==='rejected')console.error('Authenticated probe:',x.reason.message);
}
async function browserChecks(){
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1440,height:1000}});
 page.on('requestfailed',r=>report.browser.failed_requests.push({path:new URL(r.url()).pathname,error:r.failure()?.errorText}));
 page.on('response',r=>{if(r.status()>=400&&[origin,base].some(x=>r.url().startsWith(x)))report.browser.http_errors.push({path:new URL(r.url()).pathname,status:r.status()})});
 page.on('pageerror',e=>report.browser.console_errors.push(e.message.slice(0,300)));
 try{
  const response=await page.goto(origin,{waitUntil:'domcontentloaded',timeout:120000});
  report.browser.checks.push({check:'Frontend navigation',status:response.status()});
  await page.getByLabel('Email',{exact:true}).fill(credentials.SAMPLE_ADMIN_EMAIL,{timeout:30000});
  await page.getByLabel('Password',{exact:true}).fill(credentials.SAMPLE_ADMIN_PASSWORD);
  await page.getByRole('button',{name:'Sign in',exact:true}).click();
  await page.getByText('Good to have you back.',{exact:true}).waitFor({timeout:90000});
  report.browser.checks.push({check:'Sign-in opens workspace',passed:true});
  await page.waitForTimeout(4000);
  await page.screenshot({path:path.join(dir,'workspace.png'),fullPage:true});save();
  await page.reload({waitUntil:'domcontentloaded'});
  await page.getByText('Good to have you back.',{exact:true}).waitFor({timeout:60000});
  report.browser.checks.push({check:'Session restored after reload',passed:true});
  await page.getByRole('button',{name:'Open meetings',exact:true}).click();
  await page.getByRole('button',{name:/^Project Context\b/}).click();
  await page.waitForTimeout(4000);
  fs.writeFileSync(path.join(dir,'context_page_text.txt'),await page.locator('body').innerText());
  await page.screenshot({path:path.join(dir,'project_context.png'),fullPage:true});
  report.browser.checks.push({check:'Project Context tab opened',passed:true});
 }catch(e){report.browser.error=e.message;await page.screenshot({path:path.join(dir,'browser_failure.png'),fullPage:true}).catch(()=>{});console.error('Browser:',e.message.slice(0,250));}
 finally{save();await browser.close();}
}
async function main(){
 if(process.argv.includes('--browser-only')){
  const previous=JSON.parse(fs.readFileSync(path.join(dir,'results.json'),'utf8'));
  Object.assign(report,{api:previous.api,auth:previous.auth,api_checked_at:previous.checked_at});
  await browserChecks();console.log('Saved browser check to',dir);return;
 }
 const tasks=await Promise.allSettled([apiChecks(),browserChecks()]);
 tasks.forEach((r,i)=>{if(r.status==='rejected')report[i===0?'api_error':'browser_error']=r.reason.message});save();
 console.log('Saved deployment check to',dir);
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
