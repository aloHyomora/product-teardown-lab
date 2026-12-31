'use strict';

document.querySelectorAll('[data-interactive]').forEach(el => { el.hidden = false; });

const contents = byId('nav');
const menuButton = byId('menu');
const mobileNav = matchMedia('(max-width: 960px)');
function showMenu(open) {
  menuButton.setAttribute('aria-expanded', String(open));
  contents.classList.toggle('open', open);
  if (open) contents.querySelector('[aria-current]')?.focus({preventScroll:true});
}
menuButton.onclick = () => showMenu(!contents.classList.contains('open'));
document.addEventListener('click', event => {
  if (event.target !== menuButton && (!contents.contains(event.target) || event.target.closest('a'))) showMenu(false);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && contents.classList.contains('open')) {
    showMenu(false);
    menuButton.focus();
  }
});

const toc = [...contents.querySelectorAll('a')];
const chapters = toc.map(a => byId(a.hash.slice(1)));
let currentLink;
let queued = false;
function markReading() {
  queued = false;
  const end = document.documentElement.scrollHeight - innerHeight;
  byId('progress').style.transform = 'scaleX(' + Math.min(1, Math.max(0, scrollY / end)) + ')';
  const ix = scrollY >= end - 4 ? chapters.length - 1 :
    chapters.reduce((acc, chapter, i) => chapter.getBoundingClientRect().top <= 140 ? i : acc, 0);
  if (toc[ix] === currentLink) return;
  currentLink?.removeAttribute('aria-current');
  currentLink = toc[ix];
  currentLink.setAttribute('aria-current', 'location');
  const y = currentLink.offsetTop - contents.scrollTop;
  if (!mobileNav.matches && (y < 48 || y > contents.clientHeight - 55)) {
    contents.scrollTop = currentLink.offsetTop - contents.clientHeight / 2;
  }
}
window.addEventListener('scroll', () => {
  if (!queued) requestAnimationFrame(markReading);
  queued = true;
}, {passive: true});

const questions = [...document.querySelectorAll('details.qa')];
const qFilter = byId('find-question');
const toggle = byId('toggle');
function filterQuestions() {
  const find = qFilter.value.trim().toLowerCase();
  questions.forEach(q => { q.hidden = !q.textContent.toLowerCase().includes(find); });
  const visible = questions.filter(q => !q.hidden);
  byId('q-count').textContent = visible.length + ' / ' + questions.length;
  toggle.disabled = !visible.length;
  toggle.textContent = visible.every(q => q.open) ? '모두 닫기' : '모두 열기';
}
qFilter.oninput = filterQuestions;
toggle.onclick = () => {
  const expand = toggle.textContent === '모두 열기';
  questions.filter(q => !q.hidden).forEach(q => { q.open = expand; });
  filterQuestions();
};
questions.forEach(q => q.addEventListener('toggle', filterQuestions));
filterQuestions();

function visitAnchor() {
  const node = byId(location.hash.slice(1));
  if (!node) return;
  if (node.matches('details.qa')) {
    qFilter.value = '';
    node.open = true;
    filterQuestions();
  }
  node.scrollIntoView({block: 'start'});
}
window.addEventListener('hashchange', visitAnchor);

// Draw both time series with the same zero and time axis. Cap is a display setting only.
function lineChart(el, series, limit, ticks, labelY, selected = -1, step = false) {
  const w = Math.max(240, el.clientWidth);
  const l = 39, r = w - 24, top = 14, bottom = 190;
  const x = i => l + (r - l) * i / (series[0].length - 1);
  const y = n => bottom - (bottom - top) * n / limit;
  const point = (i, n) => x(i).toFixed(2) + ',' + y(n).toFixed(2);
  const clip = 'clip-' + el.id;
  const svg = ['<svg viewBox="0 0 ' + w + ' 222" width="100%" height="222">',
    '<clipPath id="' + clip + '"><rect x="' + l + '" y="' + (top - 1) +
    '" width="' + (r - l) + '" height="' + (bottom - top + 2) + '"/></clipPath>'];
  for (let i = 0; i <= 4; i++) {
    const v = i * limit / 4;
    svg.push('<path d="M' + l + ' ' + y(v) + 'H' + r + '" class="rule"/>',
      '<text x="' + (l - 7) + '" y="' + (y(v) + 4) + '" text-anchor="end">' + labelY(v) + '</text>');
  }
  ticks.forEach(([i, label]) => {
    svg.push('<text x="' + x(i) + '" y="213" text-anchor="middle">' + label + '</text>');
  });
  for (let k = 1; k >= 0; k--) {
    const d = series[k].map((v, i) => i && step ? 'H' + x(i).toFixed(2) + 'V' + y(v).toFixed(2) :
      (i ? 'L' : 'M') + point(i, v)).join('');
    svg.push('<path class="series' + k + '" clip-path="url(#' + clip + ')" d="' + d + '"/>');
  }
  if (selected >= 0) {
    svg.push('<path class="marker" d="M' + x(selected) + ' ' + top + 'V' + bottom + '"/>');
    series.forEach((s, k) => {
      if (s[selected] <= limit) svg.push('<circle class="dot' + k + '" cx="' + x(selected) +
        '" cy="' + y(s[selected]) + '" r="4"/>');
    });
  }
  el.innerHTML = svg.join('') + '</svg>';
}

const hour = byId('hour');
const dataset = byId('window');
const view = byId('hour-chart');
const zoomY = byId('zoom-y');
function updateHour() {
  const series = records[dataset.value];
  const n = Number(hour.value);
  const row = series[n];
  const ticks = (view.clientWidth > 520 ? [0,120,240,360,480,600,719] : [0,240,480,719])
    .map(i => [i, series[i][1].slice(0, 5).replace('-', '/')]);
  lineChart(view, [series.map(r => r[2]), series.map(r => r[3])],
    zoomY.checked ? 50000 : 300000, ticks, v => v ? v/10000 + '만' : '0', n);
  byId('date').textContent = '2026-' + row[1] + ' KST';
  hour.setAttribute('aria-valuetext', byId('date').textContent);
  byId('reading').innerHTML = '<span>Bloxdex <b>' + fmt(row[2]) + '명</b></span><span>Rolimon’s <b>' +
    fmt(row[3]) + '명</b></span>';
  byId('hour-link').href = 'explorer.html#' + dataset.value + '/' + row[0];
}
function peakHour() {
  const series = records[dataset.value];
  hour.value = series.reduce((best, r, i) => r[2] > series[best][2] ? i : best, 0);
  zoomY.checked = false;
  updateHour();
}
dataset.onchange = peakHour;
byId('peak').onclick = peakHour;
byId('latest').onclick = () => { hour.value = hour.max; updateHour(); };
zoomY.onchange = updateHour;
hour.oninput = updateHour;
function pointToHour(event) {
  const t = (event.clientX - view.getBoundingClientRect().left - 39) / (view.clientWidth - 63);
  const i = Math.min(719, Math.max(0, Math.round(t * 719)));
  if (Number(hour.value) !== i) { hour.value = i; updateHour(); }
}
view.onpointermove = event => { if (event.pointerType === 'mouse' || event.buttons) pointToHour(event); };
view.onclick = pointToHour;
peakHour();

function buttons(id, labels, action) {
  const group = byId(id);
  labels.forEach((label, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.textContent = label;
    b.onclick = () => action(i);
    group.append(b);
  });
}
function highlight(id, index) {
  [...byId(id).children].forEach((el, n) => el.setAttribute('aria-pressed', String(index === n)));
}
let sceneIndex = 0;
const timeline = records.timeline;
function showScene(i) {
  const row = timeline[i];
  if (!row) return;
  sceneIndex = i;
  highlight('steps', i);
  byId('still').innerHTML = gameShot(row[8], row[2], '실제 화면 · Ktarus Roblox ' +
    timeLink(row[4] + ' ' + row[3], row[13]) + ' · ' + safe(row[7]));
  byId('clock').textContent = (i + 1) + ' / 11 · ' + row[1];
  byId('back').disabled = !i;
  byId('forward').disabled = i === timeline.length - 1;
  byId('observation').innerHTML = '<b>' + safe(row[2]) + '</b> · 경과 ' + fmt(row[6]) +
    '초 <a href="explorer.html#design_windows/' + row[9] + '">입력과 다음 목표 ↗</a>' +
    '<p>감정 가설 · ' + safe(row[10]) + '<br>이탈 가설 · ' + safe(row[11]) + '</p>';
}
buttons('steps', timeline.map(r => r[1].split('~')[0]), showScene);
byId('back').onclick = () => showScene(sceneIndex-1);
byId('forward').onclick = () => showScene(sceneIndex+1);
showScene(2);


const active = byId('active');
const rate = byId('rate');
const mult = byId('mult');
const minutes = byId('minutes');
const chart = byId('growth-chart');
function growth(total) {
  let need = 100;
  let level = 1;
  let left = total;
  while (left >= need) {
    left -= need;
    level += 1;
    need = Math.round(100 * Math.pow(1.15, level - 1));
  }
  return {level, left, need, speed: 10 + 2 * level};
}
function stat(label, value) {
  return '<span>' + safe(label) + '<b>' + safe(value) + '</b></span>';
}
function chooseProfile(i) {
  const [, a, r, m] = records.profiles[i];
  active.value = a;
  rate.value = r;
  mult.value = m;
  updateGrowth();
}
function updateGrowth() {
  const t = Number(minutes.value);
  const a = Number(active.value);
  const r = Number(rate.value);
  const m = Number(mult.value);
  highlight('profiles', records.profiles.findIndex(p => p[1] === a && p[2] === r && p[3] === m));
  byId('minutes-out').value = t + '분';
  byId('active-out').value = a + '%';
  byId('rate-out').value = r + '회';
  byId('mult-out').value = '×' + m;
  const points = Array.from({length: 601}, (_, second) => second);
  const player = points.map(s => growth(Math.floor((s * r * m * a) / 100)));
  const levels = player.map(row => row.level);
  const base = points.map(s => growth(Math.floor(s * 4 * 65 / 100)).level);
  const total = Math.floor((t * 60 * r * m * a) / 100);
  const data = player[t * 60];
  byId('growth-out').innerHTML = stat('모형 누적 Speed', fmt(total)) +
    stat('레벨', data.level) + stat('현재 속도 표시', data.speed);
  const maxLevel = 4 * Math.ceil(Math.max(levels[600], base[600]) / 4);
  const ticks = (chart.clientWidth > 470 ? [0,2,4,6,8,10] : [0,5,10]).map(i => [i*60, i + '분']);
  lineChart(chart, [levels, base], maxLevel, ticks, v => v, t*60, true);
  byId('level-progress').textContent = t + '분 기준 다음 레벨까지 ' + fmt(data.need-data.left) +
    ' 남음 · 현재 게이지 ' + fmt(data.left) + ' / ' + fmt(data.need) +
    ' · 같은 시간에 일반 무과금 가정은 Lv' + base[t*60] + '이다. 누적량의 소수점 이하는 버렸다.';
}
buttons('profiles', records.profiles.map(p => p[0]), chooseProfile);
[minutes, active, rate, mult].forEach(el => { el.oninput = updateGrowth; });
chooseProfile(0);

const balance = byId('wins');
const payout = n => records.thresholds.reduce((v, [limit, amount]) => n >= limit ? amount : v, 0);
function updateWins() {
  const before = balance.valueAsNumber;
  const panel = byId('payment');
  const reason = byId('reason');
  const valid = balance.validity.valid && Number.isInteger(before);
  balance.setAttribute('aria-invalid', String(!valid));
  if (!valid) {
    panel.textContent = '0~99,999 사이의 정수를 입력하세요.';
    reason.textContent = '';
    return;
  }
  const after = before - 500;
  const first = payout(before);
  const last = payout(after);
  const change = (last * 1.5 / first - 1) * 100;
  panel.innerHTML = stat('구매 전 회당', '+' + fmt(first * 2.4)) +
    stat('구매 후 회당', after < 0 ? '구매 불가' : '+' + fmt(last * 3.6)) +
    stat('변화', after < 0 ? '—' : (change > 0 ? '+' : '') + fmt(change) + '%');
  reason.textContent = after < 0 ? '구매까지 ' + fmt(-after) + '승이 더 필요하다.' :
    '구매 후 ' + fmt(after) + '승이 남는다. ' + (first === last ?
      '기본 지급량 ' + first + '을 유지해 장비 배율이 그대로 붙는다.' :
      '기본 지급량이 ' + first + '에서 ' + last + '로 내려간다. 장비를 껴도 구매 직전보다 적게 받는다.');
}
document.querySelectorAll('[data-balance]').forEach(b => b.onclick = () => {
  balance.value = b.dataset.balance;
  updateWins();
});
balance.oninput = updateWins;
updateWins();

const redraw = new ResizeObserver(() => {
  updateHour();
  updateGrowth();
  markReading();
});
redraw.observe(view);
redraw.observe(chart);
markReading();
visitAnchor();
