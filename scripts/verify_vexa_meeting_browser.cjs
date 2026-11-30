const fs=require('node:fs'),path=require('node:path');
const {chromium}=require('C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
const root=path.resolve(__dirname,'..'),dir=path.join(root,'artifacts/vexa_20min_test');
const credentials=Object.fromEntries(fs.readFileSync(path.join(root,'.env.sample-admin'),'utf8').replace(/^\uFEFF/,'').split(/\r?\n/).filter(x=>/^[A-Z_]+=/.test(x)).map(x=>{let i=x.indexOf('=');return[x.slice(0,i),x.slice(i+1).replace(/^['"]|['"]$/g,'')]}));
async function main(){
 for(let attempt=0;!fs.existsSync(path.join(dir,'result_canvas.json'));attempt++){
  if(attempt>=90)throw Error('Timed out waiting for the real pipeline canvas result');
  await new Promise(resolve=>setTimeout(resolve,10000));
 }
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1600,height:1050}});
 const checks=[],failed=[];
 page.on('requestfailed',r=>failed.push({path:new URL(r.url()).pathname,error:r.failure()?.errorText}));
 try{
  await page.goto(credentials.SAMPLE_FRONTEND_URL,{waitUntil:'domcontentloaded',timeout:120000});
  await page.getByLabel('Email',{exact:true}).fill(credentials.SAMPLE_ADMIN_EMAIL);
  await page.getByLabel('Password',{exact:true}).fill(credentials.SAMPLE_ADMIN_PASSWORD);
  await page.getByRole('button',{name:'Sign in',exact:true}).click();
  await page.getByText('Good to have you back.',{exact:true}).waitFor({timeout:90000});checks.push('Live Render login succeeded');
  await page.getByRole('button',{name:/^Meetings\b/}).click();
  await page.getByText('Google Meet (Vexa capture)',{exact:true}).first().waitFor({timeout:60000});
  await page.getByText('Google Meet (Vexa capture)',{exact:true}).first().click();
  await page.getByRole('button',{name:'Meeting Canvas',exact:true}).waitFor({timeout:60000});
  await page.locator('.excalidraw').first().waitFor({timeout:180000});
  await page.waitForTimeout(4000);
  await page.screenshot({path:path.join(dir,'live_meeting_canvas.png'),fullPage:true});checks.push('Live meeting Excalidraw surface rendered');
  fs.writeFileSync(path.join(dir,'live_meeting_page_text.txt'),await page.locator('body').innerText());
 }catch(e){checks.push('FAIL: '+e.message);await page.screenshot({path:path.join(dir,'live_browser_failure.png'),fullPage:true});throw e;}
 finally{fs.writeFileSync(path.join(dir,'browser_results.json'),JSON.stringify({checks,failed_requests:failed},null,2));await browser.close();console.log(checks.join('\n'));}
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
