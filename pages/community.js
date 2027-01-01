'use strict';
const byId = id => document.getElementById(id);
const list = byId('cases');
const items = Array.from(list.children, el => ({
  el, ...el.dataset, game: el.querySelector('.voice-name').textContent.replace(' ↗',''),
  text: el.textContent.toLowerCase()
}));
const form = byId('controls');

const compare = new Intl.Collator('ko', {numeric:true}).compare;
for (const key of ['game','topic','type','tone']) {
  const choices = new Map(items.map(x => [key === 'game' ? x.slug : x[key], x[key]]));
  for (const [v, name] of [...choices].sort((a,b)=>compare(a[1],b[1]))) {
    byId(key).add(new Option(name,v));
  }
}
function render() {
  const q = new URLSearchParams();
  for (const input of form.querySelectorAll('select,input')) {
    if (input.value && !(input.id === 'order' && input.value === 'recent')) q.set(input.id,input.value);
  }
  const words = byId('query').value.trim().toLowerCase().split(/\s+/);
  const order = byId('order').value;
  const start = {week:'2026-12-27',month:'2026-12-04',older:'2026-12-04'}[q.get('period')];
  const matches = items.filter(item => {
    const period = !start || (item.date && (q.get('period') === 'older' ? item.date < start : item.date >= start));
    const ok = period && (!q.has('game') || q.get('game') === item.slug)
      && ['topic','type','tone'].every(k=>!q.has(k) || q.get(k) === item[k])
      && words.every(w=>item.text.includes(w));
    item.el.hidden = !ok;
    return ok;
  });
  matches.sort((a,b)=>(order === 'recent' ? 0 : compare(a[order],b[order])) || b.date.localeCompare(a.date));
  for (const item of matches) list.append(item.el);
  byId('count').textContent = matches.length
    ? '게임 '+new Set(matches.map(x=>x.slug)).size+'개 · 사례 '+matches.length+'건'
    : '일치하는 사례가 없습니다. 검색 조건을 줄여 보세요.';
  return q.toString();
}
function update() {
  const q = render();
  history.replaceState(null,'',location.pathname+(q ? '?'+q : ''));
}
form.addEventListener('input',update);
form.addEventListener('submit',e=>e.preventDefault());
form.addEventListener('reset',()=>queueMicrotask(update));
function restore() {
  const params = new URLSearchParams(location.search);
  for (const input of form.querySelectorAll('select,input')) {
    input.value = params.get(input.id) || '';
    if (input.selectedIndex === -1) input.selectedIndex = 0;
  }
  render();
  const target = byId(location.hash.slice(1));
  if (target && target.classList.contains('voice')) target.scrollIntoView({block:'center'});
}
document.querySelector('.signals').addEventListener('click',e=>{
  const link = e.target.closest('a');
  if (link) {
    e.preventDefault();
    history.pushState(null,'',location.pathname+link.hash);
    restore();
  }
});
window.addEventListener('popstate',restore);
restore();
