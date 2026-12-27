// The small parts that only this museum has. Nothing here leaves the device.
// 1. The week at the head of the page: the dates of this week in the Hebrew calendar, and today.
// 2. How the Hebrew of a text is shown: letters only, with vowels, or with vowels and accents (as the edition).
// 3. How the divine name is shown: as ה׳, or, if the visitor asks for it, as the edition writes it.
// 4. Whether the Hebrew of a sacred text goes to paper when the page is printed (off unless the visitor asks).
const root = document.documentElement;
const keep = { get(k) { try { return sessionStorage.getItem(k); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch { /* private mode */ } } };

// 1. the week
const week = document.querySelector('[data-week]');
if (week) {
  try {
    const now = new Date(); const start = new Date(now.getFullYear(), now.getMonth(), now.getDate() - now.getDay(), 12);
    const f = new Intl.DateTimeFormat('en-u-ca-hebrew', { day: 'numeric', month: 'short' });
    const full = new Intl.DateTimeFormat('en-u-ca-hebrew', { day: 'numeric', month: 'long', year: 'numeric' });
    if (f.resolvedOptions().calendar !== 'hebrew') throw new Error('no Hebrew calendar in this browser');
    week.querySelectorAll('[data-day]').forEach((li) => {
      const i = Number(li.dataset.day); const d = new Date(start); d.setDate(start.getDate() + i);
      li.querySelector('[data-d]').textContent = f.format(d);
      if (i === now.getDay()) { li.setAttribute('data-now', ''); li.setAttribute('aria-current', 'date'); }
    });
    const note = document.querySelector('[data-weeknote]');
    if (note) { note.textContent = `Today, by this device's clock: ${full.format(now)}. Computed by your browser; not yet checked against a printed calendar.`; note.hidden = false; }
  } catch { /* the names of the days stay; no date is shown */ }
}

// 2 and 3. the Hebrew of a text
const blocks = [...document.querySelectorAll('[data-hebrew]')];
const original = new Map(blocks.map((b) => [b, b.innerHTML]));
const ACCENTS = /[\u0591-\u05AF]/g, POINTS = /[\u05B0-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g;
const state = { layer: keep.get('layer') || 'accents', name: keep.get('name') || 'short' };
function strip(node) {
  const w = document.createTreeWalker(node, NodeFilter.SHOW_TEXT); const all = []; while (w.nextNode()) all.push(w.currentNode);
  for (const tn of all) {
    let s = tn.nodeValue.replace(ACCENTS, '');
    if (state.layer === 'letters') s = s.replace(POINTS, '').replace(/\u05BE/g, ' ').replace(/[\u05C0\u05C3]/g, '');
    tn.nodeValue = s;
  }
}
function render() {
  for (const b of blocks) {
    b.innerHTML = original.get(b);
    if (state.name === 'edition') b.querySelectorAll('[data-name]').forEach((n) => { n.textContent = n.dataset.full; });
    if (state.layer !== 'accents') strip(b);
  }
}
for (const set of document.querySelectorAll('[data-choice]')) {
  const key = set.dataset.choice; set.hidden = false;
  for (const input of set.querySelectorAll('input[type=radio]')) {
    input.checked = input.value === state[key];
    input.addEventListener('change', () => {
      state[key] = input.value; keep.set(key, input.value); render();
      const live = document.querySelector('[data-choice-live]'); if (live) live.textContent = input.closest('label').textContent.trim();
    });
  }
}
if (blocks.length && (state.layer !== 'accents' || state.name !== 'short')) render();

// 4. print
const pr = document.querySelector('[data-print-hebrew]');
if (pr) {
  pr.closest('[hidden]')?.removeAttribute('hidden');
  pr.addEventListener('change', () => { if (pr.checked) root.setAttribute('data-print-hebrew', ''); else root.removeAttribute('data-print-hebrew'); });
}
