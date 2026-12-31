// Everything here is optional: the lessons can be read without JavaScript.
const root = document.documentElement;
const up = root.dataset.up;
const $ = (q, el = document) => el.querySelector(q);
const $$ = (q, el = document) => [...el.querySelectorAll(q)];

// Storage can be switched off in a browser, so never let it break the page.
const store = {
  get(key) { try { return localStorage.getItem(key); } catch { return null; } },
  set(key, value) { try { localStorage.setItem(key, value); } catch {} },
};

// ---- light and dark ----
const dark = matchMedia("(prefers-color-scheme: dark)");
const themeButton = $(".theme");
const isDark = () => (root.dataset.theme ? root.dataset.theme === "dark" : dark.matches);
const nameTheme = () => (themeButton.textContent = isDark() ? "Light" : "Dark");
themeButton.addEventListener("click", () => {
  root.dataset.theme = isDark() ? "light" : "dark";
  store.set("lat-theme", root.dataset.theme);
  nameTheme();
});
dark.addEventListener("change", nameTheme);
nameTheme();

// ---- progress ----
let done = new Set();
try { done = new Set(JSON.parse(store.get("lat-done")) || []); } catch {}

function showProgress() {
  for (const link of $$("a[data-id]")) {
    const ok = done.has(link.dataset.id);
    link.classList.toggle("is-done", ok);
    const state = $(".state", link);
    if (state) state.textContent = ok ? "✓" : "";
  }
  for (const part of $$("#nav details")) {
    const items = $$("a[data-id]", part);
    const count = items.filter((a) => done.has(a.dataset.id)).length;
    $(".left", part).textContent = count ? `${count}/${items.length}` : "";
  }
  const button = $(".done");
  if (button) {
    const ok = done.has(button.dataset.id);
    button.classList.toggle("is-done", ok);
    button.textContent = ok ? "Done! Click to undo" : "Mark as done";
  }
  const rows = $$(".course a[data-id]");
  if (rows.length) {
    const count = rows.filter((a) => done.has(a.dataset.id)).length;
    $("#count").textContent = count;
    $("progress").value = count;
    const next = rows.find((a) => !done.has(a.dataset.id));
    if (count && next) {
      $(".go").href = next.getAttribute("href");
      $(".go").textContent = "Continue: " + $(".what b", next).textContent;
    }
  }
}
$(".done")?.addEventListener("click", (e) => {
  const id = e.target.dataset.id;
  done.has(id) ? done.delete(id) : done.add(id);
  store.set("lat-done", JSON.stringify([...done]));
  showProgress();
});
showProgress();
addEventListener("pageshow", (e) => e.persisted && location.reload());

// ---- tabs ----
const tabs = $$("[role=tab]");
function openTab(id) {
  for (const tab of tabs) {
    const on = tab.getAttribute("aria-controls") === id;
    tab.setAttribute("aria-selected", on);
    tab.tabIndex = on ? 0 : -1;
    $("#" + tab.getAttribute("aria-controls")).hidden = !on;
  }
  const toc = $(".toc");
  if (toc) toc.style.visibility = id === "lesson" ? "" : "hidden";
}
function followHash() {
  const target = document.getElementById(decodeURIComponent(location.hash.slice(1)));
  const panel = target?.closest("[role=tabpanel]");
  openTab(panel ? panel.id : "lesson");
  if (target && target !== panel) target.scrollIntoView();
}
if (tabs.length) {
  for (const [i, tab] of tabs.entries()) {
    tab.addEventListener("click", () => {
      const id = tab.getAttribute("aria-controls");
      openTab(id);
      history.replaceState(null, "", id === "lesson" ? location.pathname : "#" + id);
      const top = $(".tabs").getBoundingClientRect().top;
      if (top < 0) $(".page-head").scrollIntoView();
    });
    tab.addEventListener("keydown", (e) => {
      const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
      if (!step) return;
      const next = tabs[(i + step + tabs.length) % tabs.length];
      next.focus();
      next.click();
    });
  }
  followHash();
  addEventListener("hashchange", followHash);
}

// ---- copy buttons ----
document.addEventListener("click", async (e) => {
  if (!e.target.matches(".copy")) return;
  const code = $("code", e.target.closest(".code"));
  try {
    await navigator.clipboard.writeText(code.textContent);
    e.target.textContent = "Copied";
  } catch {
    getSelection().selectAllChildren(code);
    e.target.textContent = "Selected";
  }
  setTimeout(() => (e.target.textContent = "Copy"), 1500);
});

// ---- lesson list ----
const nav = $("#nav");
const menu = $(".menu");
function showMenu(open) {
  nav.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", open);
  menu.textContent = open ? "Close" : "Lessons";
  document.body.style.overflow = open ? "hidden" : "";
}
menu.addEventListener("click", () => {
  showMenu(!nav.classList.contains("open"));
  $("[aria-current]", nav)?.scrollIntoView({ block: "center" });
});
matchMedia("(max-width: 54rem)").addEventListener("change", () => showMenu(false));
const current = $("[aria-current]", nav);
if (current) nav.scrollTop = current.offsetTop - nav.clientHeight / 2;

// ---- "on this page" ----
const links = $$(".toc a");
if (links.length) {
  const heads = links.map((a) => document.getElementById(a.hash.slice(1)));
  const mark = () => {
    let i = heads.findLastIndex((h) => h.getBoundingClientRect().top < 140);
    links.forEach((a, k) => a.classList.toggle("on", k === Math.max(i, 0)));
  };
  addEventListener("scroll", mark, { passive: true });
  mark();
}

// ---- search ----
const box = $(".search");
const input = $("input", box);
const list = $("ul", box);
let entries, picked = 0;

async function openSearch() {
  showMenu(false);
  box.showModal();
  input.select();
  entries ??= await fetch(up + "static/search.json").then((r) => r.json()).catch(() => []);
  search();
}
function search() {
  const words = input.value.toLowerCase().split(/\s+/).filter(Boolean);
  const found = (entries || [])
    .filter((e) => words.every((w) => (e.t + " " + e.s).toLowerCase().includes(w)))
    .sort((a, b) => words.every((w) => b.t.toLowerCase().includes(w)) - words.every((w) => a.t.toLowerCase().includes(w)))
    .slice(0, 12);
  picked = 0;
  list.replaceChildren(...found.map((e) => {
    const li = document.createElement("li");
    const a = document.createElement("a");
    a.href = up + e.u;
    a.textContent = e.t;
    if (e.s) a.append(Object.assign(document.createElement("small"), { textContent: e.s }));
    li.append(a);
    return li;
  }));
  if (!found.length) list.append(Object.assign(document.createElement("li"), { className: "none", textContent: "Nothing found. Try a shorter word." }));
  pick(0);
}
function pick(step) {
  const all = $$("a", list);
  if (!all.length) return;
  picked = (picked + step + all.length) % all.length;
  all.forEach((a, i) => a.classList.toggle("on", i === picked));
  all[picked].scrollIntoView({ block: "nearest" });
}
$(".find").addEventListener("click", openSearch);
input.addEventListener("input", search);
box.addEventListener("click", (e) => (e.target === box || e.target.closest("a")) && box.close());
box.addEventListener("keydown", (e) => {
  if (e.key === "ArrowDown" || e.key === "ArrowUp") { e.preventDefault(); pick(e.key === "ArrowDown" ? 1 : -1); }
  if (e.key === "Enter") $$("a", list)[picked]?.click();
});
document.addEventListener("keydown", (e) => {
  if (e.key === "/" && !box.open && !e.target.matches("input")) { e.preventDefault(); openSearch(); }
  if (e.key === "Escape") showMenu(false);
});

// ---- "be the language model" on the home page ----
const NEXT = {
  The: { otter: 50, robot: 30, cat: 20 },
  otter: { swims: 60, paints: 25, teaches: 15 },
  robot: { paints: 45, dreams: 35, swims: 20 },
  cat: { dreams: 55, teaches: 35, swims: 10 },
  swims: { home: 60, underwater: 40 },
  paints: { pizza: 45, stars: 35, homework: 20 },
  teaches: { math: 50, karate: 30, robots: 20 },
  dreams: { of: 70, loudly: 30 },
  of: { pizza: 40, stars: 35, karate: 25 },
  and: { wins: 55, sleeps: 45 },
};
const said = $(".said");
if (said) {
  const picks = $(".picks");
  const colors = ["#ffd83d", "#ff9ecb", "#7fd1ff", "#8ee6b0", "#c3b1ff", "#ffb067"];
  let words, timer;
  const chances = () => (words.at(-1) === "." ? {} : NEXT[words.at(-1)] || (words.includes("and") ? { ".": 100 } : { ".": 75, and: 25 }));

  function draw() {
    said.replaceChildren(...words.map((word, i) => {
      const chip = document.createElement("span");
      chip.textContent = word;
      chip.style.setProperty("--t", colors[i % colors.length]);
      return chip;
    }));
    picks.replaceChildren(...Object.entries(chances()).map(([word, chance]) => {
      const button = document.createElement("button");
      button.type = "button";
      button.style.setProperty("--w", chance + "%");
      button.append(word, Object.assign(document.createElement("span"), { textContent: chance + "%" }));
      button.addEventListener("click", () => { clearInterval(timer); add(word); $("button", picks)?.focus({ preventScroll: true }); });
      return button;
    }));
    if (!picks.children.length) picks.append(Object.assign(document.createElement("p"), { textContent: "Finished! That's all a language model does, only with far more words." }));
  }
  function add(word) { words.push(word); draw(); }
  function restart() { clearInterval(timer); words = ["The"]; draw(); }
  function step() {
    const options = Object.entries(chances());
    if (!options.length) return clearInterval(timer);
    let left = Math.random() * 100;
    add((options.find(([, chance]) => (left -= chance) < 0) || options[0])[0]);
  }
  $(".again").addEventListener("click", restart);
  $(".auto").addEventListener("click", () => {
    clearInterval(timer);
    if (words.at(-1) === ".") restart();
    timer = setInterval(step, 650);
  });
  restart();
}
