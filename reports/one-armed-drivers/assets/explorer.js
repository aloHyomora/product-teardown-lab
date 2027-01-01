(() => {
  "use strict";
  const $ = id => document.getElementById(id);
  const fmt = value => value.toLocaleString("ko-KR");
  const tables = JSON.parse($("tables").textContent);
  const choices = Object.keys(tables);
  const allFields = ["ID", "자료", "주요 값", "검증 상태"];
  const statuses = ["확인", "관찰", "추정", "해석", "미확인"];
  const collator = new Intl.Collator("ko", {numeric: true, sensitivity: "base"});
  const small = matchMedia("(max-width: 960px)");
  const PAGE = 10;
  const orderBy = $("sort-field");
  const query = $("query");
  const drawer = $("drawer");
  const detail = $("detail");
  const split = document.querySelector(".split");
  const normalize = s => s.normalize("NFKC").toLowerCase()
    .replace(/(\d),(?=\d{3}(?:\D|$))/g, "$1")
    .replace(/(\d)\s+(?=robux\b|로벅스|달러|미터|m\b|장\b)/g, "$1");
  const isSource = s => /^https:\/\/[^\s]+$/.test(s);
  const primaryURL = row => row.values["상세 URL"] || Object.values(row.values).find(isSource);
  function atTime(href) {
    const url = new URL(href);
    if (url.hostname !== "www.youtube.com") return "";
    const s = parseInt(url.searchParams.get("t"), 10);
    if (!Number.isFinite(s)) return "";
    return [Math.floor(s / 60), s % 60].map(n => String(n).padStart(2, "0")).join(":");
  }

  function unitAliases(values) {
    const aliases = [];
    for (const [field, n] of Object.entries(values)) {
      if (!/^-?\d+(\.\d+)?$/.test(n)) continue;
      const unit = ["수량", "표시 가격", "기록"].includes(field)
        ? values["단위"] || values["단위·상태"] || "" : field;
      if (/\(m\)| m$/.test(unit)) aliases.push(n + "m", n + "미터");
      if (/\$|달러/.test(unit)) aliases.push("$" + n, n + "달러");
      if (/Robux/.test(unit)) aliases.push(n + "Robux", n + "로벅스");
      if (/티켓/.test(unit) && !unit.includes("÷")) aliases.push(n + "장", "티켓 " + n);
      if (/연료\(%\)|[전후]\(%\)|비율\(%\)|대비 %$/.test(unit)) aliases.push(n + "%");
      if (/동시접속자 수|^명$/.test(unit)) aliases.push(n + "명");
    }
    return aliases;
  }
  const code = row => row.values.ID;
  const entry = row => "#" + row.key + "/" + code(row);

  // Keep the original fields intact for exports and use a derived search index.
  const rows = choices.flatMap(key => {
    const table = tables[key];
    return table.records.map(cells => {
      const values = Object.fromEntries(table.fields.map((field, i) => [field, cells[i]]));
      const label = table.columns.map(name => values[name]).filter(Boolean).join(" · ");
      const index = normalize([table.name, ...cells, ...unitAliases(values)].join(" "));
      return {key, values, cells, label, index};
    });
  });
  const byID = new Map(rows.map(row => [code(row), row]));
  const videos = new Map(rows.filter(r => r.key === "videos").map(r => [r.values["영상"], r]));
  const related = new Map();
  for (const row of rows) {
    const refs = ["타임라인", "근거 1", "근거 2", "시작 장면", "종료 장면"].map(k => row.values[k]);
    for (const ref of new Set(refs.filter(id => byID.has(id)))) {
      if (!related.has(ref)) related.set(ref, []);
      related.get(ref).push(row);
    }
  }
  const field = (row, name) => name === "자료" ? tables[row.key].name :
    name === "주요 값" ? row.label : row.values[name];
  const el = (tag, text, cls) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    if (cls) node.className = cls;
    return node;
  };
  const link = (text, href, cls) => {
    const anchor = el("a", text, cls);
    anchor.href = href;
    if (isSource(href)) {
      anchor.target = "_blank";
      anchor.rel = "noopener noreferrer";
    }
    return anchor;
  };
  function badge(value) {
    const group = el("span", undefined, "badges");
    for (const name of statuses) {
      if (value.includes("[" + name + "]")) group.append(el("span", name, "label label-" + statuses.indexOf(name)));
    }
    group.title = value;
    return group;
  }
  function withLinks(parent, value) {
    // IDs in prose lead to other records, including records in different tables.
    for (const token of value.split(/(?<![a-zA-Z0-9])([A-Z]{1,3}\d{2,4})(?!\d)/)) {
      const record = byID.get(token);
      parent.append(record ? link(token, entry(record), "ref") : token);
    }
  }

  let key, shown, page, selected, descending;
  const global = () => $("global").checked;
  const fields = () => global() ? allFields : tables[key].fields;
  const columns = () => global() ? allFields : ["ID", ...tables[key].columns];
  const numeric = value => /^[-+]?\d+(?:\.\d+)?$/.test(value) && value.length < 16;
  function compare(a, b) {
    const col = orderBy.value;
    const first = field(a, col), second = field(b, col);
    if (!first || !second) return Boolean(second) - Boolean(first);
    const result = numeric(first) && numeric(second)
      ? Number(first) - Number(second) : collator.compare(first, second);
    return descending ? -result : result;
  }

  function saveView() {
    const params = new URLSearchParams();
    if (query.value) params.set("q", query.value);
    if (global()) params.set("all", "1");
    if ($("tag").value) params.set("tag", $("tag").value);
    if (orderBy.value) params.set("sort", orderBy.value);
    if (descending) params.set("desc", "1");
    if (page > 0) params.set("p", page + 1);
    const path = "#" + key + (selected && (!small.matches || drawer.open) ? "/" + code(selected) : "");
    history.replaceState(null, "", path + (params.size ? "?" + params : ""));
  }

  function options() {
    orderBy.replaceChildren(new Option("자료 순서", ""));
    for (const name of fields()) orderBy.add(new Option(name, name));
    descending = false;
  }
  function menu() {
    $("dataset").textContent = global() ? "전체 표 검색" : tables[key].name;
    $("picker").value = key;
    $("total").textContent = fmt(global() ? rows.length : tables[key].records.length) + "행";
    $("explain").textContent = global()
      ? "모든 열을 검색합니다. 상세 보기에서 원래 표와 원본 CSV를 열 수 있습니다."
      : tables[key].note;
    $("csv").hidden = global();
    $("csv").href = "data/" + key + ".csv";
    for (const a of document.querySelectorAll("[data-set]")) {
      if (a.dataset.set === key && !global()) {
        a.setAttribute("aria-current", "true");
        const nav = a.closest("nav");
        const pos = a.offsetTop - nav.scrollTop;
        if (pos < 0 || pos + a.offsetHeight > nav.clientHeight) {
          nav.scrollTop = Math.max(0, a.offsetTop - nav.clientHeight / 2);
        }
      } else a.removeAttribute("aria-current");
    }
  }

  function loadView() {
    if (location.hash === "#main") return;
    const [path, args] = location.hash.slice(1).split("?");
    const [dest, focusID] = path.split("/");
    const params = new URLSearchParams(args);
    key = choices.includes(dest) ? dest : choices[0];
    query.value = params.get("q") || "";
    $("global").checked = params.get("all") === "1";
    const filter = params.get("tag");
    $("tag").value = statuses.includes(filter) ? filter : "";
    options();
    const sort = params.get("sort");
    if (fields().includes(sort)) orderBy.value = sort;
    descending = params.get("desc") === "1";
    menu();
    const requested = byID.get(focusID);
    page = Math.max(0, (parseInt(params.get("p"), 10) || 1) - 1);
    filterRows(requested);
    if (requested && requested === selected && small.matches) openDetail();
    else if (drawer.open) drawer.close();
    if (document.querySelector(".desk-head").getBoundingClientRect().top < 0) {
      $("picker").closest(".desk").scrollIntoView({block:"start"});
    }
  }

  function filterRows(focus) {
    const words = normalize(query.value).trim().split(/\s+/);
    const filter = $("tag").value;
    const everywhere = global();
    shown = rows.filter(row => (everywhere || row.key === key)
      && (!filter || row.values["검증 상태"].includes("[" + filter + "]"))
      && words.every(term => row.index.includes(term)));
    if (orderBy.value) shown.sort(compare);
    else if (descending) shown.reverse();
    const index = focus ? shown.indexOf(focus) : -1;
    page = index < 0 ? Math.min(page, Math.ceil(shown.length / PAGE) - 1) : Math.floor(index / PAGE);
    page = Math.max(0, page);
    $("clear").hidden = !query.value;
    $("matches").textContent = "검색 결과 " + fmt(shown.length) + "행";
    $("grid-title").textContent = $("dataset").textContent + " · 검색 결과";
    $("order").textContent = descending ? "내림차순 ↓" : "오름차순 ↑";
    $("order").setAttribute("aria-label", descending ? "오름차순으로 변경" : "내림차순으로 변경");
    headers();
    renderPage(index >= 0 ? focus : null);
  }

  function headers() {
    const tr = el("tr");
    const cols = columns();
    cols.forEach((name, i) => {
      const th = el("th");
      th.scope = "col";
      const control = el("button", name);
      control.type = "button";
      control.title = name + " 정렬";
      control.dataset.column = name;
      if (orderBy.value === name) {
        th.setAttribute("aria-sort", descending ? "descending" : "ascending");
        control.append(el("span", descending ? " ↓" : " ↑"));
      }
      control.onclick = () => {
        descending = orderBy.value === name ? !descending : false;
        orderBy.value = name;
        refresh();
        $("fields").querySelectorAll("button")[i].focus({preventScroll:true});
      };
      th.append(control);
      if (i === 0) th.className = "id-col";
      else if (name === "주요 값") th.className = "summary-col";
      else if (["화면 판독", "화면 근거", "주지표", "제공 내용과 조건", "노출·변화",
        "표본 시각 UTC", "시각 UTC", "댓글 요지", "확인 내용", "판독 범위"].includes(name)) th.className = "wide-col";
      else if (["영상", "단위", "합계", "글자색", "페달", "운전대", "분할"].includes(name)) th.className = "thin-col";
      tr.append(th);
    });
    $("fields").replaceChildren(tr);
  }

  function renderPage(focus) {
    const totalPages = Math.ceil(shown.length / PAGE);
    const visible = shown.slice(page * PAGE, (page + 1) * PAGE);
    const cols = columns();
    const fragment = document.createDocumentFragment();
    for (const row of visible) {
      const tr = el("tr");
      tr.dataset.id = code(row);
      for (const name of cols) {
        const td = el("td");
        const value = field(row, name);
        td.dataset.col = name;
        if (name === "ID") {
          const button = el("button", code(row), "row-key");
          button.setAttribute("aria-label", code(row) + " 상세 보기");
          button.setAttribute("aria-controls", "detail");
          td.append(button);
          if (row.values["이미지"]) td.append(el("span", "사진", "has-pic"));
        } else if (name === "검증 상태") td.append(badge(value));
        else {
          const cell = el("span", value || "—", "cell");
          cell.title = value;
          td.append(cell);
        }
        tr.append(td);
      }
      tr.onclick = () => {
        if (getSelection()?.type === "Range") return;
        choose(row);
        if (small.matches) openDetail();
        saveView();
      };
      fragment.append(tr);
    }
    $("results").replaceChildren(fragment);
    $("empty").hidden = shown.length !== 0;
    $("page-state").textContent = (visible.length ? page + 1 : 0) + " / " + totalPages;
    $("back-page").disabled = page === 0;
    $("next-page").disabled = page + 1 >= totalPages;
    $("download").disabled = !shown.length;
    choose(focus || visible[0]);
  }

  function photo(row) {
    const values = row.values;
    const figure = el("figure");
    const button = el("button", undefined, "magnify");
    const image = el("img");
    image.alt = values["대체 텍스트"] || values["화면 판독"] || values["노출·변화"] || row.label;
    image.src = values["이미지"];
    button.setAttribute("aria-label", code(row) + " 이미지 크게 보기");
    const icon = el("span","⤢");
    icon.setAttribute("aria-hidden", "true");
    button.append(image, icon);
    const caption = el("figcaption", code(row) + " · " + (values["시각"] || values["구간"]) + " · ");
    caption.append(link("원출처 ↗", primaryURL(row)));
    figure.append(button, caption);
    return figure;
  }

  function choose(row) {
    selected = row;
    for (const tr of $("results").rows) {
      if (row && tr.dataset.id === code(row)) tr.setAttribute("aria-current", "true");
      else tr.removeAttribute("aria-current");
    }
    const record = $("record");
    record.replaceChildren();
    $("share-status").replaceChildren();
    $("chosen").textContent = row ? code(row) : "상세 보기";
    $("copy-link").hidden = !row;
    detail.scrollTop = 0;
    if (!row) {
      record.append(el("p", "검색 결과에서 행을 선택하세요."));
      return;
    }
    const t = tables[row.key], values = row.values;
    const title = el("div", undefined, "record-title");
    title.append(badge(values["검증 상태"]), el("h3", t.name));
    const actions = el("div", undefined, "actions");
    const source = primaryURL(row);
    const time = atTime(source);
    actions.append(link("본문으로 →", values["본문"]),
      link(time ? "영상 " + time + " ↗" : "출처 열기 ↗", source));
    record.append(title, actions);
    if (global()) {
      const more = el("div", undefined, "more");
      const original = link("원본 CSV ↓", "data/" + row.key + ".csv");
      original.download = "";
      more.append(link("이 표에서 보기", entry(row)), original);
      record.append(more);
    }
    if (values["이미지"]) record.append(photo(row));
    if (related.has(code(row))) {
      const group = el("div", undefined, "connections");
      group.append(el("b", "이 장면을 인용한 기록"));
      for (const other of related.get(code(row))) {
        group.append(link(tables[other.key].name + " · " + code(other), entry(other)));
      }
      record.append(group);
    }
    const dl = el("dl");
    for (const name of t.fields) {
      if (["ID", "본문", "이미지"].includes(name)) continue;
      const value = values[name];
      const dd = el("dd");
      if (name === "영상" && videos.has(value) && row.key !== "videos") {
        const video = videos.get(value);
        dd.append(link(value + " · " + video.values["채널"], entry(video)));
      } else if (isSource(value)) {
        const url = new URL(value);
        const time = atTime(value);
        let label = url.hostname.replace(/^www\./, "");
        if (time) label += " · " + time;
        const a = link(label + " ↗", value);
        a.title = value;
        dd.append(a);
      } else withLinks(dd, value || "—");
      dl.append(el("dt", name), dd);
    }
    record.append(dl);
  }

  function openDetail() {
    if (!drawer.open) {
      drawer.append(detail);
      drawer.showModal();
    }
    $("close-detail").focus({preventScroll:true});
  }
  $("close-detail").onclick = () => drawer.close();
  drawer.addEventListener("click", e => { if (e.target === drawer) drawer.close(); });
  drawer.addEventListener("close", () => {
    if (drawer.open) return;
    split.append(detail);
    if (small.matches) {
      const active = $("results").querySelector("tr[aria-current] button");
      if (active) active.focus({preventScroll:true});
    }
    saveView();
  });
  small.onchange = () => {
    if (!small.matches && drawer.open) drawer.close();
    menu();
  };
  $("copy-link").onclick = async () => {
    const url = location.href.split("#")[0] + entry(selected);
    const result = $("share-status");
    try {
      await navigator.clipboard.writeText(url);
      result.textContent = "선택한 기록의 링크를 복사했습니다.";
    } catch {
      const input = el("input");
      input.value = url;
      input.readOnly = true;
      input.setAttribute("aria-label", "선택한 기록의 링크");
      result.replaceChildren(input);
      input.select();
    }
  };

  function refresh() {
    page = 0;
    filterRows();
    saveView();
  }
  function turn(step) {
    page += step;
    renderPage();
    saveView();
    $("rows").scrollIntoView({block:"start"});
    $("results").querySelector("button")?.focus({preventScroll:true});
  }
  function go(path) {
    if (location.hash === path) loadView();
    else location.hash = path;
  }
  $("picker").onchange = () => go("#" + $("picker").value);
  query.oninput = $("tag").onchange = refresh;
  $("clear").onclick = () => { query.value = ""; refresh(); query.focus(); };
  $("global").onchange = () => { options(); menu(); refresh(); };
  orderBy.onchange = () => { descending = false; refresh(); };
  $("order").onclick = () => { descending = !descending; refresh(); };
  $("reset").onclick = $("clear-filters").onclick = () => go("#" + key);
  $("back-page").onclick = () => turn(-1);
  $("next-page").onclick = () => turn(1);
  document.addEventListener("click", e => {
    const a = e.target.closest('a[href^="#"]');
    if (a && a.hash === location.hash && a.hash !== "#main") loadView();
  });
  addEventListener("hashchange", loadView);

  $("download").onclick = () => {
    const headers = global() ? [...allFields, "대표 출처", "본문"] : fields();
    const records = shown.map(row => global()
      ? [...allFields.map(name => field(row, name)), primaryURL(row), row.values["본문"]]
      : row.cells);
    const line = cells => cells.map(s => '"' + s.replaceAll('"', '""') + '"').join(",");
    const data = [headers, ...records].map(line).join("\r\n");
    const url = URL.createObjectURL(new Blob(["\ufeff", data, "\r\n"], {type:"text/csv;charset=utf-8"}));
    const a = link("CSV", url);
    a.download = "one-armed-drivers-" + (global() ? "all" : key) + "-results.csv";
    document.body.append(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 3000);
  };
  if (location.hash === "#main") history.replaceState(null, "", "#timeline");
  loadView();
})();
