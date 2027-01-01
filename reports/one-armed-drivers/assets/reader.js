(() => {
  "use strict";
  const $ = s => document.querySelector(s);
  const all = s => [...document.querySelectorAll(s)];
  const num = n => n.toLocaleString("ko-KR");
  const button = $("#toc-toggle");
  const nav = $(".contents");
  const links = all(".chapter-links a");
  const sections = links.map(a => $(a.hash));
  const setMenu = isOpen => button.setAttribute("aria-expanded", String(isOpen));
  button.addEventListener("click", () => setMenu(button.getAttribute("aria-expanded") !== "true"));
  document.addEventListener("click", e => {
    if (!nav.contains(e.target) || e.target.closest("a")) setMenu(false);
  });
  document.addEventListener("keydown", e => {
    if (e.key === "Escape" && button.getAttribute("aria-expanded") === "true") {
      setMenu(false);
      button.focus();
    }
  });
  nav.addEventListener("focusout", e => {
    if (!nav.contains(e.relatedTarget)) setMenu(false);
  });
  let previous = -1;
  function track() {
    let current = 0;
    const cutoff = button.getBoundingClientRect().height ? 130 : 90;
    sections.forEach((part, i) => {
      if (part.getBoundingClientRect().top <= cutoff) current = i;
    });
    const maxY = document.documentElement.scrollHeight - innerHeight;
    $("#progress").style.transform = "scaleX(" + Math.min(1, Math.max(0, scrollY / (maxY || 1))) + ")";
    if (maxY - scrollY < 2) current = links.length - 1;
    if (previous === current) return;
    previous = current;
    links.forEach(a => a.removeAttribute("aria-current"));
    links[current].setAttribute("aria-current", "location");
    $("#current-section").textContent = links[current].lastChild.textContent;
    const panel = $("#toc");
    if (getComputedStyle(button).display === "none") {
      const top = links[current].offsetTop;
      if (top < panel.scrollTop || top + 48 > panel.scrollTop + panel.clientHeight) {
        panel.scrollTop = Math.max(0, top - panel.clientHeight / 2);
      }
    }
  }
  let scheduled = false;
  function queueTrack() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(() => { scheduled = false; track(); });
  }
  addEventListener("scroll", queueTrack, { passive: true });
  addEventListener("resize", queueTrack);
  addEventListener("pageshow", queueTrack);
  track();

  const money = ["#purse", "#added", "#spent", "#part"].map($);
  function calculate() {
    const values = money.map(x => x.value);
    const [start, found, paid] = values.map(Number);
    const part = $("#part").selectedOptions[0];
    const cost = Number(part.dataset.price);
    const left = start + found - paid;
    const valid = money.slice(0, 3).every(el => el.value !== "" && el.validity.valid);
    const result = left - cost;
    const preset = all("[data-case]").findIndex(b => b.dataset.case === values.join(","));
    const prices = ["WS11", "WS27", "WS33"];
    $("#part-source").href = "explorer.html#workshop/" + (prices[preset] || part.value);
    $("#part-source").textContent = preset < 0 ? "가격 근거 ↗" : "거래 근거 ↗";
    all("[data-case]").forEach((button, i) => button.setAttribute("aria-pressed", String(i === preset)));
    $("#assumption").textContent = ["B 15:23 · 잔액 부족", "C 07:53 · 타이어 장착", "C 16:01 · 와이퍼 장착"][preset]
      || "조건을 바꾼 가상 계산";
    $(".cash-result").classList.toggle("pass", valid && result >= 0);
    $("#balance").textContent = valid ? "$" + num(start) + " + $" + num(found) + " − $" + num(paid) + " = "
      + (left < 0 ? "−$" + num(-left) : "$" + num(left)) : "입력값 확인";
    $("#outcome").textContent = !valid ? "0~9,999의 정수를 입력하세요" :
      left < 0 ? "주유에 $" + num(-left) + " 부족" :
      result < 0 ? "부품에 $" + num(-result) + " 부족" : "구매 가능 · $" + num(result) + " 남음";
  }
  money.forEach(el => el.addEventListener("input", calculate));
  all("[data-case]").forEach(button => button.addEventListener("click", () => {
    button.dataset.case.split(",").forEach((value, i) => { money[i].value = value; });
    calculate();
  }));
  calculate();

  const distance = $("#distance");
  const targets = JSON.parse($(".badge-map").dataset.targets);
  function badges() {
    const m = Number(distance.value);
    const goal = targets.find(([n]) => n > m);
    const next = $("#next-badge");
    next.href = "explorer.html#badges" + (goal ? "/" + goal[1] : "");
    next.textContent = goal ? num(goal[0]) + "m 배지 ↗" : "모든 거리 배지 ↗";
    $("#miles").style.width = m / 250 + "%";
    $("#d-value").textContent = num(m) + "m";
    distance.setAttribute("aria-valuetext", num(m) + "미터");
    $("#remaining").textContent = goal ? num(goal[0] - m) + "m 남음" : "최고 거리 배지 조건 도달";
    all(".mile-track a").forEach((a, i) => a.classList.toggle("earned", m >= targets[i][0]));
    all("[data-m]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.m) === m)));
  }
  distance.oninput = badges;
  all("[data-m]").forEach(b => b.onclick = () => { distance.value = b.dataset.m; badges(); });
  badges();

  const points = JSON.parse($("#points").textContent);
  const plot = $("#plot");
  const slider = $("#chart-index");
  function show(index) {
    const i = Math.max(0, Math.min(points.length - 1, index));
    const [code, date, v] = points[i];
    const x = 66 + i * 702 / (points.length - 1);
    const y = 229 - v * 195 / 45000;
    $("#cursor").setAttribute("transform", "translate(" + x + " " + y + ")");
    $("#cursor line").setAttribute("y2", 229 - y);
    $("#chart-day").textContent = date;
    $("#chart-value").textContent = num(v) + "명";
    $("#chart-link").href = "explorer.html#ccu/" + code;
    $("#chart-prev").disabled = i === 0;
    $("#chart-next").disabled = i === points.length - 1;
    slider.value = i;
    slider.setAttribute("aria-valuetext", date + " UTC " + num(v) + "명");
    all("[data-point]").forEach(b => b.setAttribute("aria-pressed", String(Number(b.dataset.point) === i)));
  }
  slider.oninput = () => show(Number(slider.value));
  $("#chart-prev").onclick = () => show(Number(slider.value) - 1);
  $("#chart-next").onclick = () => show(Number(slider.value) + 1);
  all("[data-point]").forEach(b => b.onclick = () => show(Number(b.dataset.point)));
  function pick(e) {
    const box = plot.getBoundingClientRect();
    const x = (e.clientX - box.left) / box.width * 802;
    show(Math.round((x - 66) / 702 * (points.length - 1)));
  }
  plot.onpointerdown = pick;
  plot.onpointermove = e => { if (e.buttons === 1) pick(e); };
  show(+slider.value);
})();
