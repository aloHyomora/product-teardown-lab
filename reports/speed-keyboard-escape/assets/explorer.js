'use strict';

const select = byId('dataset');
const filter = byId('query');
const statusSelect = byId('state');
const order = byId('order');
const direction = byId('direction');
const resultList = byId('rows');
const detail = byId('detail');
const step = 20;
const collate = new Intl.Collator('ko', {numeric: true, sensitivity:'base'});
const names = Object.keys(records);
const hasTable = name => Object.hasOwn(records, name);
const index = new Map();
const cache = new WeakMap();
const mobile = matchMedia('(max-width: 1050px)');
let key, data, rows = [], pageNumber = 0, column = -1, desc = false, focusRow;
for (const name of names) {
  for (const row of records[name].rows) {
    if (!index.has(row[0])) index.set(row[0], name);
  }
}
const normalized = v => v.toLowerCase().replace(/\s+/g, ' ').trim();
function match(row, text) {
  if (!text) return true;
  if (!cache.has(row)) cache.set(row, normalized(row.join(' ')));
  return cache.get(row).includes(text);
}
const evidence = ['공식 자료','영상 관찰','외부 통계','계산','분석 가설','미확인','사용자 반응','공개 댓글','열람 응답 확인','별도 확인'];
function states(row) {
  const label = data.states.map(i => row[i]).join(' ');
  const matched = evidence.filter(tag => label.includes(tag));
  return matched.length ? matched : [label || '상태 공란'];
}
function option(value, label) {
  return '<option value="' + safe(value) + '">' + safe(label) + '</option>';
}
function link(name, id = '', label = id) {
  return '<a class="evidence" href="#' + name + (id ? '/' + encodeURIComponent(id) : '') + '">' + safe(label) + '</a>';
}
function reportHash(row) {
  if (key === 'questions' || key === 'screens') return row[0];
  if (key === 'timeline') return 'sequence';
  return data.section[0];
}
function cell(value, label, row) {
  if (!value) return '<span class="na">—</span>';
  if (value.startsWith('https://')) {
    const url = new URL(value);
    const title = url.hostname.replace(/^www\./, '') + (url.searchParams.has('t') ? ' · ' + url.searchParams.get('t') : '');
    return '<a class="source" href="' + safe(value) + '" target="_blank" rel="noopener noreferrer" title="' +
      safe(value) + '">' + safe(title) + ' ↗</a>';
  }
  if (label === '연결 자료' && hasTable(value)) return link(value, '', records[value].title);
  if (label === '근거 ID') {
    const source = row[data.headers.indexOf('연결 자료')];
    if (hasTable(source)) return link(source, value);
  }
  if (label === '영상') {
    const found = records.videos.rows.find(r => r[1] === value);
    if (found && key !== 'videos') return link('videos', found[0], value);
  }
  if (label.includes('ID') || label.includes('근거') || label.includes('식별자')) {
    return safe(value).replace(/\b[A-Z][A-Za-z0-9-]*\d[A-Z0-9]*\b/g, id =>
      index.has(id) && id !== row[0] ? link(index.get(id), id) : id);
  }
  return safe(value);
}
function showDetail(row, intentional = false) {
  focusRow = row;
  if (!row) {
    detail.innerHTML = '<p>표에서 행을 고르면 출처와 전체 열이 여기에 표시됩니다.</p>';
    return;
  }
  let card = '<div class="detail-head"><b>' + safe(row[0]) + '</b><nav>' +
    '<a href="report.html#' + reportHash(row) + '">본문 ↗</a><a class="backlist" href="#list">표로 ↑</a>' +
    '<button type="button" id="copy">링크 복사</button></nav></div>';
  card += '<div class="detail-body"><div class="chips">' +
    states(row).map(s => '<span class="tag">' + safe(s) + '</span>').join('') + '</div>';
  if (key === 'screens' || key === 'timeline') {
    const isScene = key === 'screens';
    const filename = row[isScene ? 6 : 8];
    const source = row[isScene ? 8 : 13];
    const code = row[isScene ? 1 : 4] + ' ' + row[3];
    card += '<figure class="scene">' + gameShot(filename, row[isScene ? 5 : 7],
      '실제 화면 · ' + timeLink(code, source)) + '</figure>';
  }
  if (['peers', 'peer_rules', 'peer_sources'].includes(key)) {
    card += '<nav class="related">' + ['peers', 'peer_rules', 'peer_sources'].filter(n => n !== key)
      .map(n => link(n, row[0], records[n].title)).join(' · ') + '</nav>';
  } else if (key === 'timeline' || key === 'design_windows') {
    const other = key === 'timeline' ? 'design_windows' : 'timeline';
    card += '<nav class="related">' + link(other, (other === 'timeline' ? 'TL' : 'GW') + row[0].slice(2), records[other].title) + '</nav>';
  }
  const urls = [], fields = [];
  for (let i = 1; i < row.length; i++) {
    const h = data.headers[i];
    let label = safe(h);
    if (key === 'peer_history' || key === 'peer_samples') {
      const sourceId = h.match(/^K\d\d/)?.[0];
      const peer = records.peer_sources.rows.find(r => r[0] === sourceId);
      if (peer) label = link('peer_sources', peer[0], h + ' · ' + peer[1]);
    }
    const content = '<dt>' + label + '</dt><dd>' + cell(row[i], h, row) + '</dd>';
    (row[i].startsWith('https://') ? urls : fields).push(content);
  }
  card += '<dl>' + urls.join('') + fields.join('') + '</dl></div>';
  detail.innerHTML = card;
  detail.scrollTop = 0;
  byId('copy').onclick = async event => {
    const url = new URL(location.href);
    url.hash = key + '/' + row[0];
    const button = event.currentTarget;
    try {
      await navigator.clipboard.writeText(url.href);
      button.textContent = '복사됨';
    } catch {
      const field = document.createElement('input');
      field.readOnly = true;
      field.value = url.href;
      field.setAttribute('aria-label', '선택한 행의 주소');
      detail.querySelector('.detail-body').prepend(field);
      field.select();
    }
  };
  detail.querySelector('.backlist').onclick = event => {
    event.preventDefault();
    const target = resultList.querySelector('[aria-selected="true"]');
    target?.scrollIntoView({block:'center'});
    target?.querySelector('a')?.focus({preventScroll:true});
  };
  if (intentional) {
    if (mobile.matches) detail.scrollIntoView({block:'start'});
    else if (detail.getBoundingClientRect().top > innerHeight / 3) byId('group').scrollIntoView({block:'start'});
  }
}

function compareValues(a, b) {
  const x = a[column].trim();
  const y = b[column].trim();
  if (!x || !y) return +!x - +!y;
  const num = s => /^[-+−]?[\d,]+(?:\.\d+)?%?$/.test(s) ?
    Number(s.replace(/[,%]/g,'').replace('−','-')) : NaN;
  const v = num(x), w = num(y);
  const delta = Number.isFinite(v) && Number.isFinite(w) ? v-w : collate.compare(x,y);
  return desc ? -delta : delta;
}
function orderBy(i) {
  desc = i === column && !desc;
  column = i;
  refresh();
}

function switchPage(n) {
  pageNumber = n;
  draw();
  byId('result').scrollIntoView({block:'start'});
}
function draw(row = null, jump = false) {
  const count = rows.length;
  const pages = Math.max(1, Math.ceil(count / step));
  const start = pageNumber * step;
  const visible = rows.slice(start, start+step);
  const selected = row || visible[0];
  byId('result').textContent = fmt(count) + ' / ' + fmt(data.rows.length) + '행';
  byId('pages').textContent = (pageNumber + 1) + ' / ' + pages;
  byId('next').disabled = pageNumber >= pages-1;
  byId('prev').disabled = !pageNumber;
  byId('empty').hidden = count !== 0;
  order.value = column;
  direction.textContent = desc ? '내림차순' : '오름차순';
  direction.disabled = column < 0;
  const cols = [...data.cols];
  if (column > 0 && !cols.includes(column)) cols.splice(1, 0, column);
  byId('head').innerHTML = '<tr>' + cols.map(n => {
    const sort = column === n ? desc ? 'descending' : 'ascending' : 'none';
    return '<th scope="col" aria-sort="' + sort + '"><button type="button" data-index="' + n +
      '">' + safe(data.headers[n]) + (column !== n ? ' ↕' : desc ? ' ↓' : ' ↑') + '</button></th>';
  }).join('') + '</tr>';
  resultList.innerHTML = visible.map((r, i) => '<tr data-n="' + (start+i) + '" aria-selected="' +
    (r === selected) + '"><th scope="row">' + link(key, r[0]) + '</th>' +
    cols.slice(1).map(n => '<td><div>' + cell(r[n], data.headers[n], r) + '</div></td>').join('') +
    '</tr>').join('');
  const pane = resultList.closest('.table');
  const tr = resultList.querySelector('[aria-selected="true"]');
  if (!jump || !tr) pane.scrollTop = 0;
  else {
    const offset = tr.getBoundingClientRect().top - pane.getBoundingClientRect().top;
    if (offset < byId('head').clientHeight || offset + tr.clientHeight > pane.clientHeight) {
      pane.scrollTop += offset - pane.clientHeight / 2 + tr.clientHeight / 2;
    }
  }
  showDetail(selected, jump);
}
function refresh(uid = '') {
  const text = normalized(filter.value);
  const status = statusSelect.value;
  rows = data.rows.filter(r => match(r, text) && (!status || states(r).includes(status)));
  if (column !== -1) rows.sort(compareValues);
  let ix = uid ? rows.findIndex(r => r[0] === uid) : 0;
  if (ix < 0) {
    if (text || status) {
      filter.value = statusSelect.value = '';
      return refresh(uid);
    }
    ix = 0;
  }
  pageNumber = Math.floor(ix / step);
  draw(rows[ix], !!uid);
}
function clearCriteria() {
  filter.value = statusSelect.value = '';
  column = -1;
  desc = false;
}
function route() {
  const [name, uid] = location.hash.slice(1).split('/');
  if (name === 'top' && data) return;
  const next = hasTable(name) ? name : 'refresh';
  if (key !== next || !uid) {
    key = select.value = next;
    data = records[key];
    clearCriteria();
    byId('title').textContent = data.title;
    byId('group').textContent = data.group + ' / ' + key;
    byId('note').textContent = data.note + ' · 행을 선택하면 전체 열과 근거를 볼 수 있습니다.';
    byId('chapter').href = 'report.html#' + data.section[0];
    byId('chapter').title = data.section[1];
    byId('csv').href = 'data/' + key + '.csv';
    order.innerHTML = option(-1, '원본 순서') + data.headers.map((h,i) => option(i,h)).join('');
    const tags = new Set(data.rows.flatMap(states));
    statusSelect.innerHTML = option('', '모든 상태') + [...tags].map(s => option(s,s)).join('');
    resultList.closest('.table').scrollLeft = 0;
    document.querySelectorAll('.shortcuts a').forEach(a => {
      if (a.hash === '#' + key) a.setAttribute('aria-current', 'page');
      else a.removeAttribute('aria-current');
    });
  }
  if (uid && focusRow?.[0] === uid && rows.includes(focusRow) && data.rows.includes(focusRow)) {
    showDetail(focusRow, true);
  } else refresh(uid);
}


function returnToTable() {
  if (location.hash !== '#' + key) history.replaceState(null, '', '#' + key);
}
function applyFilters() {
  returnToTable();
  refresh();
}
select.onchange = () => { location.hash = select.value; };
filter.oninput = applyFilters;
statusSelect.onchange = applyFilters;
byId('clear').onclick = () => {
  clearCriteria();
  byId('all').value = '';
  searchAll();
  applyFilters();
};
byId('head').onclick = event => {
  const btn = event.target.closest('button');
  if (btn) { returnToTable(); orderBy(Number(btn.dataset.index)); }
};
order.onchange = () => { returnToTable(); orderBy(Number(order.value)); };
direction.onclick = () => { returnToTable(); orderBy(column); };
byId('next').onclick = () => { returnToTable(); switchPage(pageNumber+1); };
byId('prev').onclick = () => { returnToTable(); switchPage(pageNumber-1); };
resultList.onclick = event => {
  const tr = event.target.closest('tr');
  if (!tr) return;
  const a = event.target.closest('a');
  if (a && !a.closest('th')) return;
  if (event.ctrlKey || event.metaKey || event.shiftKey) return;
  event.preventDefault();
  const id = rows[Number(tr.dataset.n)][0];
  const hash = '#' + key + '/' + id;
  if (location.hash === hash) route();
  else location.hash = hash;
};
byId('return').onclick = event => { event.preventDefault(); window.scrollTo(0,0); };

function searchAll() {
  const text = normalized(byId('all').value);
  const matches = byId('matches');
  matches.replaceChildren();
  let n = 0;
  if (text) {
    for (const name of names) {
      const a = records[name];
      const hits = a.rows.filter(r => match(r, text)).length;
      if (!hits) continue;
      n += hits;
      const button = document.createElement('button');
      button.type = 'button';
      button.textContent = a.title + ' · ' + fmt(hits);
      button.onclick = () => {
        history.pushState(null, '', '#' + name);
        route();
        filter.value = byId('all').value;
        document.querySelector('.all-search').open = false;
        refresh();
        select.scrollIntoView({block:'center'});
      };
      matches.append(button);
    }
  }
  byId('total').textContent = text ? '전체 ' + fmt(n) + '행' : '';
}
let timer;
byId('all').oninput = () => {
  clearTimeout(timer);
  timer = setTimeout(searchAll, 120);
};
window.addEventListener('hashchange', route);
route();
