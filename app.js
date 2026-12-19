(function () {
  const STAGE_W = 1440;
  const STAGE_H = 810;

  const stage = document.getElementById('deckStage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const total = slides.length;
  let current = 0;

  const btnPrev = document.getElementById('btnPrev');
  const btnNext = document.getElementById('btnNext');
  const counterEl = document.getElementById('hudCounter');
  const progFill = document.getElementById('hudProgressFill');
  const chapterEl = document.getElementById('hudChapter');
  const overviewModal = document.getElementById('overviewModal');
  const overviewGrid = document.getElementById('overviewGrid');
  const btnOverview = document.getElementById('btnOverview');
  const btnCloseOv = document.getElementById('btnCloseOverview');
  const btnFullscreen = document.getElementById('btnFullscreen');
  const btnPrint = document.getElementById('btnPrint');

  // Responsive 16:9 stage scale
  function fitStage() {
    const padX = 36;
    const padY = 82; // top + bottom HUD clearance
    const vw = window.innerWidth - padX;
    const vh = window.innerHeight - padY;
    const scale = Math.min(vw / STAGE_W, vh / STAGE_H, 1.35);
    stage.style.transform = `scale(${Math.max(0.25, scale)})`;
  }
  window.addEventListener('resize', fitStage);
  fitStage();

  // Build Overview Grid
  function buildOverview() {
    overviewGrid.innerHTML = '';
    slides.forEach((s, idx) => {
      const btn = document.createElement('button');
      btn.className = 'ov-card' + (idx === current ? ' current' : '');
      const num = String(idx + 1).padStart(2, '0');
      const title = s.dataset.title || `Слайд ${num}`;
      const chap = s.dataset.chapter || '';
      btn.innerHTML = `
        <span class="ov-num">СЛАЙД ${num}</span>
        <span class="ov-title">${title}</span>
        <span class="ov-tag">${chap}</span>
      `;
      btn.addEventListener('click', () => {
        goTo(idx);
        toggleOverview(false);
      });
      overviewGrid.appendChild(btn);
    });
  }

  function toggleOverview(force) {
    const shouldOpen = typeof force === 'boolean' ? force : !overviewModal.classList.contains('open');
    overviewModal.classList.toggle('open', shouldOpen);
    if (shouldOpen) buildOverview();
  }

  function goTo(index) {
    const clamped = Math.max(0, Math.min(total - 1, index));
    current = clamped;
    slides.forEach((s, i) => s.classList.toggle('active', i === current));
    counterEl.textContent = `${String(current + 1).padStart(2, '0')} / ${String(total).padStart(2, '0')}`;
    progFill.style.width = `${((current + 1) / total) * 100}%`;
    chapterEl.textContent = slides[current].dataset.chapter || '';
    btnPrev.disabled = current === 0;
    btnNext.disabled = current === total - 1;
    history.replaceState(null, '', `#slide-${current + 1}`);
  }

  // Initial slide from hash
  const hashMatch = window.location.hash.match(/slide-(\d+)/);
  if (hashMatch) {
    const parsed = parseInt(hashMatch[1], 10) - 1;
    if (!Number.isNaN(parsed) && parsed >= 0 && parsed < total) {
      current = parsed;
    }
  }
  goTo(current);

  btnPrev.addEventListener('click', () => goTo(current - 1));
  btnNext.addEventListener('click', () => goTo(current + 1));
  btnOverview.addEventListener('click', () => toggleOverview());
  btnCloseOv.addEventListener('click', () => toggleOverview(false));
  btnPrint.addEventListener('click', () => window.print());
  btnFullscreen.addEventListener('click', () => {
    if (!document.fullscreenElement) {
      document.documentElement.requestFullscreen?.();
    } else {
      document.exitFullscreen?.();
    }
  });

  // Keyboard navigation (ignore when interacting with slider/inputs)
  document.addEventListener('keydown', (e) => {
    const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
    const isInput = tag === 'input' || tag === 'textarea' || tag === 'select';
    if (e.key === 'Escape') {
      toggleOverview(false);
      return;
    }
    if (isInput) return;

    if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {
      e.preventDefault();
      goTo(current + 1);
    } else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {
      e.preventDefault();
      goTo(current - 1);
    } else if (e.key === 'Home') {
      goTo(0);
    } else if (e.key === 'End') {
      goTo(total - 1);
    } else if (e.key.toLowerCase() === 'g' || e.key.toLowerCase() === 'п') {
      toggleOverview();
    } else if (e.key.toLowerCase() === 'f' || e.key.toLowerCase() === 'а') {
      btnFullscreen.click();
    }
  });

  // Interactive Demo 1: Slide 6 — Hub Omni-Input & Draft Chips
  const hubInput = document.getElementById('hubOmniText');
  const hubRouteBadge = document.getElementById('hubRouteBadge');
  const routeLabels = {
    stylist: { text: 'Маршрут: Агент «Стилист» · ~3 кред.', cls: 'badge stylist' },
    marketer: { text: 'Маршрут: Агент «Маркетолог» · ~4 кред.', cls: 'badge marketer' },
    tutor: { text: 'Маршрут: Агент «Репетитор» · Бесплатно в тарифе', cls: 'badge tutor' }
  };
  document.querySelectorAll('[data-draft-agent]').forEach((chip) => {
    chip.addEventListener('click', () => {
      const agent = chip.dataset.draftAgent;
      const prompt = chip.dataset.draftPrompt;
      if (hubInput) hubInput.textContent = prompt;
      if (hubRouteBadge && routeLabels[agent]) {
        hubRouteBadge.className = routeLabels[agent].cls;
        hubRouteBadge.textContent = routeLabels[agent].text;
      }
      document.querySelectorAll('.hub-agent-card-demo').forEach((c) => {
        c.style.boxShadow = c.dataset.agent === agent ? '0 0 0 2px currentColor' : '';
      });
    });
  });

  // Interactive Demo 2: Slide 10 — Stylist Before/After Slider + Edit Stack
  const baWrap = document.getElementById('baWrap');
  const baRange = document.getElementById('baRange');
  const baAfterLayer = document.getElementById('baAfterLayer');
  const baCost = document.getElementById('baCostLabel');
  const baPosLabel = document.getElementById('baPosLabel');

  function updateBA(val) {
    if (!baWrap) return;
    const clamped = Math.max(0, Math.min(100, Number(val)));
    baWrap.style.setProperty('--ba-pos', `${clamped}%`);
    if (baPosLabel) {
      baPosLabel.textContent = `Сплит: ${Math.round(clamped)}% · перетащите или ← / →`;
    }
  }
  if (baRange) {
    baRange.addEventListener('input', (e) => updateBA(e.target.value));
    updateBA(baRange.value);
  }

  // Edit Stack live filter preview
  const editItems = document.querySelectorAll('.edit-item[data-edit]');
  function recomputeEditPreview() {
    if (!baAfterLayer) return;
    let totalCredits = 0;
    let activeCount = 0;
    let filterParts = [];
    editItems.forEach((item) => {
      const isOn = !item.classList.contains('off');
      if (isOn) {
        activeCount++;
        totalCredits += Number(item.dataset.cost || 0);
        if (item.dataset.edit === 'light') filterParts.push('brightness(1.03)');
        if (item.dataset.edit === 'color') filterParts.push('saturate(1.06) contrast(1.03)');
        if (item.dataset.edit === 'bg') filterParts.push('sepia(0.05)');
      }
    });
    if (activeCount === 0) {
      baAfterLayer.style.opacity = '0';
    } else {
      baAfterLayer.style.opacity = '1';
      baAfterLayer.style.filter = filterParts.join(' ') || 'none';
    }
    if (baCost) {
      baCost.textContent = `${totalCredits} кред.`;
    }
  }
  editItems.forEach((item) => {
    item.addEventListener('click', () => {
      item.classList.toggle('off');
      recomputeEditPreview();
    });
  });
  recomputeEditPreview();

  // Interactive Demo 3: Slide 13 — Marketer Test Budget Calculator
  const adChecks = document.querySelectorAll('.ad-test-toggle');
  const budgetEl = document.getElementById('mkTestBudget');
  const countEl = document.getElementById('mkTestCount');
  function updateBudget() {
    let selected = 0;
    adChecks.forEach((btn) => {
      if (btn.dataset.selected === 'true') selected++;
    });
    if (countEl) countEl.textContent = `${selected} из ${adChecks.length}`;
    if (budgetEl) budgetEl.textContent = `${(selected * 3000).toLocaleString('ru-RU')} ₽`;
  }
  adChecks.forEach((btn) => {
    btn.addEventListener('click', () => {
      const on = btn.dataset.selected === 'true';
      btn.dataset.selected = on ? 'false' : 'true';
      btn.textContent = on ? '+ В тест' : '✓ В тесте';
      btn.classList.toggle('marketer', !on);
      updateBudget();
    });
  });
  updateBudget();

  // Interactive Demo 4: Slide 15 — Tutor Hint Ladder
  document.querySelectorAll('[data-hint-target]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const targetId = btn.dataset.hintTarget;
      const el = document.getElementById(targetId);
      if (el) {
        const nowVisible = el.classList.toggle('visible');
        btn.style.background = nowVisible ? '#fef3c7' : '';
        btn.style.borderColor = nowVisible ? '#f59e0b' : '';
      }
    });
  });

  // Expose minimal state for debugging if needed
  window.__deck = { goTo, getCurrent: () => current, total };
})();
