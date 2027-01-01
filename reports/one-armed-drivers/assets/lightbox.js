(() => {
  "use strict";
  const id = key => document.getElementById(key);
  const dialog = id("viewer");
  const zoom = id("zoom");
  const stage = dialog.querySelector(".viewer-stage");
  const photo = id("view-picture");
  let i, list;
  function magnify(on) {
    stage.classList.toggle("zoomed", on);
    zoom.setAttribute("aria-pressed", String(on));
    zoom.textContent = on ? "맞춤" : "확대";
    stage.scrollTop = stage.scrollLeft = 0;
  }
  function display(index) {
    i = (index + list.length) % list.length;
    const sample = list[i].querySelector("img");
    photo.src = sample.src;
    photo.alt = sample.alt;
    id("view-count").textContent = (i + 1) + " / " + list.length;
    const source = list[i].closest("figure").querySelector("figcaption");
    const caption = id("view-caption");
    caption.replaceChildren(...[...source.childNodes].map(n => n.cloneNode(true)));
    caption.scrollTop = 0;
    id("next-pic").hidden = id("prev-pic").hidden = list.length === 1;
    magnify(false);
  }
  document.addEventListener("click", e => {
    const button = e.target.closest(".magnify");
    if (!button) return;
    list = [...document.querySelectorAll(".magnify")];
    display(list.indexOf(button));
    dialog.showModal();
  });
  id("prev-pic").onclick = () => display(i - 1);
  id("next-pic").onclick = () => display(i + 1);
  zoom.onclick = photo.onclick = () => magnify(!stage.classList.contains("zoomed"));
  id("close-pic").onclick = () => dialog.close();
  dialog.addEventListener("click", e => {
    if (e.target === dialog || e.target.closest("a")) dialog.close();
  });
  dialog.addEventListener("keydown", e => {
    if (e.key === "ArrowRight") display(i + 1);
    if (e.key === "ArrowLeft") display(i - 1);
  });
})();
