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
