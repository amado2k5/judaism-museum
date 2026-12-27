// The week at the head of the pages about time: the dates of this week in the Hebrew calendar, and today. Nothing leaves the device.
export function init(host) {
  const now = new Date();
  const start = new Date(now.getFullYear(), now.getMonth(), now.getDate() - now.getDay(), 12);
  const short = new Intl.DateTimeFormat('en-u-ca-hebrew', { day: 'numeric', month: 'short' });
  const full = new Intl.DateTimeFormat('en-u-ca-hebrew', { day: 'numeric', month: 'long', year: 'numeric' });
  if (short.resolvedOptions().calendar !== 'hebrew') return; // the names of the days stay; no date is shown
  for (const li of host.querySelectorAll('[data-day]')) {
    const i = Number(li.dataset.day), d = new Date(start);
    d.setDate(start.getDate() + i);
    li.querySelector('[data-d]').textContent = short.format(d);
    if (i === now.getDay()) li.setAttribute('aria-current', 'date');
  }
  const note = host.querySelector('[data-weeknote]');
  note.textContent = `Today, by the clock of this device: ${full.format(now)}. Your browser computes it and changes the date at midnight; the Jewish day begins in the evening.`;
  note.hidden = false;
}
