#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawn } = require('node:child_process');

const root = path.resolve(__dirname, '..');
const output = path.join(root, 'reports', 'stage3-batch20', 'ui-evidence');
const baseUrl = process.env.UI_BASE_URL || 'http://127.0.0.1:8765';
const chromium = process.env.CHROMIUM || 'chromium';
const port = 9300 + Math.floor(Math.random() * 900);
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'stage3-ui-chrome-'));
const browser = spawn(chromium, ['--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
  '--remote-allow-origins=*', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, 'about:blank'],
{ stdio: 'ignore' });
let socket;
let nextId = 0;
const pending = new Map();
const exceptions = [];

function assert(condition, message) {
  if (!condition) throw new Error(message);
}
function sleep(ms) { return new Promise((resolve) => setTimeout(resolve, ms)); }
async function waitFor(fn, timeout = 15000) {
  const deadline = Date.now() + timeout;
  while (Date.now() < deadline) {
    try { if (await fn()) return; } catch (_) {}
    await sleep(150);
  }
  throw new Error('Hết thời gian chờ browser/DOM.');
}
async function command(method, params = {}) {
  const id = ++nextId;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { pending.delete(id); reject(new Error(`CDP timeout: ${method}`)); }, 10000);
    pending.set(id, { resolve, reject, timer });
    socket.send(JSON.stringify({ id, method, params }));
  });
}
async function evaluate(expression) {
  const response = await command('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  if (response.exceptionDetails) throw new Error(response.exceptionDetails.text || 'Runtime.evaluate lỗi');
  return response.result?.value;
}
async function navigate(url) {
  await command('Page.navigate', { url });
  await waitFor(async () => await evaluate("document.readyState === 'complete'"));
  await sleep(1200);
}
async function viewport(width, height, mobile) {
  await command('Emulation.setDeviceMetricsOverride', {
    width, height, deviceScaleFactor: 1, mobile, screenWidth: width, screenHeight: height,
  });
}
async function measureLayout() {
  return evaluate(`(() => {
    const width = document.documentElement.clientWidth;
    const offenders = Array.from(document.querySelectorAll('body *')).map((element) => {
      const rect = element.getBoundingClientRect();
      return { tag: element.tagName.toLowerCase(), id: element.id,
        className: String(element.className || '').slice(0, 100), width: Math.round(rect.width),
        right: Math.round(rect.right), text: (element.innerText || element.textContent || '').trim().slice(0, 100) };
    }).filter((item) => item.right > width + 1).sort((a, b) => b.right - a.right).slice(0, 18);
    return { width: innerWidth, clientWidth: width, scrollWidth: document.documentElement.scrollWidth,
      height: document.documentElement.scrollHeight, overflow_elements: offenders };
  })()`);
}
async function screenshot(name, fullPage = false) {
  const metrics = await evaluate('({width:document.documentElement.clientWidth,height:document.documentElement.scrollHeight})');
  const params = { format: 'png', fromSurface: true, captureBeyondViewport: fullPage };
  if (fullPage) params.clip = { x: 0, y: 0, width: metrics.width, height: Math.min(metrics.height, 5200), scale: 1 };
  const result = await command('Page.captureScreenshot', params);
  fs.writeFileSync(path.join(output, name), Buffer.from(result.data, 'base64'));
}

(async () => {
  fs.mkdirSync(output, { recursive: true });
  await waitFor(async () => {
    try { return (await fetch(`http://127.0.0.1:${port}/json/version`)).ok; } catch (_) { return false; }
  });
  const targetResponse = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' });
  assert(targetResponse.ok, 'Không tạo được Chromium DevTools target.');
  const target = await targetResponse.json();
  socket = new WebSocket(target.webSocketDebuggerUrl);
  socket.addEventListener('message', (event) => {
    const message = JSON.parse(event.data);
    if (message.method === 'Runtime.exceptionThrown') exceptions.push(message.params.exceptionDetails?.text || 'JS exception');
    if (!message.id) return;
    const pendingItem = pending.get(message.id);
    if (!pendingItem) return;
    pending.delete(message.id); clearTimeout(pendingItem.timer);
    if (message.error) pendingItem.reject(new Error(message.error.message));
    else pendingItem.resolve(message.result || {});
  });
  await new Promise((resolve, reject) => {
    socket.addEventListener('open', resolve, { once: true });
    socket.addEventListener('error', reject, { once: true });
  });
  await command('Page.enable');
  await command('Runtime.enable');
  await command('Log.enable');

  const result = { base_url: baseUrl, screenshots: [], viewports: {}, studio: {}, credits: {} };
  await viewport(1440, 1900, false);
  await navigate(`${baseUrl}/`);
  result.viewports.desktop = await measureLayout();
  result.studio.template_label = await evaluate("document.querySelector('#template')?.selectedOptions[0]?.textContent?.trim() || ''");
  result.studio.preview_start_disabled = await evaluate("document.querySelector('#start-job')?.disabled === true");
  result.studio.preview_placeholder_visible = await evaluate("!document.querySelector('#preview-placeholder')?.hidden");
  result.studio.preview_approval_hidden = await evaluate("document.querySelector('#approval-wrap')?.hidden === true");
  result.studio.results_panel_hidden = await evaluate("document.querySelector('#results-panel')?.hidden === true");
  result.studio.results_loading_text = await evaluate("document.querySelector('#results-empty')?.textContent?.trim() || ''");
  result.studio.telegram_fields_empty = await evaluate("!document.querySelector('#telegram-bot-token')?.value && !document.querySelector('#telegram-chat-id')?.value");
  result.studio.file_caps_populated = await evaluate("['csv-hint','images-hint','music-hint','logo-hint'].every(id => document.getElementById(id)?.textContent?.includes('MiB'))");
  await screenshot('studio-desktop.png', false);
  result.screenshots.push('studio-desktop.png');
  result.studio.validation_message = await (async () => {
    await command('Runtime.evaluate', { expression: "document.querySelector('#create-preview').click()" });
    await sleep(250);
    return evaluate("document.querySelector('#form-status')?.textContent?.trim() || ''");
  })();
  await screenshot('studio-validation-desktop.png', false);
  result.screenshots.push('studio-validation-desktop.png');

  await viewport(390, 844, true);
  await navigate(`${baseUrl}/`);
  result.viewports.mobile_390 = await measureLayout();
  await screenshot('studio-mobile.png', true);
  result.screenshots.push('studio-mobile.png');
  await viewport(320, 720, true);
  await navigate(`${baseUrl}/`);
  result.viewports.mobile_320 = await measureLayout();
  await navigate(`${baseUrl}/#preview-heading`);
  await screenshot('preview-telegram-mobile.png', false);
  result.screenshots.push('preview-telegram-mobile.png');

  await viewport(1440, 1100, false);
  await navigate(`${baseUrl}/credits`);
  result.credits.heading = await evaluate("document.querySelector('h1')?.textContent?.trim() || ''");
  result.credits.source_cards = await evaluate("document.querySelectorAll('#credits-content .credits-source').length");
  result.credits.loading_state = await evaluate("document.querySelector('#credits-content')?.textContent?.includes('Đang tải thông tin bản quyền') || false");
  await screenshot('credits-desktop.png', false);
  result.screenshots.push('credits-desktop.png');
  await viewport(390, 844, true);
  await navigate(`${baseUrl}/credits`);
  result.viewports.credits_mobile_390 = await measureLayout();
  await screenshot('credits-mobile.png', false);
  result.screenshots.push('credits-mobile.png');

  result.javascript_exceptions = exceptions;
  const outputPath = path.join(root, 'reports', 'stage3-batch20', 'ui-evidence', 'browser-observations.json');
  fs.writeFileSync(outputPath, `${JSON.stringify(result, null, 2)}\n`);
  for (const [name, measure] of Object.entries(result.viewports)) {
    assert(measure.scrollWidth <= measure.clientWidth, `${name}: tràn ngang (${measure.scrollWidth}px > ${measure.clientWidth}px).`);
    assert(measure.overflow_elements.length === 0,
      `${name}: phần tử vượt rìa viewport: ${JSON.stringify(measure.overflow_elements.slice(0, 3))}`);
  }
  assert(result.studio.template_label === 'Thẻ sản phẩm', `Nhãn mẫu chưa thân thiện: ${result.studio.template_label}`);
  assert(result.studio.preview_start_disabled && result.studio.preview_placeholder_visible && result.studio.preview_approval_hidden,
    'Trạng thái preview mặc định hoặc khóa duyệt chưa đúng.');
  assert(result.studio.results_panel_hidden && result.studio.results_loading_text.includes('Đang khởi tạo'), 'Thiếu trạng thái rỗng/tải của tiến độ.');
  assert(result.studio.telegram_fields_empty, 'Telegram không để trống mặc định.');
  assert(result.studio.file_caps_populated, 'Chưa hiển thị đủ giới hạn file từ catalog.');
  assert(result.studio.validation_message.includes('Vui lòng chọn tệp CSV'), `Thông báo validation không rõ: ${result.studio.validation_message}`);
  assert(result.credits.heading === 'Bản quyền & Nguồn tài nguyên' && result.credits.source_cards >= 2,
    `Trang bản quyền chưa có title/cards nguồn: ${JSON.stringify(result.credits)}`);
  assert(result.credits.loading_state === false, 'Trang bản quyền vẫn ở loading sau khi API hoàn tất.');
  assert(exceptions.length === 0, `JavaScript exception: ${exceptions.join('; ')}`);
  fs.writeFileSync(outputPath, `${JSON.stringify(result, null, 2)}\n`);
  console.log(JSON.stringify(result, null, 2));
})().catch((error) => {
  console.error(error.stack || error);
  process.exitCode = 1;
}).finally(async () => {
  try { socket?.close(); } catch (_) {}
  try { browser.kill('SIGTERM'); } catch (_) {}
  try { fs.rmSync(profile, { recursive: true, force: true }); } catch (_) {}
});
