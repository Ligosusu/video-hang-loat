#!/usr/bin/env node
'use strict';

const fs = require('node:fs');
const crypto = require('node:crypto');
const os = require('node:os');
const path = require('node:path');
const { spawn } = require('node:child_process');

const root = path.resolve(__dirname, '..');
const output = path.join(root, 'reports', 'gd35-integration', 'ui-evidence');
const baseUrl = process.env.UI_BASE_URL || 'http://127.0.0.1:8765';
const chromium = process.env.CHROMIUM || 'chromium';
const port = 9400 + Math.floor(Math.random() * 800);
const profile = fs.mkdtempSync(path.join(os.tmpdir(), 'gd35-ui-chrome-'));
const browser = spawn(chromium, ['--headless=new', '--no-sandbox', '--disable-gpu', '--disable-dev-shm-usage',
  '--remote-allow-origins=*', `--remote-debugging-port=${port}`, `--user-data-dir=${profile}`, 'about:blank'],
{ stdio: 'ignore' });
let socket;
let nextId = 0;
const pending = new Map();
const exceptions = [];
const consoleErrors = [];

function assert(condition, message) {
  if (!condition) throw new Error(message);
}
function sleep(ms) { return new Promise((resolve) => setTimeout(resolve, ms)); }
async function waitFor(fn, timeout = 15000) {
  const deadline = Date.now() + timeout;
  while (Date.now() < deadline) {
    try { if (await fn()) return; } catch (_) {}
    await sleep(120);
  }
  throw new Error('Hết thời gian chờ browser/DOM.');
}
async function command(method, params = {}) {
  const id = ++nextId;
  return new Promise((resolve, reject) => {
    const timer = setTimeout(() => { pending.delete(id); reject(new Error(`CDP timeout: ${method}`)); }, 15000);
    pending.set(id, { resolve, reject, timer });
    socket.send(JSON.stringify({ id, method, params }));
  });
}
async function evaluate(expression) {
  const response = await command('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  if (response.exceptionDetails) throw new Error(response.exceptionDetails.text || 'Runtime.evaluate lỗi');
  return response.result?.value;
}
async function navigate(url, settleMs = 1000) {
  await command('Page.navigate', { url });
  await waitFor(async () => await evaluate("document.readyState === 'complete'"));
  if (settleMs) await sleep(settleMs);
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
        className: String(element.className || '').slice(0, 90), width: Math.round(rect.width),
        right: Math.round(rect.right), text: (element.innerText || element.textContent || '').trim().slice(0, 90) };
    }).filter((item) => item.right > width + 1).sort((a, b) => b.right - a.right).slice(0, 12);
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
    if (message.method === 'Runtime.consoleAPICalled' && message.params.type === 'error') {
      consoleErrors.push((message.params.args || []).map((arg) => arg.value || arg.description || '').join(' '));
    }
    if (!message.id) return;
    const item = pending.get(message.id);
    if (!item) return;
    pending.delete(message.id); clearTimeout(item.timer);
    if (message.error) item.reject(new Error(message.error.message));
    else item.resolve(message.result || {});
  });
  await new Promise((resolve, reject) => {
    socket.addEventListener('open', resolve, { once: true });
    socket.addEventListener('error', reject, { once: true });
  });
  await command('Page.enable');
  await command('Runtime.enable');
  await command('Log.enable');
  await command('Page.addScriptToEvaluateOnNewDocument', { source: `(() => {
    const realFetch = window.fetch.bind(window);
    window.fetch = (input, init) => {
      const raw = typeof input === 'string' ? input : (input && input.url) || '';
      let pathname = ''; try { pathname = new URL(raw, location.href).pathname; } catch (_) {}
      const mode = new URLSearchParams(location.search).get('__qa_library') || 'normal';
      if (pathname === '/api/video-library' && mode === 'delay') {
        return new Promise((resolve, reject) => setTimeout(() => realFetch(input, init).then(resolve, reject), 3200));
      }
      if (pathname === '/api/video-library' && mode === 'error') return Promise.reject(new Error('Lỗi giả lập QA có kiểm soát'));
      return realFetch(input, init);
    };
  })();` });

  const result = { base_url: baseUrl, chromium: true, screenshots: [], viewports: {}, studio: {}, library: {}, credits: {} };
  await viewport(1440, 1900, false);
  await navigate(`${baseUrl}/?__qa_library=delay`, 250);
  result.library.loading_state = await evaluate("document.querySelector('#library-status')?.textContent?.includes('Đang tải thư viện') && !document.querySelector('#library-status')?.hidden");
  await screenshot('library-loading-desktop.png', false);
  result.screenshots.push('library-loading-desktop.png');
  assert(result.library.loading_state, 'Không hiển thị trạng thái đang tải thư viện khi API bị trì hoãn.');
  await waitFor(async () => await evaluate("document.querySelector('#library-status')?.hidden && document.querySelector('#library-prompt-count')?.textContent === '85'"), 10000);

  const library = await evaluate("fetch('/api/video-library').then(r => r.json())");
  result.library.counts = library.counts;
  result.library.group_labels_vietnamese = await evaluate("Array.from(document.querySelector('#library-group').options).slice(1).map(x=>x.textContent)");
  result.library.industry_labels_vietnamese = await evaluate("Array.from(document.querySelector('#library-industry').options).slice(1).map(x=>x.textContent)");
  result.studio.language = await evaluate("document.documentElement.lang");
  result.studio.heading = await evaluate("document.querySelector('#library-heading')?.textContent?.trim() || ''");
  result.studio.telegram_empty = await evaluate("!document.querySelector('#telegram-bot-token')?.value && !document.querySelector('#telegram-chat-id')?.value");
  result.studio.csv_voiceover_note = await evaluate("document.querySelector('#library-content-help')?.textContent?.includes('không được phát thành voiceover') && document.querySelector('#library-content-help')?.textContent?.includes('loi_thoai')");
  result.studio.preview_gate = await evaluate("document.querySelector('#start-job')?.disabled && document.querySelector('#approval-wrap')?.hidden");
  result.viewports.desktop = await measureLayout();
  await screenshot('studio-library-desktop.png', true);
  result.screenshots.push('studio-library-desktop.png');

  const chosen = library.prompts.find((item) => item.variables.length > 0 && item.example_output && item.industry);
  assert(chosen, 'Không tìm thấy prompt QA có ngành, biến và ví dụ đầu ra.');
  result.library.selected_prompt_id = chosen.id;
  result.library.selected_prompt_name = chosen.name;
  result.library.selected_prompt_group = chosen.group_id;
  result.library.selected_prompt_industry = chosen.industry;
  const query = JSON.stringify(chosen.content);
  const metadata = [chosen.name, chosen.group_name, chosen.industry, chosen.purpose, chosen.platform].join(' ').toLocaleLowerCase('vi');
  const searchToken = (chosen.content.match(/[\p{L}\p{N}_-]{7,}/gu) || []).find((token) => !metadata.includes(token.toLocaleLowerCase('vi')));
  assert(searchToken, 'Không tìm được token đặc trưng chỉ có trong nội dung prompt.');
  const queryResult = await evaluate(`(() => {
    const search = document.querySelector('#library-search');
    const group = document.querySelector('#library-group');
    const industry = document.querySelector('#library-industry');
    search.value = ${JSON.stringify(searchToken)}; group.value = ''; industry.value = '';
    search.dispatchEvent(new Event('input', {bubbles:true}));
    const found = Array.from(document.querySelectorAll('.library-result')).some(x => x.textContent.includes(${JSON.stringify(chosen.name)}));
    return { found, count: document.querySelectorAll('.library-result').length };
  })()`);
  result.library.search_by_content_token = { token: searchToken, found: queryResult.found, count: queryResult.count };
  assert(queryResult.found, 'Tìm kiếm theo nội dung prompt không trả về bản ghi mong đợi.');
  const filtered = await evaluate(`(() => {
    const group=document.querySelector('#library-group'), industry=document.querySelector('#library-industry');
    group.value=${JSON.stringify(chosen.group_id)}; industry.value=${JSON.stringify(chosen.industry)};
    group.dispatchEvent(new Event('change',{bubbles:true})); industry.dispatchEvent(new Event('change',{bubbles:true}));
    return Array.from(document.querySelectorAll('.library-result')).map(x=>x.textContent);
  })()`);
  result.library.filtered_result_count = filtered.length;
  assert(filtered.some((text) => text.includes(chosen.name)), 'Lọc theo nhóm/ngành không giữ lại prompt đã chọn.');
  await evaluate(`(() => { const card=Array.from(document.querySelectorAll('.library-result')).find(x=>x.textContent.includes(${JSON.stringify(chosen.name)})); card?.click(); })()`);
  await waitFor(async () => await evaluate("!document.querySelector('#library-detail')?.hidden"));
  result.library.variable_count = await evaluate("document.querySelectorAll('#library-variable-area [data-variable-index]').length");
  result.library.example_available = await evaluate("!document.querySelector('#library-example-button')?.disabled");
  await evaluate("document.querySelector('#library-example-button')?.click()");
  result.library.example_visible = await evaluate("!document.querySelector('#library-example')?.hidden");
  const insert = await evaluate(`(() => {
    const fields=Array.from(document.querySelectorAll('#library-variable-area [data-variable-index]'));
    fields.forEach((field,i)=>{ if(!field.value) field.value='QA_GD35_'+i; });
    let expected=${query};
    const record=${JSON.stringify(chosen)};
    for(const field of record.variables){
      const input=document.querySelector('[data-variable-index="'+record.variables.indexOf(field)+'"]');
      if(input) expected=expected.split(field.token).join(input.value);
    }
    document.querySelector('#library-insert').click();
    return {equal:document.querySelector('#library-video-content').value===expected,
      has_newline:document.querySelector('#library-video-content').value.includes('\\n'),
      chars:document.querySelector('#library-video-content').value.length,
      content:document.querySelector('#library-video-content').value};
  })()`);
  result.library.selected_prompt_editor_sha256 = crypto.createHash('sha256').update(insert.content, 'utf8').digest('hex');
  delete insert.content;
  result.library.insert_preserves_exact_text_and_newlines = insert;
  assert(insert.equal && insert.has_newline, 'Chèn prompt làm đổi nội dung hoặc mất xuống dòng.');
  await screenshot('library-prompt-detail-desktop.png', false);
  result.screenshots.push('library-prompt-detail-desktop.png');
  assert(result.library.variable_count === chosen.variables.length, 'Số ô biến tạo ra không khớp placeholder đã QA.');

  const empty = await evaluate(`(() => {
    const search=document.querySelector('#library-search'); search.value='__khong_co_ket_qua_gd35__';
    search.dispatchEvent(new Event('input',{bubbles:true}));
    return {visible:!document.querySelector('#library-empty').hidden, message:document.querySelector('#library-empty').textContent.trim(), results:document.querySelectorAll('.library-result').length};
  })()`);
  result.library.empty_state = empty;
  assert(empty.visible && empty.results === 0, 'Trạng thái rỗng khi không có kết quả chưa đạt.');
  await screenshot('library-empty-desktop.png', false);
  result.screenshots.push('library-empty-desktop.png');

  await evaluate(`(() => {
    document.querySelector('#library-search').value='';
    document.querySelector('#library-group').value='';
    document.querySelector('#library-industry').value='';
    document.querySelector('#library-search').dispatchEvent(new Event('input',{bubbles:true}));
    document.querySelector('#library-group').dispatchEvent(new Event('change',{bubbles:true}));
    document.querySelector('#library-industry').dispatchEvent(new Event('change',{bubbles:true}));
  })()`);
  const skills = await evaluate(`(() => {
    document.querySelector('#library-tab-skills').click();
    return {selected:document.querySelector('#library-tab-skills').getAttribute('aria-selected'), count:document.querySelector('#library-skill-count').textContent.trim(), cards:document.querySelectorAll('.library-result').length};
  })()`);
  result.library.skill_tab = skills;
  assert(skills.selected === 'true' && skills.count === '18' && skills.cards > 0, 'Tab skill/checklist không tải/hiển thị đúng.');
  await evaluate("document.querySelector('#library-tab-prompts').click()");

  const character = library.groups.find((item) => item.id === 'character');
  const characterPrompt = library.prompts.find((item) => item.group_id === 'character');
  await evaluate(`(() => {
    const group=document.querySelector('#library-group'), industry=document.querySelector('#library-industry'), search=document.querySelector('#library-search');
    group.value='character'; industry.value=''; search.value='';
    group.dispatchEvent(new Event('change',{bubbles:true})); industry.dispatchEvent(new Event('change',{bubbles:true})); search.dispatchEvent(new Event('input',{bubbles:true}));
    const card=Array.from(document.querySelectorAll('.library-result')).find(x=>x.textContent.includes(${JSON.stringify(characterPrompt.name)})); card?.click();
  })()`);
  await waitFor(async () => await evaluate("!!document.querySelector('#library-special img')?.complete && document.querySelector('#library-special img').naturalWidth > 0"), 12000);
  const characterView = await evaluate(`(() => {
    const box=document.querySelector('#library-special'); const image=box.querySelector('img');
    return {title:document.querySelector('#library-detail-title').textContent.trim(), special:box.textContent,
      image_src:image?.getAttribute('src'), image_alt:image?.alt, image_loaded:!!image?.complete && image.naturalWidth>0,
      scenes:box.querySelectorAll('.library-scene-list > details').length,
      lock_visible:box.textContent.includes(${JSON.stringify(character.details.character_lock.slice(0,35))})};
  })()`);
  result.library.character_details = characterView;
  assert(characterView.scenes === 5 && characterView.lock_visible && characterView.image_loaded,
    `Ảnh tham chiếu/character_lock/5 cảnh Linh An chưa hiển thị đầy đủ: ${JSON.stringify(characterView)}`);

  const lipsync = library.groups.find((item) => item.id === 'lipsync');
  const lipsyncPrompt = library.prompts.find((item) => item.group_id === 'lipsync');
  const lipsyncView = await evaluate(`(() => {
    const group=document.querySelector('#library-group'), industry=document.querySelector('#library-industry'), search=document.querySelector('#library-search');
    group.value='lipsync'; industry.value=''; search.value='';
    group.dispatchEvent(new Event('change',{bubbles:true})); industry.dispatchEvent(new Event('change',{bubbles:true})); search.dispatchEvent(new Event('input',{bubbles:true}));
    const card=Array.from(document.querySelectorAll('.library-result')).find(x=>x.textContent.includes(${JSON.stringify(lipsyncPrompt.name)})); card?.click();
    const text=document.querySelector('#library-special').textContent;
    return {timing_visible:text.toLocaleLowerCase('vi').includes('timing biên tập'), durations:[...text.matchAll(/(?:^|\\s)(5|10|15)\\s*(?:giây|·)/g)].map(x=>x[1]),
      examples:['Ví dụ 5 giây','Ví dụ 10 giây','Ví dụ 15 giây'].map(x=>text.includes(x)),
      table_rows:document.querySelectorAll('#library-special .library-timing-table tbody tr').length};
  })()`);
  result.library.lipsync_details = lipsyncView;
  assert(lipsyncView.timing_visible && lipsyncView.examples.every(Boolean) && lipsyncView.table_rows >= 5,
    'Bảng timing/ ví dụ 5-10-15 giây chưa hiển thị.');
  await screenshot('library-special-details-desktop.png', false);
  result.screenshots.push('library-special-details-desktop.png');

  await navigate(`${baseUrl}/?__qa_library=error`, 100);
  await waitFor(async () => await evaluate("document.querySelector('#library-status')?.classList.contains('form-error') && !document.querySelector('#library-status')?.hidden"));
  result.library.error_state = await evaluate("({message:document.querySelector('#library-status')?.textContent.trim(), retry_visible:!!document.querySelector('#library-status button')})");
  assert(result.library.error_state.retry_visible && result.library.error_state.message.includes('Lỗi giả lập QA'), 'Trạng thái lỗi/tải lại thư viện chưa hoạt động.');
  await screenshot('library-error-desktop.png', false);
  result.screenshots.push('library-error-desktop.png');

  await viewport(390, 844, true);
  await navigate(`${baseUrl}/`, 1000);
  result.viewports.mobile_390 = await measureLayout();
  result.library.mobile_labels = await evaluate("({heading:document.querySelector('#library-heading')?.textContent.trim(), groups:document.querySelector('#library-group')?.options.length, tabs:document.querySelectorAll('.library-tab').length})");
  await screenshot('studio-library-mobile-390.png', true);
  result.screenshots.push('studio-library-mobile-390.png');
  await viewport(320, 720, true);
  await navigate(`${baseUrl}/`, 1000);
  result.viewports.mobile_320 = await measureLayout();
  await screenshot('studio-library-mobile-320.png', false);
  result.screenshots.push('studio-library-mobile-320.png');

  await viewport(1440, 1400, false);
  await navigate(`${baseUrl}/credits`, 1200);
  await waitFor(async () => await evaluate("document.querySelectorAll('#credits-content .credits-source').length >= 2"));
  result.credits.heading = await evaluate("document.querySelector('h1')?.textContent.trim() || ''");
  result.credits.cards = await evaluate("document.querySelectorAll('#credits-content .credits-source').length");
  result.credits.links = await evaluate("Array.from(document.querySelectorAll('.compact-hero a')).map(a=>({text:a.textContent.trim(),href:a.getAttribute('href')}))");
  result.credits.loading_cleared = await evaluate("!document.querySelector('#credits-content')?.textContent.includes('Đang tải thông tin bản quyền')");
  result.credits.source_table_rows = await evaluate("Array.from(document.querySelectorAll('#credits-content table tr')).filter(tr=>/^\\d+$/.test((tr.cells[0]?.textContent||'').trim())).length");
  result.credits.has_gd35_and_warning = await evaluate("document.querySelector('#credits-content')?.innerText.includes('Giai đoạn 3.5') && document.querySelector('#credits-content')?.innerText.toLowerCase().includes('prompt mới')");
  result.viewports.credits_desktop = await measureLayout();
  await screenshot('credits-gd35-desktop.png', false);
  result.screenshots.push('credits-gd35-desktop.png');
  await viewport(390, 844, true);
  await navigate(`${baseUrl}/credits`, 900);
  result.viewports.credits_mobile_390 = await measureLayout();
  await screenshot('credits-gd35-mobile.png', false);
  result.screenshots.push('credits-gd35-mobile.png');

  result.javascript_exceptions = exceptions;
  result.console_errors = consoleErrors;
  result.checklist = [
    { item: 'Nhãn tiếng Việt và đủ nhóm/prompt/skill', passed: result.studio.language === 'vi' && result.library.counts.groups === 16 && result.library.counts.prompts === 85 && result.library.counts.skills === 18 },
    { item: 'Tìm kiếm nội dung, lọc nhóm/ngành, chọn/chèn và giữ xuống dòng', passed: result.library.search_by_content_token.found && result.library.filtered_result_count > 0 && result.library.insert_preserves_exact_text_and_newlines.equal },
    { item: 'Biến thực, ví dụ và tab skill', passed: result.library.variable_count === chosen.variables.length && result.library.example_visible && result.library.skill_tab.count === '18' },
    { item: 'Character lock, ảnh tham chiếu, 5 cảnh Linh An', passed: result.library.character_details.image_loaded && result.library.character_details.lock_visible && result.library.character_details.scenes === 5 },
    { item: 'Lip-sync timing và ví dụ 5/10/15 giây', passed: result.library.lipsync_details.examples.every(Boolean) && result.library.lipsync_details.table_rows >= 5 },
    { item: 'Trạng thái loading/empty/error có thể thử lại', passed: result.library.loading_state && result.library.empty_state.visible && result.library.error_state.retry_visible },
    { item: 'Lời thoại lấy từ CSV, preview bắt buộc duyệt, Telegram trống', passed: result.studio.csv_voiceover_note && result.studio.preview_gate && result.studio.telegram_empty },
    { item: 'Trang credits, links LICENSES/CREDITS và 54 nguồn', passed: result.credits.heading === 'Bản quyền & Nguồn tài nguyên' && result.credits.source_table_rows === 54 && result.credits.links.length === 2 },
  ];
  for (const [name, measure] of Object.entries(result.viewports)) {
    assert(measure.scrollWidth <= measure.clientWidth,
      `${name}: tràn ngang (${measure.scrollWidth}px > ${measure.clientWidth}px).`);
    assert(measure.overflow_elements.length === 0,
      `${name}: phần tử vượt rìa viewport: ${JSON.stringify(measure.overflow_elements.slice(0, 3))}`);
  }
  assert(result.studio.language === 'vi' && result.studio.heading === 'Chọn prompt mẫu', 'Thiếu nhãn tiếng Việt đúng.');
  assert(result.studio.csv_voiceover_note && result.studio.preview_gate && result.studio.telegram_empty, 'Lưu ý CSV/duyệt preview/Telegram mặc định chưa đạt.');
  assert(result.credits.heading === 'Bản quyền & Nguồn tài nguyên' && result.credits.source_table_rows === 54,
    `Trang credits thiếu 54 nguồn: ${JSON.stringify(result.credits)}`);
  assert(result.credits.links.some((item) => item.href === '/credits/licenses.md') && result.credits.links.some((item) => item.href === '/credits/credits.md'), 'Thiếu links tải LICENSES/CREDITS.');
  assert(exceptions.length === 0, `JavaScript exception: ${exceptions.join('; ')}`);
  assert(result.checklist.every((item) => item.passed), `Checklist chưa đạt: ${JSON.stringify(result.checklist.filter((item) => !item.passed))}`);

  const outputPath = path.join(output, 'browser-observations.json');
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
