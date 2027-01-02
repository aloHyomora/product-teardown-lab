'use strict';
const rail = document.querySelector('.rail details');
if (matchMedia('(max-width: 840px)').matches) rail.open = false;
for (const img of document.querySelectorAll('.prose img')) {
  function fallback() {
    const a = document.createElement('a');
    a.href = img.src;
    a.textContent = (img.alt || '외부 이미지') + ' · 원본 열기 ↗';
    a.rel = 'noreferrer';
    a.target = '_blank';
    img.replaceWith(a);
  }
  if (img.complete && !img.naturalWidth) fallback();
  else img.addEventListener('error',fallback,{once:true});
}

// Mark the heading being read and keep it visible in the table of contents.
const shelf = document.querySelector('.rail');
const links = [...rail.querySelectorAll('a[href^="#"]')];
const spots = links.map(a => document.getElementById(decodeURIComponent(a.hash.slice(1))));
let here;
function follow() {
  const end = document.documentElement.scrollHeight - innerHeight;
  let i = spots.reduce((last, el, n) => el && el.getBoundingClientRect().top <= 140 ? n : last, 0);
  if (end > 0 && scrollY >= end - 4) i = links.length - 1;
  if (links[i] === here || !links[i]) return;
  here?.removeAttribute('aria-current');
  here = links[i];
  here.setAttribute('aria-current', 'location');
  const box = here.getBoundingClientRect(), frame = shelf.getBoundingClientRect();
  if (rail.open && shelf.scrollHeight > shelf.clientHeight && (box.top < frame.top + 40 || box.bottom > frame.bottom - 40)) {
    shelf.scrollTop += box.top - frame.top - shelf.clientHeight / 2;
  }
}
let waiting = false;
addEventListener('scroll', () => {
  if (waiting) return;
  waiting = true;
  requestAnimationFrame(() => { waiting = false; follow(); });
}, {passive: true});
addEventListener('resize', follow);
follow();
if (matchMedia('(max-width: 840px)').matches) {
  rail.addEventListener('click', e => { if (e.target.closest('a')) rail.open = false; });
}

// Any picture in the text opens full screen. Another press switches to its original size.
const zoom = document.createElement('dialog');
zoom.className = 'zoom';
zoom.setAttribute('aria-label', '이미지 크게 보기');
zoom.innerHTML = '<button type="button">닫기 ×</button><div><img alt=""></div><p></p>';
document.body.append(zoom);
const [stage, big, words] = ['div', 'img', 'p'].map(s => zoom.querySelector(s));
function enlarge(img) {
  big.src = img.currentSrc || img.src;
  big.alt = img.alt;
  words.textContent = img.closest('figure')?.querySelector('figcaption')?.textContent || img.alt;
  stage.classList.remove('large');
  zoom.showModal();
}
document.querySelector('.prose').addEventListener('click', e => {
  if (e.target.matches('img') && !e.target.closest('a')) enlarge(e.target);
});
for (const img of document.querySelectorAll('.prose img')) {
  img.tabIndex = 0;
  img.addEventListener('keydown', e => { if (e.key === 'Enter') enlarge(img); });
}
big.addEventListener('click', () => stage.classList.toggle('large'));
zoom.querySelector('button').addEventListener('click', () => zoom.close());
zoom.addEventListener('click', e => { if (e.target === zoom || e.target === stage) zoom.close(); });
