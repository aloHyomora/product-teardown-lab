'use strict';

const byId = id => document.getElementById(id);
const records = JSON.parse(byId('records').textContent);
const fmt = n => Number(n).toLocaleString('ko-KR', {maximumFractionDigits: 2});
const safe = value => String(value).replace(/[&<>"']/g, ch =>
  ({'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[ch]));
const timeLink = (label, url) => '<a class="video" target="_blank" rel="noopener noreferrer" href="' +
  safe(url) + '">' + safe(label) + ' ↗</a>';

function gameShot(file, label, details) {
  return '<button class="magnify" type="button" aria-label="확대 · ' + safe(label) +
    '"><img src="images/' + encodeURIComponent(file) + '" alt="' + safe(label) +
    '"></button><figcaption>' + details + '</figcaption>';
}

const lightbox = byId('lightbox');
const pan = lightbox.querySelector('.pan');
document.addEventListener('click', event => {
  const btn = event.target.closest('.magnify');
  if (!btn) return;
  const source = btn.querySelector('img');
  const image = source.cloneNode();
  image.loading = 'eager';
  const full = document.createElement('button');
  full.type = 'button';
  full.className = 'full';
  full.setAttribute('aria-label', '원본 크기 전환');
  full.setAttribute('aria-pressed', 'false');
  full.append(image);
  full.onclick = () => {
    const large = pan.classList.toggle('large');
    full.setAttribute('aria-pressed', String(large));
    pan.scrollLeft = large ? (pan.scrollWidth - pan.clientWidth) / 2 : 0;
    pan.scrollTop = large ? (pan.scrollHeight - pan.clientHeight) / 2 : 0;
  };
  pan.classList.remove('large');
  pan.replaceChildren(full);
  const caption = btn.closest('figure').querySelector('figcaption');
  lightbox.querySelector('figcaption').textContent = (caption?.textContent || source.alt) +
    ' · 한 번 더 누르면 원본 크기와 화면 맞춤을 전환합니다.';
  lightbox.showModal();
});
lightbox.addEventListener('click', event => {
  if (event.target === lightbox) lightbox.close();
});
lightbox.addEventListener('close', () => pan.replaceChildren());
