'use strict';
const byId = id => document.getElementById(id);
const list = byId('cases');
const items = Array.from(list.children, el => ({
  el, ...el.dataset, game: el.querySelector('.voice-name').textContent.replace(' ↗',''),
  text: el.textContent.toLowerCase()
}));
const form = byId('controls');

const compare = new Intl.Collator('ko', {numeric:true}).compare;
function populate() {
  const pool = items.filter(x => Boolean(x.source) === !byId('pool').value);
  for (const key of ['game','topic','type','tone']) {
    const field = byId(key);
    const previous = field.value;
    field.length = 1;
    const choices = new Map(pool.map(x => [key === 'game' ? x.slug : x[key], x[key]]));
    for (const [v, name] of [...choices].sort((a,b)=>compare(a[1],b[1]))) {
      field.add(new Option(name,v));
    }
    if (choices.has(previous)) field.value = previous;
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
    const ok = Boolean(item.source) === !q.has('pool') && period && (!q.has('game') || q.get('game') === item.slug)
      && ['topic','type','tone'].every(k=>!q.has(k) || q.get(k) === item[k])
      && words.every(w=>item.text.includes(w));
    item.el.hidden = !ok;
    return ok;
  });
  matches.sort((a,b)=>(order === 'recent' ? 0 : compare(a[order],b[order])) || b.date.localeCompare(a.date));
  for (const item of matches) list.append(item.el);
  byId('count').textContent = matches.length
    ? '게임 '+new Set(matches.map(x=>x.slug)).size+'개 · '+(q.has('pool') ? '기존 사례 '+matches.length+'건'
      : '개별 발언 '+matches.length+'건 · 출처 '+new Set(matches.map(x=>x.source)).size+'개')
    : '일치하는 사례가 없습니다. 검색 조건을 줄여 보세요.';
  return q.toString();
}
function update() {
  const q = render();
  history.replaceState(null,'',location.pathname+(q ? '?'+q : ''));
}
form.addEventListener('input',e=>{
  if (e.target.id === 'pool') populate();
  update();
});
form.addEventListener('submit',e=>e.preventDefault());
form.addEventListener('reset',e=>{
  // Native reset may still be pending when a microtask runs.
  e.preventDefault();
  for (const field of form.querySelectorAll('select')) field.selectedIndex = 0;
  byId('query').value = '';
  populate();
  update();
});
function restore() {
  const target = byId(location.hash.slice(1));
  const isVoice = target?.classList.contains('voice');
  const params = new URLSearchParams(isVoice ? '' : location.search);
  if (isVoice && !target.dataset.source) params.set('pool','legacy');
  byId('pool').value = params.get('pool') === 'legacy' ? 'legacy' : '';
  populate();
  for (const input of form.querySelectorAll('select,input')) {
    input.value = params.get(input.id) || '';
    if (input.selectedIndex === -1) input.selectedIndex = 0;
  }
  render();
  if (isVoice) target.scrollIntoView({block:'center'});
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
