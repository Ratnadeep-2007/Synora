// Read-only production verification. Credentials and session tokens stay in memory.
const fs = require('node:fs');
const path = require('node:path');
const { chromium } = require('C:/Users/ratna/AppData/Local/hermes/hermes-agent/venv/Lib/site-packages/playwright/driver/package');
const root = path.resolve(__dirname, '..');
const dir = path.join(root, 'artifacts/render_context_upload_20261018');
fs.mkdirSync(dir, { recursive: true });
const readEnv = name => Object.fromEntries(fs.readFileSync(path.join(root, name), 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/).filter(line => /^[A-Z_]+=/.test(line)).map(line => { const i = line.indexOf('='); return [line.slice(0, i), line.slice(i + 1).replace(/^['"]|['"]$/g, '')]; }));
const credentials = readEnv('.env.sample-admin');
const config = readEnv('.env.vexa-live-test');
const origin = 'https://synora-frontend.onrender.com';
const base = 'https://synora-oduz.onrender.com';
const report = { checked_at: new Date().toISOString(), commit: '0b46411', requests_failed: [], http_errors: [], javascript_errors: [] };
async function main() {
  const login = await fetch(config.NEON_AUTH_BASE_URL + '/sign-in/email', { method: 'POST', headers: { Origin: origin, 'Content-Type': 'application/json' }, body: JSON.stringify({ email: credentials.SAMPLE_ADMIN_EMAIL, password: credentials.SAMPLE_ADMIN_PASSWORD }), signal: AbortSignal.timeout(30000) });
  if (!login.ok) throw Error('Sign-in HTTP ' + login.status);
  const session = await login.json();
  if (!session.token) throw Error('Sign-in returned no token');
  const headers = { Origin: origin, Authorization: 'Bearer ' + session.token };
  for (const endpoint of ['/health/ready', '/projects', '/vexa/readiness']) {
    const response = await fetch(base + endpoint, { headers, signal: AbortSignal.timeout(90000) });
    const data = await response.json();
    report[endpoint] = { status: response.status, cors: response.headers.get('access-control-allow-origin') };
    if (endpoint !== '/projects') report[endpoint].data = data;
    if (!response.ok) throw Error(endpoint + ' HTTP ' + response.status);
  }
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1440, height: 1100 } });
    page.on('requestfailed', request => report.requests_failed.push({ path: new URL(request.url()).pathname, error: request.failure()?.errorText }));
    page.on('response', response => { if (response.status() >= 400 && [origin, base].some(url => response.url().startsWith(url))) report.http_errors.push({ path: new URL(response.url()).pathname, status: response.status() }); });
    page.on('pageerror', error => report.javascript_errors.push(error.message.slice(0, 300)));
    await page.goto(origin, { waitUntil: 'domcontentloaded', timeout: 120000 });
    await page.getByLabel('Email', { exact: true }).fill(credentials.SAMPLE_ADMIN_EMAIL);
    await page.getByLabel('Password', { exact: true }).fill(credentials.SAMPLE_ADMIN_PASSWORD);
    await page.getByRole('button', { name: 'Sign in', exact: true }).click();
    await page.getByText('Good to have you back.', { exact: true }).waitFor({ timeout: 90000 });
    report.browser_login = true;
    await page.getByRole('button', { name: 'Open meetings', exact: true }).click();
    await page.getByRole('button', { name: /^Project Context\b/ }).click();
    const panel = page.getByRole('region', { name: 'Add project context', exact: true });
    await panel.getByRole('button', { name: 'Drag and drop files, or browse', exact: false }).waitFor({ timeout: 45000 });
    report.single_upload_input = await panel.locator('input[type=file]').count() === 1;
    report.multiple_files = await panel.locator('input[type=file]').getAttribute('multiple') !== null;
    report.empty_submit_disabled = await panel.getByRole('button', { name: 'Add to project', exact: true }).isDisabled();
    await page.screenshot({ path: path.join(dir, 'context_desktop.png'), fullPage: true });
    await panel.locator('input[type=file]').setInputFiles({ name: 'browse-example.md', mimeType: 'text/markdown', buffer: Buffer.from('Browser-only upload selection check. No submission.') });
    const data = await page.evaluateHandle(() => { const transfer = new DataTransfer(); transfer.items.add(new File(['sku,quantity\nDEMO,1'], 'drag-example.csv', { type: 'text/csv' })); return transfer; });
    await panel.getByRole('button', { name: 'Drag and drop files, or browse', exact: false }).dispatchEvent('drop', { dataTransfer: data });
    await panel.getByText('drag-example.csv', { exact: true }).waitFor();
    report.browse_and_drop_queued = await panel.getByRole('listitem').count() === 2;
    report.selected_submit_enabled = await panel.getByRole('button', { name: 'Add to project', exact: true }).isEnabled();
    await panel.getByRole('button', { name: 'Or paste text', exact: true }).click();
    await panel.getByLabel('Text or transcript', { exact: true }).fill('Browser-only text field check. No submission.');
    report.paste_text_available = true;
    await page.screenshot({ path: path.join(dir, 'context_files_queued.png'), fullPage: true });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.waitForTimeout(500);
    await page.screenshot({ path: path.join(dir, 'context_mobile.png'), fullPage: true });
    report.mobile_no_horizontal_overflow = await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth);
    report.note = 'File selection and synthetic drag/drop stayed in browser memory. No upload, deletion, meeting capture, or AI generation was submitted.';
  } finally { await browser.close(); }
}
main().catch(error => { report.error = error.message; process.exitCode = 1; }).finally(() => { fs.writeFileSync(path.join(dir, 'verification.json'), JSON.stringify(report, null, 2)); console.log(JSON.stringify(report, null, 2)); });
