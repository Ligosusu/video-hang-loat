(() => {
  'use strict';

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));
  const escapeText = (value) => String(value ?? '');
  const bytes = (file) => file ? file.size : 0;
  const formatSize = (value) => {
    if (!Number.isFinite(value) || value < 0) return '—';
    if (value < 1) return `${Math.round(value * 1024)} KiB`;
    return `${Number.isInteger(value) ? value : value.toFixed(1)} MiB`;
  };
  const safeUrl = (value) => {
    try {
      const url = new URL(value, window.location.origin);
      return ['http:', 'https:'].includes(url.protocol) ? url.href : '';
    } catch (_) { return ''; }
  };

  async function apiRequest(url, options = {}) {
    const response = await fetch(url, { credentials: 'same-origin', ...options });
    const type = response.headers.get('content-type') || '';
    let body;
    if (type.includes('application/json')) {
      body = await response.json();
    } else {
      const text = await response.text();
      body = text ? { detail: text.slice(0, 500) } : {};
    }
    if (!response.ok) {
      const message = body.detail || body.error || body.message || `Yêu cầu thất bại (HTTP ${response.status}).`;
      throw new Error(typeof message === 'string' ? message : JSON.stringify(message));
    }
    return body;
  }

  function initNavigation() {
    const toggle = $('.nav-toggle');
    const nav = $('#primary-nav');
    if (!toggle || !nav) return;
    toggle.addEventListener('click', () => {
      const open = toggle.getAttribute('aria-expanded') !== 'true';
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Đóng menu' : 'Mở menu');
      nav.classList.toggle('is-open', open);
    });
    nav.addEventListener('click', (event) => {
      if (event.target.closest('a')) {
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Mở menu');
        nav.classList.remove('is-open');
      }
    });
  }

  async function initCredits() {
    const container = $('#credits-content');
    if (!container) return;
    const errorBox = $('#credits-error');
    try {
      const data = await apiRequest('/api/credits');
      container.replaceChildren();
      (Array.isArray(data.sources) ? data.sources : []).forEach((source) => {
        const article = document.createElement('article');
        article.className = 'credits-source';
        const title = document.createElement('h3');
        title.textContent = source.title || 'Nguồn tài nguyên';
        const content = document.createElement('div');
        // API contract: server renders trusted HTML from local markdown files.
        content.innerHTML = source.html || '';
        article.append(title, content);
        container.append(article);
      });
      if (!container.children.length) container.textContent = 'Chưa có thông tin bản quyền.';
    } catch (error) {
      container.replaceChildren();
      if (errorBox) {
        errorBox.hidden = false;
        errorBox.textContent = `Không tải được thông tin bản quyền: ${error.message}`;
      }
    }
  }

  async function initVideoLibrary() {
    const results = $('#library-results');
    if (!results) return;
    const status = $('#library-status');
    const empty = $('#library-empty');
    const detail = $('#library-detail');
    const search = $('#library-search');
    const groupFilter = $('#library-group');
    const industryFilter = $('#library-industry');
    const textArea = $('#library-video-content');
    const variableArea = $('#library-variable-area');
    const sourceContent = $('#library-source-content');
    const exampleBox = $('#library-example');
    const exampleButton = $('#library-example-button');
    const insertButton = $('#library-insert');
    const specialBox = $('#library-special');
    let library = null;
    let kind = 'prompt';
    let selected = null;

    const stringValue = (value) => typeof value === 'string' ? value : JSON.stringify(value, null, 2);
    const appendText = (parent, tag, text, className = '') => {
      const node = document.createElement(tag);
      if (className) node.className = className;
      node.textContent = text ?? '';
      parent.append(node);
      return node;
    };
    const showLoadError = (error) => {
      status.className = 'library-status form-error';
      status.replaceChildren();
      appendText(status, 'span', `Không tải được thư viện prompt: ${error.message}`, 'library-error-text');
      const retry = document.createElement('button');
      retry.type = 'button'; retry.className = 'button button-secondary'; retry.textContent = 'Thử tải lại';
      retry.addEventListener('click', loadLibrary);
      status.append(retry);
      status.hidden = false;
      results.replaceChildren();
    };
    const findGroup = (id) => library?.groups?.find((item) => item.id === id);

    function renderList() {
      if (!library) return;
      const records = kind === 'prompt' ? library.prompts : library.skills;
      const query = (search?.value || '').trim().toLocaleLowerCase('vi');
      const groupId = groupFilter?.value || '';
      const industry = industryFilter?.value || '';
      const filtered = records.filter((item) => {
        const haystack = [item.name, item.group_name, item.industry, item.purpose, item.platform,
          item.content, item.example_output, item.declared_variables, item.checklist, item.render_notes]
          .map((value) => typeof value === 'string' ? value : JSON.stringify(value ?? ''))
          .join(' ').toLocaleLowerCase('vi');
        return (!groupId || item.group_id === groupId)
          && (!industry || item.industry === industry)
          && (!query || haystack.includes(query));
      });
      results.replaceChildren();
      filtered.forEach((item) => {
        const card = document.createElement('button');
        card.type = 'button';
        card.className = `library-result${selected?.id === item.id ? ' is-selected' : ''}`;
        card.setAttribute('aria-pressed', String(selected?.id === item.id));
        appendText(card, 'span', item.group_name, 'library-result-group');
        appendText(card, 'strong', item.name, 'library-result-title');
        if (item.industry) appendText(card, 'span', item.industry, 'library-result-industry');
        if (item.purpose) appendText(card, 'span', item.purpose, 'library-result-purpose');
        card.addEventListener('click', () => selectItem(item));
        results.append(card);
      });
      status.hidden = true;
      empty.hidden = filtered.length > 0;
      empty.textContent = records.length
        ? 'Không tìm thấy nội dung phù hợp. Hãy thử từ khóa khác hoặc xóa bớt bộ lọc.'
        : `Chưa có ${kind === 'prompt' ? 'prompt' : 'skill/checklist'} được nghiệm thu để hiển thị.`;
    }

    function renderVariableFields(item) {
      variableArea.replaceChildren();
      const fields = Array.isArray(item.variables) ? item.variables : [];
      if (!fields.length) {
        appendText(variableArea, 'p', 'Prompt này không có biến cần điền.', 'library-no-variables');
        return;
      }
      appendText(variableArea, 'h4', 'Biến cần điền');
      fields.forEach((field, index) => {
        const block = document.createElement('label');
        block.className = 'library-variable';
        appendText(block, 'span', field.label || field.key || `Biến ${index + 1}`, 'field-label');
        const sample = field.has_example ? stringValue(field.example) : '';
        const input = sample.length > 120 || sample.includes('\n')
          ? document.createElement('textarea') : document.createElement('input');
        if (input.tagName === 'INPUT') input.type = 'text';
        input.className = 'form-control';
        input.dataset.variableIndex = String(index);
        input.value = sample;
        input.placeholder = field.has_example ? 'Có thể chỉnh sửa giá trị ví dụ này' : 'Nhập giá trị cho biến';
        block.append(input);
        appendText(block, 'small', field.has_example ? 'Giá trị ví dụ đã điền; bạn có thể sửa trước khi chèn.' : 'Biến trong prompt chưa có ví dụ nguồn; hãy tự nhập giá trị.', 'field-help');
        variableArea.append(block);
      });
    }

    function renderCharacterDetails(details) {
      const section = document.createElement('section');
      section.className = 'library-special-card';
      appendText(section, 'h4', 'Đồng nhất nhân vật · tài nguyên Linh An');
      const imagePath = details.reference_image_path || 'references/linh-an-character-reference.png';
      appendText(section, 'p', `Đường dẫn gốc: ${imagePath}`, 'library-path-note');
      const imageUrl = details.reference_image_url;
      if (imageUrl) {
        const image = document.createElement('img');
        image.src = imageUrl; image.alt = 'Ảnh tham chiếu nhân vật Linh An trong thư viện GĐ3.5';
        image.loading = 'lazy'; image.className = 'character-reference-image';
        section.append(image);
      }
      const lockDetails = document.createElement('details');
      const lockSummary = appendText(lockDetails, 'summary', 'Mở khóa nhân vật chuẩn (nguyên văn)');
      lockSummary.className = 'library-summary';
      appendText(lockDetails, 'pre', details.character_lock || '', 'library-preserved-text');
      section.append(lockDetails);
      const scenes = Array.isArray(details.scene_examples) ? details.scene_examples : [];
      appendText(section, 'h4', `5 cảnh mẫu Linh An (${scenes.length})`);
      const sceneList = document.createElement('div'); sceneList.className = 'library-scene-list';
      scenes.forEach((scene) => {
        const entry = document.createElement('details');
        appendText(entry, 'summary', [scene.scene, scene.timecode].filter(Boolean).join(' · '), 'library-summary');
        if (scene.reference_image) appendText(entry, 'p', `Ảnh: ${scene.reference_image}`, 'library-path-note');
        appendText(entry, 'pre', scene.full_scene_prompt || '', 'library-preserved-text');
        sceneList.append(entry);
      });
      section.append(sceneList);
      specialBox.append(section);
    }

    function renderLipSyncDetails(details) {
      const section = document.createElement('section');
      section.className = 'library-special-card';
      appendText(section, 'h4', 'Khớp khẩu hình thoại · timing biên tập');
      const tableWrap = document.createElement('div'); tableWrap.className = 'library-table-wrap';
      const table = document.createElement('table'); table.className = 'library-timing-table';
      const header = document.createElement('thead'); const headRow = document.createElement('tr');
      ['Cảnh (giây)', 'Nhịp thoải mái', 'Nhanh vừa', 'Ghi chú'].forEach((label) => appendText(headRow, 'th', label));
      header.append(headRow); table.append(header);
      const body = document.createElement('tbody');
      (details.timing_table || []).forEach((row) => {
        const tr = document.createElement('tr');
        [row.duration_seconds, row.comfortable_syllables, row.fast_syllables, row.notes].forEach((value) => appendText(tr, 'td', value));
        body.append(tr);
      });
      table.append(body); tableWrap.append(table); section.append(tableWrap);
      appendText(section, 'p', 'Các con số là ước lượng biên tập, không phải căn chỉnh thực hay viseme; luôn kiểm tra audio/video và duyệt preview.', 'library-engine-note');
      (details.worked_timing_examples || []).forEach((example) => {
        const entry = document.createElement('details');
        appendText(entry, 'summary', `Ví dụ ${example.scene_duration_seconds} giây · ${example.syllable_count} tiếng`, 'library-summary');
        appendText(entry, 'p', example.dialogue || '', 'library-dialogue-example');
        const timeline = document.createElement('ol');
        (example.timeline || []).forEach((line) => appendText(timeline, 'li', line));
        entry.append(timeline); section.append(entry);
      });
      const workflow = Array.isArray(details.whisper_alignment_workflow) ? details.whisper_alignment_workflow : [];
      if (workflow.length) {
        const entry = document.createElement('details');
        appendText(entry, 'summary', 'Quy trình căn thời gian và duyệt', 'library-summary');
        const list = document.createElement('ol');
        workflow.forEach((step) => appendText(list, 'li', step));
        entry.append(list); section.append(entry);
      }
      specialBox.append(section);
    }

    function renderSpecialDetails(item) {
      specialBox.replaceChildren();
      const group = findGroup(item.group_id);
      const details = group?.details || {};
      if (item.group_id === 'character') renderCharacterDetails(details);
      if (item.group_id === 'lipsync') renderLipSyncDetails(details);
      if (item.kind === 'skill') {
        const card = document.createElement('section'); card.className = 'library-special-card';
        const checks = Array.isArray(item.checklist) ? item.checklist : [];
        if (checks.length) {
          appendText(card, 'h4', 'Checklist áp dụng');
          const list = document.createElement('ul');
          checks.forEach((check) => appendText(list, 'li', typeof check === 'string' ? check : stringValue(check)));
          card.append(list);
        }
        const notes = Array.isArray(item.render_notes) ? item.render_notes : (item.render_notes ? [item.render_notes] : []);
        if (notes.length) {
          appendText(card, 'h4', 'Ghi chú dựng/render');
          const list = document.createElement('ul'); notes.forEach((note) => appendText(list, 'li', stringValue(note))); card.append(list);
        }
        if (checks.length || notes.length) specialBox.append(card);
      }
    }

    function selectItem(item) {
      selected = item;
      detail.hidden = false;
      $('#library-detail-group').textContent = `${item.group_name} · ${item.acceptance_status}`;
      $('#library-detail-title').textContent = item.name;
      $('#library-detail-purpose').textContent = item.purpose || item.industry || 'Nội dung tham khảo đã qua QA.';
      const meta = $('#library-detail-meta'); meta.replaceChildren();
      [item.industry, item.platform, item.use_class].filter(Boolean).forEach((value) => appendText(meta, 'span', value, 'library-chip'));
      sourceContent.textContent = item.content || '';
      renderVariableFields(item);
      renderSpecialDetails(item);
      exampleBox.replaceChildren(); exampleBox.hidden = true;
      const exampleText = item.example_output ? stringValue(item.example_output) : '';
      exampleButton.disabled = !exampleText;
      exampleButton.textContent = exampleText ? 'Xem ví dụ đầu ra' : 'Chưa có ví dụ đầu ra';
      exampleButton.onclick = () => {
        if (exampleBox.hidden) {
          appendText(exampleBox, 'h4', 'Ví dụ đầu ra');
          appendText(exampleBox, 'pre', exampleText, 'library-preserved-text');
          exampleBox.hidden = false;
          exampleButton.textContent = 'Ẩn ví dụ đầu ra';
        } else {
          exampleBox.replaceChildren(); exampleBox.hidden = true;
          exampleButton.textContent = 'Xem ví dụ đầu ra';
        }
      };
      insertButton.textContent = item.kind === 'prompt' ? 'Chèn prompt vào ô nội dung video' : 'Chèn hướng dẫn vào ô nội dung video';
      insertButton.onclick = () => {
        let content = item.content || '';
        (item.variables || []).forEach((field, index) => {
          const input = variableArea.querySelector(`[data-variable-index="${index}"]`);
          if (input) content = content.split(field.token).join(input.value);
        });
        textArea.value = content;
        textArea.focus();
        textArea.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      };
      renderList();
      detail.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }

    async function loadLibrary() {
      status.className = 'library-status loading-line';
      status.replaceChildren();
      const spinner = document.createElement('span'); spinner.className = 'spinner'; spinner.setAttribute('aria-hidden', 'true'); status.append(spinner);
      status.append(document.createTextNode(' Đang tải thư viện…'));
      status.hidden = false; empty.hidden = true;
      try {
        library = await apiRequest('/api/video-library');
        if (library.qa_status !== 'PASS' || library.counts?.groups !== 16 || library.counts?.prompts !== 85 || library.counts?.skills !== 18) {
          throw new Error('Dữ liệu chưa đạt số lượng hoặc trạng thái QA công bố.');
        }
        $('#library-prompt-count').textContent = String(library.counts.prompts);
        $('#library-skill-count').textContent = String(library.counts.skills);
        groupFilter.replaceChildren();
        const allGroups = document.createElement('option'); allGroups.value = ''; allGroups.textContent = `Tất cả ${library.groups.length} nhóm`; groupFilter.append(allGroups);
        library.groups.forEach((group) => {
          const option = document.createElement('option'); option.value = group.id; option.textContent = `${group.name} · ${group.prompt_count} prompt`; groupFilter.append(option);
        });
        const industries = [...new Set([...library.prompts, ...library.skills].map((item) => item.industry).filter(Boolean))].sort((a, b) => a.localeCompare(b, 'vi'));
        industryFilter.replaceChildren();
        const allIndustries = document.createElement('option'); allIndustries.value = ''; allIndustries.textContent = 'Tất cả ngành'; industryFilter.append(allIndustries);
        industries.forEach((industry) => { const option = document.createElement('option'); option.value = industry; option.textContent = industry; industryFilter.append(option); });
        status.hidden = true;
        renderList();
      } catch (error) { showLoadError(error); }
    }

    search?.addEventListener('input', renderList);
    groupFilter?.addEventListener('change', renderList);
    industryFilter?.addEventListener('change', renderList);
    $$('.library-tab').forEach((tab) => tab.addEventListener('click', () => {
      kind = tab.dataset.libraryKind || 'prompt';
      $$('.library-tab').forEach((item) => {
        const active = item === tab;
        item.classList.toggle('is-selected', active);
        item.setAttribute('aria-selected', String(active));
      });
      selected = null; detail.hidden = true; renderList();
    }));
    $('#library-close')?.addEventListener('click', () => { detail.hidden = true; selected = null; renderList(); });
    await loadLibrary();
  }

  function initStudio() {
    const form = $('#studio-form');
    if (!form) return;
    const status = $('#form-status');
    const previewVideo = $('#preview-video');
    const previewPlaceholder = $('#preview-placeholder');
    const previewTitle = $('#preview-title');
    const previewExpiry = $('#preview-expiry');
    const approval = $('#preview-approved');
    const batchButton = $('#start-job');
    const previewButton = $('#create-preview');
    const resultsPanel = $('#results-panel');
    const resultsEmpty = $('#results-empty');
    const resultsContent = $('#results-content');
    const batchSizeInput = $('#batch-size');
    const workersInput = $('#workers');
    const batchEstimate = $('#batch-estimate');
    const batchList = $('#batch-list');
    const fileSpecs = {
      csv: { input: $('#csv-file'), hint: $('#csv-hint'), meta: $('#csv-file-meta'), drop: $('#csv-dropzone'), label: 'CSV', multiple: false },
      images: { input: $('#images-file'), hint: $('#images-hint'), meta: $('#images-file-meta'), drop: $('#images-dropzone'), label: 'ảnh', multiple: true },
      music: { input: $('#music-file'), hint: $('#music-hint'), meta: $('#music-file-meta'), drop: $('#music-dropzone'), label: 'nhạc nền', multiple: false },
      logo: { input: $('#logo-file'), hint: $('#logo-hint'), meta: $('#logo-file-meta'), drop: $('#logo-dropzone'), label: 'logo', multiple: false },
    };
    let catalog = null;
    let previewId = null;
    let previewWatched = false;
    let currentJob = null;
    let pollTimer = null;
    let requestBusy = false;
    let batchSettings = null;
    let selectedBatchPreset = 'standard';
    let csvDataRows = null;
    let csvReadSequence = 0;
    const BATCH_PREF_KEY = 'video-hang-loat.batch-settings.v1';

    function showStatus(message, kind = 'error') {
      if (!status) return;
      status.hidden = !message;
      status.className = `form-status ${kind === 'error' ? 'form-error' : kind === 'success' ? 'form-success' : ''}`;
      status.textContent = message || '';
      if (message) status.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
    }
    function setBusy(button, busy, label) {
      if (!button) return;
      button.disabled = busy;
      button.dataset.originalLabel ||= button.textContent.trim();
      button.innerHTML = busy ? `<span class="busy-label"><span class="spinner" aria-hidden="true"></span>${label}</span>` : button.dataset.originalLabel;
    }
    function mb(value) { return Number(value || 0); }
    function limitLabel(value) { return value ? `${formatSize(mb(value))}` : 'không giới hạn công bố'; }
    function formatDuration(seconds) {
      if (!Number.isFinite(seconds) || seconds < 0) return '—';
      const total = Math.max(0, Math.round(seconds));
      if (total < 60) return `${total} giây`;
      const hours = Math.floor(total / 3600);
      const minutes = Math.floor((total % 3600) / 60);
      const remainder = total % 60;
      if (hours) return `${hours} giờ ${minutes} phút`;
      return remainder ? `${minutes} phút ${remainder} giây` : `${minutes} phút`;
    }
    function countCsvDataRows(source) {
      const text = String(source || '').replace(/^\uFEFF/, '');
      let inQuotes = false; let field = ''; let fields = []; let records = 0;
      const finishRecord = () => {
        fields.push(field);
        if (fields.some((value) => value.trim().length > 0)) records += 1;
        fields = []; field = '';
      };
      for (let i = 0; i < text.length; i += 1) {
        const char = text[i];
        if (inQuotes) {
          if (char === '"' && text[i + 1] === '"') { field += '"'; i += 1; }
          else if (char === '"') inQuotes = false;
          else field += char;
        } else if (char === '"' && field.length === 0) inQuotes = true;
        else if (char === ',') { fields.push(field); field = ''; }
        else if (char === '\n' || char === '\r') {
          finishRecord();
          if (char === '\r' && text[i + 1] === '\n') i += 1;
        } else field += char;
      }
      if (field.length || fields.length) finishRecord();
      return Math.max(0, records - 1);
    }
    function saveBatchPreferences() {
      try {
        localStorage.setItem(BATCH_PREF_KEY, JSON.stringify({
          batch_size: Number(batchSizeInput?.value || 10),
          workers: Number(workersInput?.value || 2),
          preset: selectedBatchPreset,
        }));
      } catch (_) { /* localStorage may be disabled; settings still apply for this page */ }
    }
    function updateBatchEstimate() {
      if (!batchEstimate) return;
      if ($('#template')?.value === 'phong_canh') {
        batchEstimate.textContent = csvDataRows === null
          ? 'Mẫu phong_canh xuất mặc định 30 giây/video; thời gian render phụ thuộc CPU và ảnh nguồn.'
          : `${csvDataRows} video. Mẫu phong_canh xuất 30 giây/video mặc định, chạy tuần tự một worker; thời gian thực phụ thuộc CPU và ảnh nguồn.`;
        return;
      }
      if (csvDataRows === null) {
        batchEstimate.textContent = 'Nạp CSV để xem số đợt và ước tính thời gian hoàn thành.';
        return;
      }
      const count = csvDataRows;
      const batchSize = Math.max(1, Math.floor(Number(batchSizeInput?.value) || 1));
      const requestedWorkers = Math.max(1, Math.floor(Number(workersInput?.value) || 1));
      const reference = batchSettings?.qa_reference || { seconds: 335.062, videos: 20, workers: 2 };
      const secondsPerVideo = Number(reference.seconds) / Math.max(1, Number(reference.videos));
      const effectiveWorkers = Math.min(requestedWorkers, Number(batchSettings?.machine?.max_workers || requestedWorkers));
      const batchCount = count ? Math.ceil(count / batchSize) : 0;
      const estimateFor = (videos) => videos * secondsPerVideo * Number(reference.workers) / Math.max(1, effectiveWorkers);
      const firstBatchVideos = Math.min(count, batchSize);
      const suffix = count ? ` · ${batchCount} đợt tuần tự · đợt đầu ~${formatDuration(estimateFor(firstBatchVideos))} · toàn mẻ ~${formatDuration(estimateFor(count))}` : ' · chưa có dòng dữ liệu';
      batchEstimate.textContent = `${count} video${suffix}. Ước tính dựa trên QA Stage3 (${Number(reference.seconds).toFixed(1)} giây/${reference.videos} video tại ${reference.workers} luồng); thời gian thực tế có thể thay đổi.`;
    }
    function markBatchCustom() {
      selectedBatchPreset = 'custom';
      $$('.batch-preset').forEach((button) => {
        button.classList.remove('is-selected'); button.setAttribute('aria-pressed', 'false');
      });
      saveBatchPreferences();
      updateBatchEstimate();
    }
    function selectBatchPreset(id, persist = true) {
      const preset = batchSettings?.presets?.find((item) => item.id === id);
      if (!preset || !batchSizeInput || !workersInput) return false;
      selectedBatchPreset = id;
      batchSizeInput.value = String(preset.batch_size);
      workersInput.value = String(preset.workers);
      $$('.batch-preset').forEach((button) => {
        const selected = button.dataset.batchPreset === id;
        button.classList.toggle('is-selected', selected);
        button.setAttribute('aria-pressed', String(selected));
      });
      if (persist) saveBatchPreferences();
      updateBatchEstimate();
      return true;
    }
    async function updateCsvEstimate() {
      const file = fileSpecs.csv.input?.files?.[0];
      const sequence = ++csvReadSequence;
      if (!file) { csvDataRows = null; updateBatchEstimate(); return; }
      try {
        const text = await file.text();
        if (sequence !== csvReadSequence) return;
        csvDataRows = countCsvDataRows(text);
        updateBatchEstimate();
      } catch (_) {
        if (sequence === csvReadSequence) {
          csvDataRows = null;
          batchEstimate.textContent = 'Không đọc được CSV để ước tính; máy chủ sẽ xác thực tệp khi tạo preview.';
        }
      }
    }
    function setHint(type, description) {
      const spec = fileSpecs[type];
      if (!spec || !spec.hint) return;
      const cap = catalog && catalog.limits ? catalog.limits : {};
      const key = { csv: 'csv_mb', images: 'image_mb', music: 'music_mb', logo: 'logo_mb' }[type];
      const total = type === 'images' && cap.total_images_mb ? ` · tổng tối đa ${formatSize(mb(cap.total_images_mb))}` : '';
      const count = type === 'images' && cap.max_images ? ` · tối đa ${cap.max_images} ảnh` : '';
      const accepted = type === 'csv' ? 'Tệp .csv' : type === 'images' ? 'PNG, JPG hoặc WebP' : type === 'music' ? 'WAV, MP3, AAC, M4A, OGG, FLAC' : 'PNG, JPG hoặc WebP';
      spec.hint.textContent = `${accepted} · ${limitLabel(cap[key])} mỗi tệp${count}${total}${description ? ` · ${description}` : ''}`;
    }
    function optionLabel(item) { return item.label || item.id || ''; }
    function populateSelect(id, items, placeholder, preferred) {
      const select = document.getElementById(id);
      if (!select) return;
      select.replaceChildren();
      const empty = document.createElement('option');
      empty.value = '';
      empty.textContent = placeholder;
      select.append(empty);
      (Array.isArray(items) ? items : []).forEach((item) => {
        const option = document.createElement('option');
        option.value = item.id;
        option.textContent = optionLabel(item);
        if (item.description) option.dataset.description = item.description;
        if (item.template) option.dataset.template = item.template;
        select.append(option);
      });
      const selected = Array.from(select.options).find((option) => option.value === preferred) || select.options[1];
      if (selected) select.value = selected.value;
    }
    function toggleLandscapeMode() {
      const active = $('#template')?.value === 'phong_canh';
      [['music-field', active], ['logo-field', active], ['hook-field', active],
       ['platform-field', active], ['subtitle-field', active], ['workers-field', active], ['voice-panel', active]].forEach(([id, hidden]) => {
        const element = document.getElementById(id);
        if (element) element.hidden = hidden;
      });
      const workers = $('#workers');
      if (workers) {
        if (active && !workers.disabled) {
          workers.dataset.preLandscapeValue = workers.value;
          workers.value = '1';
          workers.disabled = true;
        } else if (!active && workers.disabled) {
          workers.disabled = false;
          workers.value = workers.dataset.preLandscapeValue || workers.value;
        }
      }
      const note = $('#landscape-mode-note');
      if (note) note.hidden = !active;
      const imagesHint = $('#images-hint');
      if (imagesHint) {
        imagesHint.dataset.defaultText ||= imagesHint.textContent;
        imagesHint.textContent = active
          ? 'Phong cảnh cần đúng một ảnh · ảnh dọc/ngang quyết định khung hình.'
          : imagesHint.dataset.defaultText;
      }
      updateBatchEstimate();
    }
    function updateTemplate() {
      const industry = $('#industry');
      const template = $('#template');
      if (!industry || !template || !catalog) return;
      const selected = (catalog.industries || []).find((item) => item.id === industry.value);
      const templateId = selected && selected.template;
      if (templateId && Array.from(template.options).some((option) => option.value === templateId)) template.value = templateId;
      const option = template.options[template.selectedIndex];
      const help = $('#template-description');
      if (help) help.textContent = option?.dataset.description || selected?.description || 'Chọn mẫu video phù hợp với sản phẩm.';
      toggleLandscapeMode();
    }
    function updateDescription(selectId, targetId, items) {
      const select = document.getElementById(selectId);
      const target = document.getElementById(targetId);
      if (!select || !target) return;
      const selected = (items || []).find((item) => item.id === select.value);
      target.textContent = selected?.description || '';
    }
    function updateFileMeta(type, files) {
      const spec = fileSpecs[type];
      if (!spec || !spec.meta) return;
      const selected = Array.from(files || []);
      spec.meta.textContent = selected.length ? selected.map((file) => `${file.name} · ${formatSize(bytes(file) / 1048576)}`).join(' · ') : 'Chưa chọn tệp';
      spec.drop?.classList.remove('is-invalid');
    }
    function getValidationErrors() {
      const errors = [];
      const cap = catalog?.limits || {};
      const csv = fileSpecs.csv.input?.files?.[0];
      const images = Array.from(fileSpecs.images.input?.files || []);
      const music = fileSpecs.music.input?.files?.[0];
      const logo = fileSpecs.logo.input?.files?.[0];
      if (!csv) errors.push(['csv', 'Vui lòng chọn tệp CSV.']);
      if (csv && !csv.name.toLowerCase().endsWith('.csv') && csv.type !== 'text/csv') errors.push(['csv', 'Tệp dữ liệu cần có định dạng CSV.']);
      if (!images.length) errors.push(['images', $('#template')?.value === 'phong_canh'
        ? 'Vui lòng chọn đúng một ảnh phong cảnh.' : 'Vui lòng chọn ít nhất một ảnh sản phẩm.']);
      if ($('#template')?.value === 'phong_canh' && images.length !== 1) {
        errors.push(['images', 'Mẫu phong_canh chỉ nhận đúng một ảnh nguồn.']);
      }
      const checks = [
        ['csv', csv, 'csv_mb', 'CSV'],
        ['music', music, 'music_mb', 'Nhạc nền'],
        ['logo', logo, 'logo_mb', 'Logo'],
      ];
      checks.forEach(([type, file, key, label]) => {
        const max = mb(cap[key]);
        if (file && max > 0 && bytes(file) > max * 1048576) errors.push([type, `${label} vượt quá giới hạn ${formatSize(max)}.`]);
      });
      const imageMax = mb(cap.image_mb);
      const totalMax = mb(cap.total_images_mb);
      const maxCount = Number(cap.max_images || 0);
      if (maxCount && images.length > maxCount) errors.push(['images', `Chỉ được tải tối đa ${maxCount} ảnh.`]);
      if (imageMax > 0 && images.some((file) => bytes(file) > imageMax * 1048576)) errors.push(['images', `Mỗi ảnh không được vượt quá ${formatSize(imageMax)}.`]);
      const totalImages = images.reduce((sum, file) => sum + bytes(file), 0);
      if (totalMax > 0 && totalImages > totalMax * 1048576) errors.push(['images', `Tổng dung lượng ảnh vượt quá ${formatSize(totalMax)}.`]);
      ['industry', 'template', 'platform', 'subtitle_preset'].forEach((id) => {
        const select = document.getElementById(id);
        if (select && !select.value) errors.push([null, 'Vui lòng chọn đầy đủ ngành hàng, mẫu, nền tảng và phụ đề.']);
      });
      const batchSize = Number(batchSizeInput?.value);
      const maxBatchSize = Number(batchSettings?.max_batch_size || 500);
      if (!Number.isInteger(batchSize) || batchSize < 1 || batchSize > maxBatchSize) {
        errors.push([null, `Số video mỗi đợt cần là số nguyên từ 1 đến ${maxBatchSize}.`]);
      }
      const workers = Number(workersInput?.value);
      const maxWorkers = Number(batchSettings?.machine?.max_workers || 1);
      if (!Number.isInteger(workers) || workers < 1 || workers > maxWorkers) {
        errors.push([null, `Số luồng render cần là số nguyên từ 1 đến ${maxWorkers} theo CPU/RAM khả dụng.`]);
      }
      return errors;
    }
    function validate() {
      const errors = getValidationErrors();
      $$('.dropzone', form).forEach((zone) => zone.classList.remove('is-invalid'));
      if (errors.length) {
        const first = errors[0];
        const spec = first[0] && fileSpecs[first[0]];
        if (spec?.drop) spec.drop.classList.add('is-invalid');
        showStatus(errors[0][1]);
        if (spec?.input) spec.input.focus({ preventScroll: true });
        return false;
      }
      showStatus('');
      return true;
    }
    function applyBatchSettings(settings) {
      batchSettings = settings || null;
      const machine = batchSettings?.machine || {};
      const maxBatchSize = Number(batchSettings?.max_batch_size || 500);
      const maxWorkers = Math.max(1, Number(machine.max_workers || 1));
      if (batchSizeInput) batchSizeInput.max = String(maxBatchSize);
      if (workersInput) workersInput.max = String(maxWorkers);
      const workerHelp = $('#workers-help');
      if (workerHelp) workerHelp.textContent = `Máy hiện nhận ${Number(machine.logical_cpus || maxWorkers)} CPU logic, RAM khả dụng ${Number(machine.available_ram_gb || 0).toFixed(1)} GiB; tối đa an toàn ${maxWorkers} luồng. Engine vẫn áp dụng giới hạn CPU/RAM.`;
      const machineNote = $('#batch-machine-note');
      if (machineNote) machineNote.textContent = `Mức gợi ý cân theo cấu hình QA hiện tại (${Number(machine.logical_cpus || 0)} CPU logic, ${Number(machine.available_ram_gb || 0).toFixed(1)} GiB RAM khả dụng; trần ${maxWorkers} luồng). “Tối đa” có thể thấp hơn trên máy nhỏ.`;
      (batchSettings?.presets || []).forEach((preset) => {
        const button = $(`[data-batch-preset="${preset.id}"]`);
        const label = $(`#preset-${preset.id}-label`);
        if (button) {
          const title = $('strong', button);
          if (title && preset.label) title.textContent = preset.label.replace(' an toàn', '');
        }
        if (label) label.textContent = `${preset.batch_size} video · ${preset.workers} luồng`;
      });
      let saved = null;
      try { saved = JSON.parse(localStorage.getItem(BATCH_PREF_KEY) || 'null'); } catch (_) { saved = null; }
      const savedPreset = saved?.preset;
      if (savedPreset && savedPreset !== 'custom' && selectBatchPreset(savedPreset, false)) return;
      if (saved && Number.isInteger(Number(saved.batch_size)) && Number.isInteger(Number(saved.workers))) {
        batchSizeInput.value = String(Math.min(maxBatchSize, Math.max(1, Number(saved.batch_size))));
        workersInput.value = String(Math.min(maxWorkers, Math.max(1, Number(saved.workers))));
        selectedBatchPreset = 'custom';
        $$('.batch-preset').forEach((button) => {
          button.classList.remove('is-selected'); button.setAttribute('aria-pressed', 'false');
        });
      } else {
        selectBatchPreset('standard', false);
      }
      updateBatchEstimate();
    }
    function populateCatalog(data) {
      catalog = data || {};
      applyBatchSettings(catalog.batch_settings);
      populateSelect('industry', catalog.industries, 'Chọn ngành hàng');
      const templates = [];
      const unique = new Set();
      const templateCatalog = new Map((catalog.templates || []).map((item) => [item.id, item]));
      (catalog.industries || []).forEach((industry) => {
        if (industry.template && !unique.has(industry.template)) {
          unique.add(industry.template);
          const template = templateCatalog.get(industry.template);
          templates.push(template || { id: industry.template, label: industry.template_label || industry.template, description: industry.description || '' });
        }
      });
      if (Array.isArray(catalog.templates)) catalog.templates.forEach((item) => { if (!unique.has(item.id)) { unique.add(item.id); templates.push(item); } });
      populateSelect('template', templates, 'Chọn mẫu video');
      populateSelect('hook-mode', catalog.hooks, 'Chọn cách mở đầu');
      populateSelect('platform', catalog.platforms, 'Chọn nền tảng');
      populateSelect('subtitle-preset', catalog.subtitles, 'Chọn kiểu phụ đề');
      Object.keys(fileSpecs).forEach((type) => setHint(type));
      const industry = $('#industry');
      industry?.addEventListener('change', () => {
        updateTemplate();
        updateDescription('industry', 'industry-description', catalog.industries);
      });
      $('#template')?.addEventListener('change', () => {
        const selectedTemplate = $('#template')?.value;
        const selectedIndustry = (catalog.industries || []).find((item) => item.template === selectedTemplate);
        if (selectedIndustry && industry) {
          industry.value = selectedIndustry.id;
          updateDescription('industry', 'industry-description', catalog.industries);
        }
        const option = $('#template').options[$('#template').selectedIndex];
        const help = $('#template-description');
        if (help) help.textContent = option?.dataset.description || selectedIndustry?.description || 'Chọn mẫu video phù hợp.';
        toggleLandscapeMode();
      });
      $('#platform')?.addEventListener('change', () => updateDescription('platform', 'platform-description', catalog.platforms));
      $('#hook-mode')?.addEventListener('change', () => updateDescription('hook-mode', 'hook-description', catalog.hooks));
      $('#subtitle-preset')?.addEventListener('change', () => updateDescription('subtitle-preset', 'subtitle-description', catalog.subtitles));
      updateTemplate();
      updateDescription('industry', 'industry-description', catalog.industries);
      updateDescription('platform', 'platform-description', catalog.platforms);
      updateDescription('hook-mode', 'hook-description', catalog.hooks);
      updateDescription('subtitle-preset', 'subtitle-description', catalog.subtitles);
    }
    function wireFile(type) {
      const spec = fileSpecs[type];
      if (!spec?.input) return;
      spec.input.addEventListener('change', () => {
        updateFileMeta(type, spec.input.files);
        if (type === 'csv') updateCsvEstimate();
      });
      const zone = spec.drop;
      if (!zone) return;
      zone.addEventListener('keydown', (event) => {
        if (event.target !== zone) return;
        if (event.key === 'Enter' || event.key === ' ') { event.preventDefault(); spec.input.click(); }
      });
      ['dragenter', 'dragover'].forEach((name) => zone.addEventListener(name, (event) => { event.preventDefault(); zone.classList.add('is-dragover'); }));
      ['dragleave', 'dragend'].forEach((name) => zone.addEventListener(name, (event) => { event.preventDefault(); zone.classList.remove('is-dragover'); }));
      zone.addEventListener('drop', (event) => {
        event.preventDefault(); zone.classList.remove('is-dragover');
        const incoming = Array.from(event.dataTransfer?.files || []);
        if (!incoming.length) return;
        const transfer = new DataTransfer();
        (spec.multiple ? incoming : incoming.slice(0, 1)).forEach((file) => transfer.items.add(file));
        spec.input.files = transfer.files;
        updateFileMeta(type, spec.input.files);
        if (type === 'csv') updateCsvEstimate();
      });
    }
    function updateBatchAvailability() {
      if (batchButton) batchButton.disabled = !(previewId && previewWatched && approval?.checked) || requestBusy;
    }
    function resetPreview() {
      previewId = null;
      previewWatched = false;
      previewVideo.pause();
      previewVideo.removeAttribute('src');
      previewVideo.load();
      previewVideo.hidden = true;
      previewPlaceholder.hidden = false;
      $('#approval-wrap').hidden = true;
      if (previewTitle) previewTitle.textContent = 'Chưa có preview';
      if (previewExpiry) previewExpiry.textContent = '';
      approval.checked = false;
      approval.disabled = true;
      updateBatchAvailability();
    }
    function dateLabel(value) {
      if (!value) return '';
      const date = new Date(value);
      return Number.isNaN(date.valueOf()) ? '' : `Hết hạn ${date.toLocaleString('vi-VN', { dateStyle: 'short', timeStyle: 'short' })}`;
    }
    async function createPreview() {
      if (requestBusy || !validate()) return;
      resetPreview();
      requestBusy = true;
      setBusy(previewButton, true, 'Đang tạo preview…');
      try {
        const data = new FormData(form);
        data.delete('images');
        Array.from(fileSpecs.images.input.files).forEach((file) => data.append('images', file));
        if ($('#template')?.value === 'phong_canh') {
          ['music', 'logo', 'hook_text', 'voice'].forEach((name) => data.delete(name));
        }
        const result = await apiRequest('/api/previews', { method: 'POST', body: data });
        if (!result.preview_id || !result.video_url) throw new Error('Phản hồi preview thiếu mã hoặc đường dẫn video.');
        const videoUrl = safeUrl(result.video_url);
        if (!videoUrl) throw new Error('Đường dẫn video preview không hợp lệ.');
        previewId = result.preview_id;
        previewVideo.src = videoUrl;
        previewVideo.hidden = false;
        previewPlaceholder.hidden = true;
        previewVideo.load();
        if (previewTitle) previewTitle.textContent = result.row_title || 'Preview đã sẵn sàng';
        if (previewExpiry) previewExpiry.textContent = dateLabel(result.expires_at);
        $('#approval-wrap').hidden = false;
        approval.checked = false;
        approval.disabled = true;
        updateBatchAvailability();
        showStatus('Preview đã render xong. Hãy phát hết video để mở xác nhận duyệt trước khi chạy mẻ.', 'success');
      } catch (error) {
        resetPreview();
        showStatus(`Không tạo được preview: ${error.message}`);
      } finally {
        requestBusy = false;
        setBusy(previewButton, false);
        updateBatchAvailability();
      }
    }
    async function acknowledgePreviewPlayback() {
      if (!previewId || previewWatched || !previewVideo.ended) return;
      try {
        await apiRequest(`/api/previews/${encodeURIComponent(previewId)}/approve`, { method: 'POST' });
        previewWatched = true;
        approval.disabled = false;
        updateBatchAvailability();
        showStatus('Đã xem hết preview. Đánh dấu xác nhận duyệt để mở nút chạy mẻ.', 'success');
      } catch (error) {
        showStatus(`Không ghi nhận được lượt xem preview: ${error.message}`);
      }
    }
    function renderVideoItems(items) {
      const list = $('#video-list');
      if (!list) return;
      list.replaceChildren();
      (Array.isArray(items) ? items : []).forEach((item) => {
        const li = document.createElement('li'); li.className = 'video-item';
        const index = document.createElement('span'); index.className = 'video-index';
        index.textContent = item.batch_number ? `Đ${item.batch_number} · ${item.index ?? '—'}` : String(item.index ?? '—');
        const info = document.createElement('span'); info.className = 'video-info';
        const title = document.createElement('span'); title.className = 'video-title'; title.textContent = item.title || `Video ${item.index ?? ''}`;
        info.append(title);
        const state = document.createElement('span'); state.className = 'video-state'; state.textContent = item.status || 'Đang chờ';
        const normalized = String(item.status || '').toLowerCase();
        if (['success', 'succeeded', 'done', 'completed', 'thành công'].includes(normalized)) state.classList.add('done');
        if (item.error) { const err = document.createElement('small'); err.className = 'video-error'; err.textContent = item.error; info.append(err); }
        info.append(state);
        li.append(index, info);
        const download = safeUrl(item.download_url);
        if (download) {
          const link = document.createElement('a'); link.className = 'download-link'; link.href = download; link.setAttribute('aria-label', `Tải ${item.title || `video ${item.index}`}`); link.setAttribute('download', '');
          link.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0 4-4m-4 4-4-4M4 17v3h16v-3"/></svg>';
          li.append(link);
        } else if (item.error) state.textContent = 'Lỗi';
        list.append(li);
      });
    }
    function renderBatchProgress(batches, videoItems) {
      if (!batchList) return;
      batchList.replaceChildren();
      const items = Array.isArray(videoItems) ? videoItems : [];
      (Array.isArray(batches) ? batches : []).forEach((batch) => {
        const number = Number(batch.batch_number || 0);
        const batchItems = items.filter((item) => Number(item.batch_number) === number);
        const finishedItems = batchItems.filter((item) => ['thành công', 'lỗi'].includes(normalizeStatus(item.status)) || normalizeStatus(item.status).startsWith('lỗi'));
        const card = document.createElement('article'); card.className = 'batch-progress-card';
        const top = document.createElement('div'); top.className = 'batch-progress-top';
        const title = document.createElement('strong'); title.className = 'batch-progress-title';
        const first = batch.start_index ?? batchItems[0]?.index ?? '—';
        const last = batch.end_index ?? batchItems[batchItems.length - 1]?.index ?? '—';
        title.textContent = `Đợt ${number}${batch.batch_count ? `/${batch.batch_count}` : ''} · video ${first}–${last}`;
        const state = document.createElement('span'); state.className = 'batch-progress-state';
        const rawStatus = normalizeStatus(batch.status);
        const statusLabels = { queued: 'Đang chờ', running: 'Đang chạy', completed: 'Hoàn tất', failed: 'Lỗi' };
        state.textContent = statusLabels[rawStatus] || batch.status || 'Đang chờ';
        if (rawStatus === 'completed') state.classList.add('is-done');
        if (rawStatus === 'failed') state.classList.add('is-failed');
        top.append(title, state); card.append(top);
        const detail = document.createElement('p'); detail.className = 'batch-progress-detail';
        const succeeded = Number(batch.success_count || 0);
        const failed = Number(batch.failure_count || 0);
        const localDone = Math.max(finishedItems.length, succeeded + failed);
        let summary = `${localDone}/${Number(batch.batch_size || batchItems.length)} video · ${succeeded} thành công · ${failed} lỗi`;
        if (rawStatus === 'running') summary += ` · tiến độ trong đợt ${localDone}/${Number(batch.batch_size || batchItems.length)}`;
        if (rawStatus === 'queued') summary += ' · chờ đợt trước hoàn tất';
        const elapsed = Number(batch.elapsed_including_zip_seconds ?? batch.elapsed_seconds);
        if (Number.isFinite(elapsed) && elapsed > 0) summary += ` · ${formatDuration(elapsed)}${batch.zip_seconds ? ` (ZIP ${formatDuration(Number(batch.zip_seconds))})` : ''}`;
        detail.textContent = summary; card.append(detail);
        const zipUrl = rawStatus === 'completed' && batch.zip_ready ? safeUrl(batch.zip_url) : '';
        if (zipUrl) {
          const link = document.createElement('a'); link.className = 'batch-download';
          link.href = zipUrl; link.setAttribute('download', '');
          link.textContent = `Tải ZIP đợt ${number} ngay (${succeeded} video)`;
          card.append(link);
        } else if (rawStatus === 'completed') {
          const note = document.createElement('p'); note.className = 'batch-progress-detail';
          note.textContent = 'Đợt hoàn tất nhưng không có video thành công để đưa vào ZIP.'; card.append(note);
        }
        batchList.append(card);
      });
    }
    function normalizeStatus(status) { return String(status || '').toLowerCase(); }
    function jobStatusLabel(status) {
      return ({ queued: 'Đang chờ', running: 'Đang chạy', completed: 'Hoàn tất', failed: 'Lỗi' })[normalizeStatus(status)] || status || 'Đang xử lý';
    }
    function jobIsFinished(status, data) {
      const value = normalizeStatus(status);
      return Boolean(data?.error) || ['completed', 'complete', 'done', 'success', 'succeeded', 'failed', 'cancelled', 'canceled', 'finished'].includes(value);
    }
    function renderJob(data) {
      const progress = Math.max(0, Math.min(100, Number(data.progress || 0)));
      $('#job-progress').style.width = `${progress}%`;
      $('#job-progress').parentElement.setAttribute('aria-valuenow', String(progress));
      $('#job-progress-text').textContent = `${progress}%`;
      $('#job-count-text').textContent = `${Number(data.done || 0)} / ${Number(data.total || 0)} video`;
      $('#job-status').textContent = jobStatusLabel(data.status);
      $('#job-status').className = 'status-pill';
      if (jobIsFinished(data.status, data)) $('#job-status').classList.add(data.error || normalizeStatus(data.status) === 'failed' ? 'status-failed' : 'status-done');
      const count = $('#job-success-count');
      if (count) count.textContent = `${Number(data.success_count || 0)} thành công · ${Number(data.failure_count || 0)} lỗi`;
      const error = $('#job-error');
      if (data.error) { error.hidden = false; error.textContent = `Lỗi: ${data.error}`; } else { error.hidden = true; error.textContent = ''; }
      renderVideoItems(data.video_items);
      renderBatchProgress(data.batches, data.video_items);
      const zipButton = $('#zip-download');
      const zipUrl = safeUrl(data.zip_url);
      if (zipUrl) { zipButton.href = zipUrl; zipButton.hidden = false; } else { zipButton.hidden = true; }
      const expiry = $('#job-expiry');
      expiry.textContent = dateLabel(data.expires_at);
      resultsEmpty.hidden = true;
      resultsContent.hidden = false;
      if (jobIsFinished(data.status, data)) {
        clearTimeout(pollTimer); pollTimer = null;
        if (!data.error) showStatus('Mẻ video đã hoàn tất. Bạn có thể tải các video bên dưới.', 'success');
        else showStatus(`Mẻ video gặp lỗi: ${data.error}`);
      }
    }
    async function pollJob() {
      if (!currentJob) return;
      try {
        const result = await apiRequest(`/api/jobs/${encodeURIComponent(currentJob)}`);
        renderJob(result);
        if (!jobIsFinished(result.status, result)) pollTimer = setTimeout(pollJob, 1500);
      } catch (error) {
        showStatus(`Không cập nhật được tiến độ: ${error.message}`);
        pollTimer = setTimeout(pollJob, 3000);
      }
    }
    async function startJob() {
      if (!previewId || !approval.checked || requestBusy) return;
      const token = $('#telegram-bot-token').value.trim();
      const chatId = $('#telegram-chat-id').value.trim();
      if (Boolean(token) !== Boolean(chatId)) {
        showStatus('Để trống cả hai trường Telegram hoặc điền đầy đủ cả Bot Token và Chat ID.');
        (token ? $('#telegram-chat-id') : $('#telegram-bot-token')).focus();
        return;
      }
      requestBusy = true;
      updateBatchAvailability();
      setBusy(batchButton, true, 'Đang khởi chạy…');
      showStatus('');
      try {
        const payload = {
          preview_id: previewId,
          approved: true,
          telegram_bot_token: token,
          telegram_chat_id: chatId,
          public_base_url: $('#public-base-url').value.trim(),
        };
        const result = await apiRequest('/api/jobs', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload) });
        if (!result.job_id) throw new Error('Phản hồi khởi chạy thiếu mã công việc.');
        currentJob = result.job_id;
        resultsPanel.hidden = false;
        resultsEmpty.hidden = false;
        resultsContent.hidden = true;
        if (pollTimer) clearTimeout(pollTimer);
        await pollJob();
      } catch (error) {
        showStatus(`Không thể chạy mẻ video: ${error.message}`);
      } finally {
        requestBusy = false;
        setBusy(batchButton, false);
        updateBatchAvailability();
      }
    }

    Object.keys(fileSpecs).forEach(wireFile);
    const invalidatePreviewOnEdit = () => {
      if (!previewId) return;
      resetPreview();
      showStatus('Thiết lập hoặc tệp đã thay đổi. Hãy tạo và xem preview mới trước khi chạy mẻ.', 'info');
    };
    batchSizeInput?.addEventListener('input', () => { markBatchCustom(); invalidatePreviewOnEdit(); });
    workersInput?.addEventListener('input', () => { markBatchCustom(); invalidatePreviewOnEdit(); });
    $$('.batch-preset').forEach((button) => button.addEventListener('click', () => {
      if (selectBatchPreset(button.dataset.batchPreset)) invalidatePreviewOnEdit();
    }));
    updateBatchEstimate();
    form.addEventListener('input', invalidatePreviewOnEdit);
    form.addEventListener('change', invalidatePreviewOnEdit);
    previewVideo?.addEventListener('ended', acknowledgePreviewPlayback);
    approval?.addEventListener('change', updateBatchAvailability);
    previewButton?.addEventListener('click', createPreview);
    batchButton?.addEventListener('click', startJob);
    form.addEventListener('submit', (event) => event.preventDefault());
    const hookMode = $('#hook-mode');
    hookMode?.addEventListener('change', () => {
      const textField = $('#hook-text-wrap');
      const selected = catalog?.hooks?.find((item) => item.id === hookMode.value);
      const needsText = /custom|manual|text|tùy|tuỳ/i.test(`${hookMode.value} ${selected?.label || ''}`);
      textField.hidden = !needsText;
    });
    updateBatchAvailability();
    apiRequest('/api/catalog').then(populateCatalog).catch((error) => {
      showStatus(`Không tải được danh mục thiết lập: ${error.message}. Hãy thử tải lại trang.`);
      Object.values(fileSpecs).forEach((spec) => { if (spec.hint) spec.hint.textContent = 'Không tải được giới hạn dung lượng từ danh mục.'; });
      if (previewButton) previewButton.disabled = true;
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initCredits();
    initStudio();
    initVideoLibrary();
  });
})();
