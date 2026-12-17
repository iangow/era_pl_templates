const byId = id => document.getElementById(id);
const theme = byId("theme");
function applyTheme() {
  const dark = preference ? preference === "alternate" : systemDark.matches;
  document.documentElement.classList.toggle("dark", dark);
  theme.setAttribute("aria-pressed", String(dark));
}
applyTheme();
theme.hidden = false;
theme.addEventListener("click", () => {
  preference = document.documentElement.classList.contains("dark") ? "default" : "alternate";
  applyTheme();
  try { localStorage.setItem(themeKey, preference); } catch {}
});
systemDark.addEventListener("change", applyTheme);
window.addEventListener("storage", event => {
  if (event.key === themeKey || event.key === null) {
    preference = event.newValue;
    applyTheme();
  }
});

const picker = byId("choice");
const copy = document.querySelector("[data-copy]");
let copyTimer;
picker.disabled = false;
const notes = {
  "web-data": "This chapter reads files from the web. You'll need an internet connection.",
  bb68: "The template also downloads data from Ken French's website.",
  accruals: "The template also downloads data from Ken French's website.",
  mechanisms: "This chapter has discussion questions only. Write your answers in prose.",
  glms: "You can run the simulations without external data.",
  "extreme-vals": "You can run the Call replication and simulations without WRDS. The Leone replication needs Compustat.",
  prediction: "The optional ensemble searches can take a long time. You can leave them off for the exercises."
};

function showChapter(selected) {
  const option = picker.selectedOptions[0];
  const file = option.value;
  const number = option.text.split(".")[0];
  const chapter = "Chapter " + number;
  const feedback = new URL("https://github.com/iangow/era_pl_templates/issues/new");
  const context = selected ? chapter + " (" + file + ".qmd)\n\n" : "";
  feedback.searchParams.set("body", context +
    "<!-- Describe the problem or your suggestion here. For a problem, include the steps that led to it. " +
    "This report will be public. Leave out passwords, settings, licensed data and your answers. -->\n");
  document.querySelectorAll("a.feedback").forEach(link => link.href = feedback.href);
  byId("number").textContent = number;
  clearTimeout(copyTimer);
  copy.textContent = "Copy " + chapter + " request";
  const tables = option.dataset.tables?.split(" ") ?? [];
  const wrds = tables.length > 0;
  const discussion = file === "mechanisms";

  document.querySelectorAll("[data-file]").forEach(el => el.textContent = file + ".qmd");
  document.querySelectorAll("[data-pdf]").forEach(el => el.textContent = file + ".pdf");
  byId("read").textContent = "Read " + chapter + " ↗";
  byId("read").href = "https://iangow.github.io/era_pl_book/" + file + ".html";
  byId("extra").textContent = notes[file] || "";
  byId("extra").hidden = !notes[file];
  byId("render").textContent = "uv run quarto render " + file + ".qmd";
  byId("data-note").hidden = wrds;
  byId("data-link").hidden = !wrds;
  byId("data-step").hidden = !wrds;
  byId("sec-link").hidden = byId("sec").hidden = file !== "glms";
  byId("scope").textContent = chapter;
  const noun = tables.length === 1 ? "table" : "tables";
  byId("data-link").querySelector("a").textContent = "Check the WRDS " + noun + " ↓";
  byId("tables-intro").textContent = "You'll need the following " + noun + " from WRDS.";
  byId("tables").replaceChildren(...tables.map(name => {
    const item = document.createElement("li");
    const code = document.createElement("code");
    code.textContent = name;
    item.append(code);
    return item;
  }));
  document.querySelectorAll("[data-command]").forEach(el => {
    el.textContent = "uv run era-data " + el.dataset.command + " --chapter " + file;
  });
  for (const id of ["run-step", "code-tip", "example"]) byId(id).hidden = discussion;
  byId("path-tip").hidden = file !== "fin-state";
  byId("run-tip").hidden = file === "fin-state";
}

// Instructors can link to a specific assignment, e.g. ?chapter=pead.
const url = new URL(location.href);
const requested = url.searchParams.get("chapter");
const hasChapter = [...picker.options].some(option => option.value === requested);
if (hasChapter) picker.value = requested;
showChapter(hasChapter);
picker.addEventListener("change", () => {
  showChapter(true);
  if (location.protocol !== "file:") {
    url.searchParams.set("chapter", picker.value);
    url.hash = "chapter";
    history.replaceState(null, "", url);
  }
});

function openDetail(hash) {
  const target = byId(hash.slice(1));
  if (target?.tagName === "DETAILS") target.open = true;
}
window.addEventListener("hashchange", () => openDetail(location.hash));
document.querySelectorAll('a[href^="#"]').forEach(link => {
  link.addEventListener("click", () => openDetail(link.hash));
});
openDetail(location.hash);

copy.addEventListener("click", async () => {
  const prompt = byId(copy.dataset.copy);
  const number = byId("number").textContent;
  try {
    await navigator.clipboard.writeText(prompt.textContent);
    if (number !== byId("number").textContent) return;
    copy.textContent = "Request copied";
  } catch {
    const range = document.createRange();
    range.selectNodeContents(prompt);
    const selection = window.getSelection();
    selection.removeAllRanges();
    selection.addRange(range);
    copy.textContent = "Use your device's Copy command";
  }
  clearTimeout(copyTimer);
  copyTimer = setTimeout(() => copy.textContent = "Copy Chapter " + number + " request", 2500);
});
