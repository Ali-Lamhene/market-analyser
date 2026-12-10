// Roadmap page: the same for every project, never regenerated.
// Reads /api/data from the local server, polls /api/revision every 2.5 s
// and redraws when the base changed. Text is always set with textContent.
"use strict";

const LABELS = {
  French: {
    path: "Parcours", decisions: "Décisions", tasks: "Ce que vous seul pouvez faire",
    params: "Vos paramètres", facts: "Chiffres trouvés", journal: "Journal",
    steps: ["Réglages", "Cadrage du projet", "Étude de marché", "Modèle économique",
            "Test sur le terrain", "Lancement"],
    modules: {
      competitors: "Concurrents", demand: "Demande", personas: "Clients types", market: "Taille du marché",
      risks: "Risques bloquants", offer: "Offre et prix", costs: "Charges", income: "Revenu en 3 scénarios",
      positioning: "Positionnement", naming: "Nom", channels: "Canaux", plan: "Plan d'action",
      visibility: "Visibilité en ligne", creatives: "Messages publicitaires",
    },
    status: { not_started: "non commencé", in_progress: "en cours", studied: "étudié",
              to_review: "à revoir", validated: "validé" },
    task: { todo: "à faire", in_progress: "en cours", done: "terminé", postponed: "reporté" },
    level: { sourced: "sourcé", declared: "déclaré par vous", estimate: "estimation",
             hypothesis: "hypothèse", unknown: "inconnu" },
    pending: "en attente", taken: "prise", conflict: "en conflit : à trancher",
    col: { what: "Donnée", value: "Valeur", level: "Fiabilité", source: "Source", date: "Date" },
    none: "Rien pour l'instant.", save: "Enregistrer", saved: "Enregistré.",
    updated: "Mis à jour à ", offline: "Serveur local injoignable : la page n'est plus à jour.",
    steps0: "Étape ", noModules: "Questions, sans module de recherche.",
  },
  English: {
    path: "Path", decisions: "Decisions", tasks: "What only you can do",
    params: "Your parameters", facts: "Figures found", journal: "Journal",
    steps: ["Settings", "Project framing", "Market study", "Business model", "Field test", "Launch"],
    modules: {
      competitors: "Competitors", demand: "Demand", personas: "Personas", market: "Market size",
      risks: "Blocking risks", offer: "Offer and price", costs: "Costs", income: "Income in 3 scenarios",
      positioning: "Positioning", naming: "Naming", channels: "Channels", plan: "Action plan",
      visibility: "Online visibility", creatives: "Ad messages",
    },
    status: { not_started: "not started", in_progress: "in progress", studied: "studied",
              to_review: "to review", validated: "validated" },
    task: { todo: "to do", in_progress: "in progress", done: "done", postponed: "postponed" },
    level: { sourced: "sourced", declared: "declared by you", estimate: "estimate",
             hypothesis: "hypothesis", unknown: "unknown" },
    pending: "pending", taken: "taken", conflict: "conflict: to settle",
    col: { what: "Item", value: "Value", level: "Reliability", source: "Source", date: "Date" },
    none: "Nothing yet.", save: "Save", saved: "Saved.",
    updated: "Updated at ", offline: "Local server unreachable: the page is no longer up to date.",
    steps0: "Step ", noModules: "Questions, no research module.",
  },
};

let L = LABELS.English;
let revision = -1;
let project = null;

function el(tag, text, cls) {
  const e = document.createElement(tag);
  if (text !== undefined && text !== null) e.textContent = String(text);
  if (cls) e.className = cls;
  return e;
}

function fill(id, nodes) {
  const box = document.getElementById(id);
  box.replaceChildren(...(nodes.length ? nodes : [el("p", L.none, "empty")]));
}

function show(v) {
  if (v.num === null && !v.text) return "?";
  const base = v.num !== null ? v.num.toLocaleString() : v.text;
  return [base, v.unit, v.currency && v.currency !== v.unit ? v.currency : null].filter(Boolean).join(" ");
}

function context(v) {
  return [v.area, v.year].filter(Boolean).join(", ");
}

function valuesTable(rows, sources, keys, editable) {
  if (!rows.length) return [];
  const table = el("table");
  const head = el("tr");
  [L.col.what, L.col.value, L.col.level, L.col.source, L.col.date].forEach(h => head.append(el("th", h)));
  table.append(head);
  for (const v of rows) {
    const tr = el("tr", null, v.status === "conflict" ? "conflict" : "");
    const k = keys[v.key];
    const what = el("td", (k ? k.label : v.key) + (v.item_id ? " #" + v.item_id : ""));
    if (k && k.help) what.append(el("div", k.help, "level"));
    tr.append(what);
    const cell = el("td");
    if (editable && v.num !== null && v.status === "active") {
      const input = el("input");
      input.type = "number"; input.value = v.num; input.step = "any";
      input.setAttribute("aria-label", k ? k.label : v.key);
      const btn = el("button", L.save);
      btn.addEventListener("click", () => saveParam(v, input.value));
      cell.append(input, " ", v.unit || "", " ", btn);
    } else {
      cell.textContent = show(v);
    }
    const ctx = context(v);
    if (ctx) cell.append(el("div", ctx, "level"));
    tr.append(cell);
    const lv = el("td", L.level[v.level] || v.level, "level");
    if (v.status === "conflict") lv.append(el("div", L.conflict));
    if (v.method) lv.append(el("div", v.method));
    tr.append(lv);
    const src = el("td");
    const s = sources[v.source_id];
    if (s) {
      const a = el("a", s.title || s.url);
      a.href = s.url; a.rel = "noopener noreferrer"; a.target = "_blank";
      src.append(a);
    }
    tr.append(src);
    tr.append(el("td", (v.created || "").slice(0, 10)));
    table.append(tr);
  }
  return [table];
}

function render(d) {
  L = LABELS[d.project.language] || LABELS.English;
  document.documentElement.lang = d.project.language === "French" ? "fr" : "en";
  document.title = d.project.name;
  document.getElementById("title").textContent = d.project.name;
  document.getElementById("where").textContent =
    L.steps0 + d.project.step + " : " + L.steps[d.project.step] +
    (d.project.current_step ? " — " + d.project.current_step : "");
  for (const k of ["path", "decisions", "tasks", "params", "facts", "journal"]) {
    document.getElementById("h-" + k).textContent = L[k];
  }

  const steps = [];
  L.steps.forEach((name, i) => {
    const li = el("li");
    li.append(el("div", L.steps0 + i + " : " + name, "step-name"));
    const mods = d.modules.filter(m => m.step === i);
    if (mods.length) {
      const ul = el("ul", null, "mods");
      for (const m of mods) {
        ul.append(el("li", (L.modules[m.module] || m.module) + " · " + L.status[m.status] +
          (m.version ? " · v" + m.version : ""), "st-" + m.status));
      }
      li.append(ul);
    }
    steps.push(li);
  });
  fill("path", steps);

  fill("decisions", d.decisions.map(x =>
    el("li", x.question + " — " + (x.status === "taken" ? L.taken + " : " + x.answer : L.pending))));
  fill("tasks", d.tasks.filter(t => t.owner === "user").map(t =>
    el("li", t.title + " — " + L.task[t.status] + (t.reason ? " (" + t.reason + ")" : ""))));

  const sources = Object.fromEntries(d.sources.map(s => [s.id, s]));
  const shown = d.values.filter(v => v.status === "active" || v.status === "conflict");
  fill("params", valuesTable(shown.filter(v => v.kind === "param"), sources, d.keys, true));
  fill("facts", valuesTable(shown.filter(v => v.kind === "fact"), sources, d.keys, false));
  fill("journal", d.journal.map(j => el("li", j.created.slice(0, 16) + " — " + j.text)));
}

async function saveParam(v, raw) {
  const num = Number(raw);
  if (raw === "" || !Number.isFinite(num)) return;
  const body = { project, key: v.key, num, unit: v.unit, currency: v.currency, year: v.year, area: v.area };
  const r = await fetch("/api/param", {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  const out = await r.json();
  setStatus(out.ok ? L.saved : out.error);
  await poll();
}

function setStatus(text) {
  document.getElementById("status").textContent = text;
}

async function load() {
  const r = await fetch("/api/data");
  const d = await r.json();
  if (!d.ok) { setStatus(d.error); return; }
  project = d.project.name;
  revision = d.project.revision;
  render(d);
  setStatus(L.updated + new Date().toLocaleTimeString());
}

async function poll() {
  try {
    const r = await fetch("/api/revision");
    const d = await r.json();
    if (!d.ok) { setStatus(d.error); return; }
    if (d.project !== project || d.revision !== revision) await load();
  } catch (e) {
    setStatus(L.offline);
  }
}

poll();
setInterval(poll, 2500);
