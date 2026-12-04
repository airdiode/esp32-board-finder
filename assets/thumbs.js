const cards = Array.from(document.querySelectorAll('.card[data-id]'));
let scheduled = false;
function reveal() {
  scheduled = false;
  for (const c of cards) {
    if (c.classList.contains('in-view')) continue;
    const r = c.getBoundingClientRect();
    if (r.top < window.innerHeight + 360 && r.bottom > -360) c.classList.add('in-view');
  }
}
function schedule() {
  if (scheduled) return;
  scheduled = true;
  requestAnimationFrame(reveal);
}
if (cards.length) {
  reveal();
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule, { passive: true });
}
