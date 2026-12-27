// How the Hebrew of a text is shown (letters only, with vowels, with vowels and accents), how the divine name is shown, and whether the Hebrew goes to paper.
// The words of the edition stay in the page, letter for letter; only what is shown changes. The choice is kept for this visit and never leaves the device.
const keep = { get(k) { try { return sessionStorage.getItem(k); } catch { return null; } }, set(k, v) { try { sessionStorage.setItem(k, v); } catch { /* private mode */ } } };
const ACCENTS = /[\u0591-\u05AF]/g, POINTS = /[\u05B0-\u05BD\u05BF\u05C1\u05C2\u05C4\u05C5\u05C7]/g;
export function init(host) {
  const blocks = [...document.querySelectorAll('[data-hebrew]')];
  const first = new Map(blocks.map((b) => [b, b.innerHTML]));
  const state = { layer: keep.get('layer') || 'accents', name: keep.get('name') || 'short' };
  const strip = (node) => {
    const walk = document.createTreeWalker(node, NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      let s = walk.currentNode.nodeValue.replace(ACCENTS, '');
      if (state.layer === 'letters') s = s.replace(POINTS, '').replace(/\u05BE/g, ' ').replace(/[\u05C0\u05C3]/g, '');
      walk.currentNode.nodeValue = s;
    }
  };
  const render = () => {
    for (const b of blocks) {
      b.innerHTML = first.get(b);
      if (state.name === 'edition') for (const n of b.querySelectorAll('[data-name]')) n.textContent = n.dataset.full;
      if (state.layer !== 'accents') strip(b);
    }
  };
  for (const set of host.querySelectorAll('[data-choice]')) {
    const key = set.dataset.choice;
    set.hidden = false;
    for (const input of set.querySelectorAll('input[type=radio]')) {
      input.checked = input.value === state[key];
      input.addEventListener('change', () => {
        state[key] = input.value; keep.set(key, input.value); render();
        host.querySelector('[data-choice-live]').textContent = input.closest('label').textContent.trim();
      });
    }
  }
  if (state.layer !== 'accents' || state.name !== 'short') render();
  const paper = host.querySelector('[data-print-hebrew]');
  if (paper) { paper.closest('[hidden]')?.removeAttribute('hidden'); paper.addEventListener('change', () => document.documentElement.toggleAttribute('data-print-hebrew', paper.checked)); }
}
