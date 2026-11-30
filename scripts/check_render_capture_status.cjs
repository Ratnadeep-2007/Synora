// Read-only check of the user's existing capture; never starts/reprocesses audio.
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
const root = path.resolve(__dirname, '..');
const dir = path.join(root, 'artifacts/render_capture_status_20261018');
fs.mkdirSync(dir, { recursive: true });
const env = name => Object.fromEntries(fs.readFileSync(path.join(root, name), 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/).filter(line => /^[A-Z_]+=/.test(line)).map(line => { const i = line.indexOf('='); return [line.slice(0, i), line.slice(i + 1).replace(/^['"]|['"]$/g, '')]; }));
const creds = env('.env.sample-admin'), config = env('.env.vexa-live-test');
const origin = 'https://synora-frontend.onrender.com', base = 'https://synora-oduz.onrender.com';
const meeting = 'mtg_1e3590b49b4b';
const report = { checked_at: new Date().toISOString(), commit: '8305509', probes: [], browser: { errors: [], status_requests: [] } };
const delay = ms => new Promise(resolve => setTimeout(resolve, ms));
async function main() {
  const login = await fetch(config.NEON_AUTH_BASE_URL + '/sign-in/email', { method: 'POST', headers: { Origin: origin, 'Content-Type': 'application/json' }, body: JSON.stringify({ email: creds.SAMPLE_ADMIN_EMAIL, password: creds.SAMPLE_ADMIN_PASSWORD }), signal: AbortSignal.timeout(30000) });
  if (!login.ok) throw Error('Sign-in HTTP ' + login.status);
  const session = await login.json();
  if (!session.token) throw Error('Sign-in returned no token');
  for (let i = 0; i < 3; i++) {
    await Promise.all(['/health/ready', '/vexa/meetings/active?meeting_id=' + meeting].map(async endpoint => {
      const started = Date.now();
      const response = await fetch(base + endpoint, { headers: { Origin: origin, Authorization: 'Bearer ' + session.token }, signal: AbortSignal.timeout(25000) });
      const data = await response.json();
      const selected = data.selected;
      const matching = data.active?.find(item => item.meeting_id === meeting);
      report.probes.push({ endpoint, status: response.status, milliseconds: Date.now() - started, cors: response.headers.get('access-control-allow-origin'), checked_at: data.checked_at, selected: selected ? { meeting_id: selected.meeting_id, status: selected.status, updated_at: selected.updated_at, processed: selected.processed, entries_count: selected.entries_count, transcription_provider: selected.transcription_provider, fallback: selected.transcription_fallback_used, bot_status: selected.bot_status, error: selected.error } : null, active_count: data.active?.length, selected_matches_active: matching && selected ? matching.status === selected.status && matching.updated_at === selected.updated_at : null });
    }));
    if (i < 2) await delay(4000);
  }
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
    page.on('pageerror', error => report.browser.errors.push(error.message.slice(0, 300)));
    page.on('response', response => { if (response.url().includes('/vexa/meetings/')) report.browser.status_requests.push({ path: new URL(response.url()).pathname, status: response.status(), at: new Date().toISOString() }); });
    await page.goto(origin, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await page.getByLabel('Email', { exact: true }).fill(creds.SAMPLE_ADMIN_EMAIL);
    await page.getByLabel('Password', { exact: true }).fill(creds.SAMPLE_ADMIN_PASSWORD);
    await page.getByRole('button', { name: 'Sign in', exact: true }).click();
    await page.getByText('Good to have you back.', { exact: true }).waitFor({ timeout: 90000 });
    await page.getByRole('button', { name: 'Open meetings', exact: true }).click();
    await page.getByText(/^Live status · checked/).waitFor({ timeout: 60000 });
    const before = await page.getByText(/^Live status · checked/).innerText();
    await delay(10000);
    const after = await page.getByText(/^Live status · checked/).innerText();
    report.browser.live_timestamp_advanced = before !== after;
    report.browser.direct_detail_poll_count = report.browser.status_requests.filter(item => /\/vexa\/meetings\/mtg_/.test(item.path)).length;
    await page.screenshot({ path: path.join(dir, 'live_capture_status.png'), fullPage: true });
  } finally { await browser.close(); }
}
main().catch(error => { report.error = error.message; process.exitCode = 1; }).finally(() => { fs.writeFileSync(path.join(dir, 'verification.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify(report, null, 2)); });
