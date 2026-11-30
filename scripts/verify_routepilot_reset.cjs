const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
const dir = path.resolve(__dirname, '../artifacts/routepilot_reset_20261027');
const meeting = JSON.parse(fs.readFileSync(path.join(dir, 'ingest_receipt.json'), 'utf8'));
const report = { errors: [], requests: [] };
(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  const page = await browser.newPage({ viewport: { width: 1600, height: 1100 } });
  try {
    await page.addInitScript(() => localStorage.setItem('synesis_user_id', 'usr_muj84tlniw01yh5w'));
    page.on('pageerror', e => report.errors.push(e.message.slice(0, 200)));
    page.on('response', r => { if (r.url().includes(':8000/') && (r.url().includes('canvas') || r.url().includes('atlas'))) report.requests.push({ path: new URL(r.url()).pathname, status: r.status() }); });
    await page.goto('http://127.0.0.1:3002', { waitUntil: 'domcontentloaded', timeout: 120000 });
    await page.getByRole('button', { name: 'Open meetings', exact: true }).waitFor({ timeout: 90000 });
    await page.screenshot({ path: path.join(dir, 'home.png'), fullPage: true });
    await page.getByRole('button', { name: 'Open meetings', exact: true }).click();
    await page.getByPlaceholder('Search meetings by title or ID...').fill(meeting.meeting_id);
    await page.getByText('Inspect Memory', { exact: true }).click({ timeout: 60000 });
    await page.locator('.excalidraw canvas').first().waitFor({ timeout: 90000 });
    await page.waitForTimeout(2000);
    report.transcript_turns = await page.locator('#meeting-transcript article').count();
    report.note_sections = await page.locator('#meeting-bullet-notes h3').allTextContents();
    report.meeting_canvas_layers = await page.locator('.excalidraw canvas').count();
    await page.screenshot({ path: path.join(dir, 'meeting_canvas.png'), fullPage: true });
    await page.getByText('Atlas', { exact: true }).click();
    await page.locator('.excalidraw canvas').first().waitFor({ timeout: 90000 });
    await page.waitForTimeout(2000);
    report.project_canvas_layers = await page.locator('.excalidraw canvas').count();
    report.project_visible = (await page.locator('body').innerText()).includes('RoutePilot');
    await page.screenshot({ path: path.join(dir, 'project_canvas.png'), fullPage: true });
    if (report.transcript_turns !== 12 || !report.project_canvas_layers || !report.project_visible) throw Error('Expected sample output is missing');
  } catch (e) {
    report.error = e.message;
    await page.screenshot({ path: path.join(dir, 'browser_failure.png'), fullPage: true }).catch(() => {});
    fs.writeFileSync(path.join(dir, 'browser_failure.txt'), await page.locator('body').innerText());
    process.exitCode = 1;
  } finally {
    fs.writeFileSync(path.join(dir, 'browser_verification.json'), JSON.stringify(report, null, 2));
    console.log(JSON.stringify(report));
    await browser.close();
  }
})();
