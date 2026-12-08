// Счётчик посещений: заход, открытые здания, фильтры, показ работы, время на сайте.
// Без cookies и localStorage: номер визита живёт только в памяти вкладки.
// Шлёт только с боевого домена и не в режиме съёмки; для проверки локально — ?stats-test.

const params = new URLSearchParams(location.search);
const enabled = (location.hostname === 'llm.nagiyev.com' || params.has('stats-test'))
  && !params.has('shoot') && !navigator.webdriver;
const visit = Math.random().toString(36).slice(2, 10);
const started = performance.now();
const sent = new Set();
let active = 0, shownAt = document.visibilityState === 'visible' ? started : null;

const seconds = () => Math.round((active + (shownAt === null ? 0 : performance.now() - shownAt)) / 1000);

function send(e, d, extra = {}) {
  if (!enabled) return;
  const body = JSON.stringify({ v: visit, e, d, t: seconds(), ...extra });
  try {
    if (!navigator.sendBeacon?.('hit.php', body)) fetch('hit.php', { method: 'POST', body, keepalive: true }).catch(() => {});
  } catch { /* счётчик не должен ломать сайт */ }
}

// Событие один раз за визит: повторные клики по тому же фильтру не считаем.
export function track(e, d) {
  const key = `${e}:${d ?? ''}`;
  if (sent.has(key)) return;
  sent.add(key);
  send(e, d);
}

let searchTimer = null;
export function trackSearch(text) {
  clearTimeout(searchTimer);
  if (text.length < 2) return;
  searchTimer = setTimeout(() => track('search', text.toLowerCase().slice(0, 40)), 1500);
}

export function trackView() {
  let ref = null;
  try {
    const r = document.referrer && new URL(document.referrer);
    if (r && r.hostname !== location.hostname) ref = r.hostname + r.pathname;
  } catch { /* битый referrer */ }
  const pwa = matchMedia('(display-mode: standalone)').matches || navigator.standalone === true;
  send('view', params.get('utm_source') || null, {
    ref, pwa,
    lang: navigator.language,
    tz: Intl.DateTimeFormat().resolvedOptions().timeZone,
    scr: `${screen.width}x${screen.height}`,
  });
}

// Время на сайте считаем только пока вкладка видна; уход — при скрытии вкладки.
// pagehide — на случай, когда вкладка закрывается, не успев стать скрытой.
let left = false;
function leave() {
  if (shownAt !== null) { active += performance.now() - shownAt; shownAt = null; }
  if (!left) { left = true; send('leave'); }
}
document.addEventListener('visibilitychange', () => {
  if (document.visibilityState === 'hidden') leave();
  else { shownAt = performance.now(); left = false; }
});
addEventListener('pagehide', leave);

addEventListener('appinstalled', () => track('install'));
