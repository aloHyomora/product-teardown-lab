'use strict';
const $ = id => document.getElementById(id);
const db = JSON.parse($('records').textContent);
const source = $('source'), query = $('query'), size = 25;
const all = [];
const element = (name, text) => {
  const el = document.createElement(name);
  if (text !== undefined) el.textContent = text;
  return el;
};
source.add(new Option('전체 자료', 'all'));
for (const [key, t] of Object.entries(db)) {
  source.add(new Option(t.label + ' (' + t.rows.length + ')', key));
  t.rows.forEach((row, i) => all.push({key, i, row, text:(t.label+' '+row.join(' ')).toLowerCase()}));
}
let sort = -1, dir = 1, page = 0;
const collator = new Intl.Collator('ko',{numeric:true});
function link(href, label) {
  const a = element('a', label);
  a.href = href;
  if (/^https?:/.test(href)) {
    a.rel = 'noreferrer noopener';
    a.target = '_blank';
  }
  return a;
}
function field(value) {
  const td = element('td');
  if (/^(?:report|integrated|followup|final)\.html(?:#[^\s]*)?$/.test(value)) td.append(link(value,'본문 보기'));
  else if (/^(?:\.\.\/)?images\/sve-[\w-]+\.(?:jpg|png)$/.test(value)) {
    const url = value.replace(/^images\//, '../images/');
    const a = link(url,'');
    const img = element('img');
    img.alt = '원본 보기 · '+value.split('/').pop();
    img.src = url;
    img.loading = 'lazy';
    a.append(img);
    td.append(a);
  } else if (/^https?:\/\/\S+(?:\s+https?:\/\/\S+)*$/.test(value)) {
    for (const url of value.split(/\s+/)) {
      try {
        const u = new URL(url);
        const time = u.searchParams.get('t');
        td.append(link(url,u.hostname.replace(/^www\./,'')+(time?' · '+time:'')),' ');
      } catch {td.append(url);}
    }
  } else td.textContent = value || '—';
  return td;
}
function render() {
  const key = source.value;
  const combined = key === 'all';
  const words = query.value.toLowerCase().trim().split(/\s+/);
  const list = all.filter(x => (combined || x.key === key) && words.every(w=>x.text.includes(w)));
  const headers = combined ? ['자료','행','내용'] : db[key].headers;
  if (sort >= 0) {
    const value = x => combined ? [db[x.key].label,x.i+1,x.text][sort] : x.row[sort];
    list.sort((a,b)=>dir*collator.compare(value(a),value(b)));
  }
  const pages = Math.max(1, Math.ceil(list.length / size));
  page = Math.max(0, Math.min(page,pages-1));
  const tr = element('tr');
  headers.forEach((name,i)=>{
    const th = element('th');
    th.scope='col';
    const btn = element('button',name+(i===sort?(dir===1?' ↑':' ↓'):' ↕'));
    if (i===sort) th.setAttribute('aria-sort', dir===1?'ascending':'descending');
    btn.onclick = () => {
      dir = i===sort?-dir:1;
      sort=i;
      page=0;
      render();
      $('head').querySelectorAll('button')[i].focus();
    };
    th.append(btn);
    tr.append(th);
  });
  $('head').replaceChildren(tr);
  $('rows').replaceChildren();
  $('rows').closest('table').classList.toggle('combined',combined);
  for (const x of list.slice(page*size, (page+1)*size)) {
    const row = element('tr');
    if (combined) {
      const td = element('td');
      td.append(link('#'+x.key+'?row='+(x.i+1),db[x.key].label+' →'));
      row.append(td,field(String(x.i+1)));
      const info = element('td');
      x.row.forEach((v,j)=>{
        if (!v) return;
        const part=element('span');
        part.append(element('b',db[x.key].headers[j]+' '),...field(v).childNodes);
        info.append(part,' ');
      });
      row.append(info);
    } else {
      row.id='row-'+(x.i+1);
      row.append(...x.row.map(field));
    }
    $('rows').append(row);
  }
  const grid=$('rows').closest('.grid');
  grid.scrollTop=0;
  if (!list.length) {
    const td=element('td','일치하는 행이 없습니다. 검색어를 줄이거나 전체 자료를 선택하세요.');
    td.colSpan=headers.length;
    const empty=element('tr');
    empty.append(td);
    $('rows').append(empty);
  }
  $('total').textContent=(combined?'전체 자료':db[key].label)+' · '+list.length.toLocaleString('ko')+'행';
  $('sourceLink').replaceChildren();
  if (!combined) $('sourceLink').append(link('#all?q='+encodeURIComponent(query.value),'전체에서 찾기'));
  $('page').textContent=(page+1)+' / '+pages;
  $('next').disabled=page+1>=pages;
  $('back').disabled=!page;
}
function route() {
  const [key, raw] = location.hash.slice(1).split('?');
  source.value = Object.hasOwn(db,key)?key:key==='all'?'all':Object.keys(db)[0];
  const params = new URLSearchParams(raw);
  query.value=params.get('q')||'';
  const row = Number(params.get('row'));
  page = Number.isSafeInteger(row) && row>0 ? Math.floor((row-1)/size) : 0;
  sort=-1;
  render();
  const match=$('row-'+row);
  if (match) {
    match.classList.add('matched');
    match.scrollIntoView({block:'center'});
  }
}
function search() {
  page=0;
  history.replaceState(null,'','#'+source.value+(query.value?'?q='+encodeURIComponent(query.value):''));
  render();
}
source.onchange=()=>{sort=-1;search();};
query.oninput=search;
$('reset').onclick=()=>{query.value='';sort=-1;search();query.focus();};
$('back').onclick=()=>{page--;render();};
$('next').onclick=()=>{page++;render();};
window.addEventListener('hashchange',route);
route();
