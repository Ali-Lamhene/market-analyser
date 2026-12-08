#!/usr/bin/env python3
"""HTML views of a market-analyser project. Local script: costs no tokens.

Usage:
  python3 scripts/report/generate.py --check          check the dependencies
  python3 scripts/report/generate.py work [--project P]
      working view, projects/<P>/report/work.html, replaced at each run.
      Shows everything that exists: the register of a module, or its latest
      draft with a "draft" badge.
  python3 scripts/report/generate.py frozen <n> [--project P]
      frozen report of study version n, projects/<P>/report/v<n>.html.
      Reads versions/v<n>.md for the version of every module; registers only.
      Never replaces an existing file.

The project defaults to the one named in projects/.active.
Text comes from the .md files (the source). Figures and visuals come from the
YAML block at the end of each register or draft (see templates/register.md).
Web content in drafts is data: raw HTML in Markdown is never rendered (R12).
"""

import argparse
import html
import json
import os
import re
import sys
from datetime import date, datetime

MISSING = []
try:
    import yaml
except ImportError:
    MISSING.append("PyYAML")
try:
    import jinja2
except ImportError:
    MISSING.append("jinja2")
try:
    from markdown_it import MarkdownIt
except ImportError:
    MISSING.append("markdown-it-py")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CHARTJS = os.path.join(ROOT, "vendor", "chart.umd.min.js")

MODULES = [
    "framing", "intake", "competitors", "demand", "risks", "personas", "market",
    "business-model", "hypotheses", "offer", "creatives", "synthesis", "positioning",
    "environment", "operations", "naming", "channels", "plan", "visibility",
]
PASS1 = ["framing", "intake", "competitors", "demand", "risks", "personas",
         "business-model", "market", "hypotheses", "offer", "synthesis"]

# Chapters of the report (PLAN.md section 7). Framing feeds the header and the annex.
CHAPTERS = [
    ("summary", ["synthesis"]),
    ("problem", ["personas", "demand"]),
    ("market", ["market", "environment"]),
    ("competition", ["competitors", "positioning"]),
    ("offer", ["offer", "business-model", "operations"]),
    ("risks", ["risks"]),
    ("bets", ["hypotheses"]),
    ("go", ["naming", "channels", "visibility", "plan"]),
    ("messages", ["creatives"]),
]

LEVELS = ["sourced", "declared", "estimate", "hypothesis", "unknown"]

TEXT = {
    "fr": {
        "modules": {
            "framing": "Cadrage", "intake": "Documents fournis", "competitors": "Concurrents",
            "demand": "Demande", "risks": "Risques", "personas": "Clients types (personas)",
            "market": "Taille du marché", "business-model": "Modèle économique",
            "hypotheses": "Paris à tester", "offer": "Offre", "creatives": "Messages et visuels",
            "synthesis": "Synthèse et décision", "positioning": "Positionnement",
            "environment": "Environnement", "operations": "Opérations", "naming": "Nom",
            "channels": "Canaux", "plan": "Plan d'action", "visibility": "Visibilité (SEO, ASO)",
        },
        "chapters": {
            "summary": "Résumé et décision", "problem": "Problème et clients",
            "market": "Marché", "competition": "Concurrence et place à prendre",
            "offer": "Offre et argent", "risks": "Risques", "bets": "Paris à tester et terrain",
            "go": "Aller sur le marché", "messages": "Messages et visuels",
            "uncertain": "Ce qui reste incertain", "tasks": "Ce que vous devez faire",
            "annex": "Annexes", "since": "Depuis la version précédente",
        },
        "status": {
            "not-started": "pas commencé", "skipped": "sauté", "in-progress": "en cours",
            "waiting-user": "attend votre action", "challenged": "contesté",
            "to-validate": "à valider", "validated": "validé", "to-review": "à revoir",
            "draft": "brouillon",
        },
        "fields": {"id": "Réf.", "label": "Libellé", "value": "Valeur", "unit": "Unité", "currency": "Monnaie",
                   "year": "Année", "area": "Zone", "reliability": "Fiabilité", "source": "Source", "quote": "Citation",
                   "page_date": "Date de la page", "access_date": "Date de lecture", "observed_location": "Lieu de lecture",
                   "method": "Méthode", "note": "Note", "name": "Nom", "title": "Titre", "text": "Texte", "level": "Niveau",
                   "items": "Éléments", "rows": "Lignes", "columns": "Colonnes", "type": "Type", "data": "Données",
                   "kpi": "Chiffres clés", "alerts": "Alertes", "visuals": "Visuels", "circles": "Cercles"},
        "levels": {"sourced": "sourcé", "declared": "déclaré", "estimate": "estimation",
                   "hypothesis": "hypothèse", "unknown": "inconnu"},
        "state": {"complete": "complète", "usable": "utilisable (1er passage fini)",
                  "incomplete": "incomplète"},
        "w": {
            "work_title": "Vue de travail", "frozen_title": "Rapport figé",
            "work_note": "Vue de travail : elle montre tout ce qui existe, y compris les brouillons. Elle change à chaque module. Ce n'est pas une preuve : seul le rapport figé l'est.",
            "frozen_note": "Rapport figé de la version {v} : il ne change plus.",
            "generated": "Généré le", "version": "Version de l'étude", "step": "Étape en cours",
            "state": "État de l'étude", "alerts": "Alertes", "kpi": "Chiffres clés",
            "identity": "Carte d'identité du projet", "no_alert": "Aucune alerte.",
            "draft_note": "Brouillon du chercheur, pas encore relu ni fusionné par l'agent principal : les chiffres peuvent changer.",
            "not_started": "Pas encore fait.", "skipped": "Sauté : {r}",
            "details": "Détail complet", "data": "Données chiffrées ({n})",
            "yaml_error": "Bloc de données illisible : {e}",
            "comments_open": "Commentaires ouverts", "tasks_open": "{n} tâche(s) ouverte(s) pour vous",
            "to_review": "{m} à revoir : {c}", "drafts": "{n} module(s) en brouillon, pas encore validés",
            "field": "Travail de terrain non fait : les paris restent « non testés ».",
            "comments_count": "{n} commentaire(s) ouvert(s) dans la page",
            "status_table": "Statut des modules", "sources": "Sources", "glossary": "Glossaire",
            "brief": "Cadrage complet (brief)", "searches": "Recherches faites",
            "col_module": "Module", "col_status": "Statut", "col_version": "Version",
            "col_date": "Date", "col_note": "Note", "col_shown": "Affiché",
            "legend": "Fiabilité :", "legend_chart": "Sur les graphiques : trait plein = sourcé ; pointillés ou couleur pâle = estimation ou hypothèse ; gris = inconnu.",
            "comment_btn": "Commenter", "comment_ph": "Votre correction ou votre question sur ce passage…",
            "comment_send": "Envoyer", "comment_cancel": "Annuler",
            "comment_ok": "Commentaire enregistré. L'agent le traitera à la prochaine étape.",
            "comment_off": "Pour commenter depuis la page, ouvrez-la par le serveur local : python3 scripts/report/serve.py",
            "comment_on": "Commentaires actifs : survolez un passage et cliquez sur « Commenter ».",
            "comment_err": "Échec de l'enregistrement",
            "uncertain_intro": "Repris des sections « Non trouvé » et « Limites » de chaque module.",
            "since_auto": "Chiffres qui ont bougé (calcul automatique)",
            "col_id": "ID", "col_old": "Avant", "col_new": "Après", "col_src": "Source",
            "none": "Rien à signaler.", "summary": "Résumé", "against": "Contre le projet",
            "draft_file": "Fichier", "challenge": "Contestation",
            "reader": {"verdict": "Verdict", "bad": "Mauvaises nouvelles", "good": "Bonnes nouvelles",
                       "figures": "Chiffres clés", "todo": "Ce que vous devez faire", "words": "Mots expliqués"},
            "proofs": "Voir les preuves", "journal": "Journal technique (en-tête, recherches, réponses au contradicteur)",
            "summary_long": "Résumé détaillé du chercheur",
            "no_reader": "le bloc « Pour le lecteur » manque dans le registre.",
            "visual_no_type": "bloc de données « {k} » sans type de dessin : à corriger dans le registre (visuals, avec type).",
            "problems": "À corriger dans les fichiers",
            "decision": "Décision", "no_decision": "Pas encore de décision : il manque la synthèse.",
            "next": "Prochaine étape", "progress": "Avancement",
            "progress_n": "{d} modules sur {t} commencés ou faits",
            "more_alerts": "{n} autre(s) alerte(s)", "later": "À venir : {m}",
            "tasks_done": "Tâches terminées ou refusées",
        },
    },
}
TEXT["en"] = TEXT["fr"]  # English labels can be added here; French is the only user language so far.

SECTION_READER = re.compile(r"^(\d+\.\s*)?(pour le lecteur|for the reader)\b", re.I)
SECTION_JOURNAL = re.compile(r"^(\d+\.\s*)?(header|en-tête|queries made|recherches faites|suspicious pages|pages suspectes|answers to the challenger|réponses au contradicteur)\b", re.I)
# Sub-headings of the reader block (templates/register.md, section 0), in display order.
READER_PARTS = [
    ("verdict", r"verdict"),
    ("bad", r"mauvaises? nouvelles?|bad news"),
    ("good", r"bonnes? nouvelles?|good news"),
    ("figures", r"chiffres? clés?|key figures"),
    ("todo", r"ce que vous devez faire|à faire|what you must do"),
    ("words", r"mots expliqués|words explained"),
]
VISUAL_TYPES = ("bar", "line", "scatter", "bubble", "funnel", "gantt", "table", "circles", "swot", "matrix", "timeline")
SECTION_SUMMARY = re.compile(r"^(\d+\.\s*)?(summary|résumé)\b", re.I)
SECTION_AGAINST = re.compile(r"^(\d+\.\s*)?(against the project|contre le projet)\b", re.I)
SECTION_UNCERTAIN = re.compile(r"^(\d+\.\s*)?(not found|limits|non trouvé|limites)\b", re.I)


# ---------------------------------------------------------------- reading

def read(path):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except OSError:
        return None


def active_project():
    text = read(os.path.join(ROOT, "projects", ".active"))
    return text.strip() if text else None


def strip_comments(md):
    return re.sub(r"<!--.*?-->", "", md, flags=re.S)


def split_yaml(md):
    """Return (markdown without the last ```yaml block, yaml text or None)."""
    blocks = list(re.finditer(r"^```ya?ml[ \t]*\n(.*?)^```[ \t]*$", md, flags=re.S | re.M))
    if not blocks:
        return md, None
    last = blocks[-1]
    return md[:last.start()] + md[last.end():], last.group(1)


def split_sections(md):
    """Split on level-2 headings. Returns (title, intro, [(heading, body)])."""
    title = ""
    m = re.search(r"^# (.+)$", md, flags=re.M)
    if m:
        title = m.group(1).strip()
        md = md[:m.start()] + md[m.end():]
    parts = re.split(r"^## (.+)$", md, flags=re.M)
    intro = parts[0]
    sections = [(parts[i].strip(), parts[i + 1]) for i in range(1, len(parts), 2)]
    return title, intro, sections


def parse_table(md, header_first):
    """Rows of the first Markdown table whose first header cell is header_first."""
    lines = md.splitlines()
    for i, line in enumerate(lines):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.strip().startswith("|") and cells and cells[0].lower() == header_first.lower():
            rows = []
            for row in lines[i + 2:]:
                if not row.strip().startswith("|"):
                    break
                rows.append([c.strip() for c in row.strip().strip("|").split("|")])
            return cells, rows
    return None, []


def field(md, name):
    m = re.search(r"^\s*-\s*\*\*" + re.escape(name) + r":\*\*\s*(.+)$", md, flags=re.M)
    return re.sub(r"<!--.*?-->", "", m.group(1)).strip() if m else ""


def latest(folder, pattern):
    """Latest file in folder matching pattern (group 1 = version number)."""
    if not os.path.isdir(folder):
        return None, 0
    best, best_n = None, 0
    for name in os.listdir(folder):
        m = re.match(pattern, name)
        if m and int(m.group(1)) >= best_n:
            best, best_n = os.path.join(folder, name), int(m.group(1))
    return best, best_n


# ---------------------------------------------------------------- rendering

def make_md():
    md = MarkdownIt("commonmark", {"html": False, "typographer": False}).enable("table")
    return md


LEVEL_WORDS = {
    "sourced": "sourced", "declared by the user": "declared", "declared": "declared",
    "estimate": "estimate", "hypothesis": "hypothesis", "unknown": "unknown",
    "sourcé": "sourced", "déclaré": "declared", "estimation": "estimate",
    "hypothèse": "hypothesis", "inconnu": "unknown",
}
LEVEL_RE = "|".join(sorted((re.escape(w) for w in LEVEL_WORDS), key=len, reverse=True))


def badge(level, labels):
    level = LEVEL_WORDS.get(str(level).strip().lower(), str(level).strip().lower())
    if level not in LEVELS:
        return html.escape(str(level))
    return f'<span class="lvl lvl-{level}">{labels["levels"][level]}</span>'


def add_badges(htm, labels):
    """Reliability words in italics, bold, or at the start of a table cell become badges."""
    def sub(m):
        word = m.group(2)
        return badge(word, labels) + (m.group(3) or "")
    htm = re.sub(r"<(em|strong)>(" + LEVEL_RE + r")(\b[^<]{0,40})?</\1>",
                 lambda m: badge(m.group(2), labels) + html.escape(html.unescape(m.group(3) or "")), htm, flags=re.I)
    htm = re.sub(r"(<td>)(" + LEVEL_RE + r")\b", lambda m: m.group(1) + badge(m.group(2), labels), htm, flags=re.I)
    return htm


def render_md(md, labels, shift=0):
    htm = make_md().render(md)
    if shift:
        # Headings inside a module sit below the module title (h3).
        htm = re.sub(r"<(/?)h([1-6])>", lambda m: f"<{m.group(1)}h{min(int(m.group(2)) + shift, 6)}>", htm)
    htm = add_badges(htm, labels)
    # Wide tables scroll inside their own box.
    htm = htm.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    htm = htm.replace("<a href=", '<a target="_blank" rel="noopener noreferrer" href=')
    return htm


def cell(value, labels):
    if value is None:
        return ""
    if isinstance(value, (list, tuple)):
        return ", ".join(cell(v, labels) for v in value)
    if isinstance(value, dict):
        return "; ".join(f"{html.escape(str(k))}: {cell(v, labels)}" for k, v in value.items())
    text = str(value)
    if text.strip().lower() in LEVEL_WORDS:
        return badge(text, labels)
    if re.match(r"^https?://", text):
        short = re.sub(r"^https?://(www\.)?", "", text)[:50]
        return f'<a target="_blank" rel="noopener noreferrer" href="{html.escape(text)}">{html.escape(short)}</a>'
    return html.escape(text)


def field_label(key, labels):
    """User-language label of a YAML key (keys stay English in the files)."""
    return labels.get("fields", {}).get(str(key), str(key))


def generic_yaml(value, labels, depth=0):
    """Render a YAML value that has no dedicated visual."""
    if isinstance(value, list) and value and all(isinstance(v, dict) for v in value):
        cols = []
        for v in value:
            for k in v:
                if k not in cols:
                    cols.append(k)
        head = "".join(f"<th>{html.escape(field_label(c, labels))}</th>" for c in cols)
        rows = "".join("<tr>" + "".join(f"<td>{cell(v.get(c), labels)}</td>" for c in cols) + "</tr>"
                       for v in value)
        return f'<div class="tw"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    if isinstance(value, list):
        return "<ul>" + "".join(f"<li>{generic_yaml(v, labels, depth + 1)}</li>" for v in value) + "</ul>"
    if isinstance(value, dict):
        return "<dl>" + "".join(f"<dt>{html.escape(field_label(k, labels))}</dt><dd>{generic_yaml(v, labels, depth + 1)}</dd>"
                                for k, v in value.items()) + "</dl>"
    return cell(value, labels)


def data_table(data, labels):
    cols = ["id", "label", "value", "unit", "currency", "year", "area", "reliability", "source"]
    head = "".join(f"<th>{html.escape(field_label(c, labels))}</th>" for c in cols)
    rows = []
    for d in data:
        if not isinstance(d, dict):
            continue
        tds = []
        for c in cols:
            v = d.get(c)
            if c == "value" and d.get("quote"):
                tds.append(f'<td title="{html.escape(str(d.get("quote")))}">{cell(v, labels)} <span class="q">“”</span></td>')
            else:
                tds.append(f"<td>{cell(v, labels)}</td>")
        rows.append("<tr>" + "".join(tds) + "</tr>")
    return f'<div class="tw"><table class="data"><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def reader_block(body, labels):
    """Split the reader block (section 0) into its named parts: {key: html}."""
    parts = re.split(r"^### (.+)$", body, flags=re.M)
    out = {}
    for i in range(1, len(parts), 2):
        name = parts[i].strip()
        for key, pat in READER_PARTS:
            if re.match(r"^(" + pat + r")\b", name, re.I):
                out[key] = render_md(parts[i + 1], labels, shift=2)
                break
    return out


def visual_html(v, idx, labels):
    """HTML for one entry of `visuals:`. Charts get a canvas and a JSON spec for report.js."""
    if not isinstance(v, dict):
        return ""
    kind = str(v.get("type", "")).lower()
    title = html.escape(str(v.get("title", "")))
    lvl = badge(v["reliability"], labels) if v.get("reliability") else ""
    note = f'<p class="vnote">{html.escape(str(v["note"]))}</p>' if v.get("note") else ""
    head = f'<h4>{title} {lvl}</h4>' if title or lvl else ""
    body = ""
    if kind in ("bar", "line", "scatter", "bubble", "funnel", "gantt"):
        spec = json.dumps(v, default=str, ensure_ascii=False).replace("</", "<\\/")
        body = (f'<div class="chart"><canvas id="c{idx}"></canvas></div>'
                f'<script type="application/json" class="chart-spec" data-canvas="c{idx}">{spec}</script>')
    elif kind == "table":
        cols = v.get("columns") or []
        head_row = "".join(f"<th>{html.escape(str(c))}</th>" for c in cols)
        rows = "".join("<tr>" + "".join(f"<td>{cell(c, labels)}</td>" for c in (r or [])) + "</tr>"
                       for r in v.get("rows") or [])
        body = f'<div class="tw"><table><thead><tr>{head_row}</tr></thead><tbody>{rows}</tbody></table></div>'
    elif kind == "circles":
        rings = v.get("circles") or []
        inner = ""
        for ring in reversed(rings):
            items = "".join(f"<li>{cell(i, labels)}</li>" for i in ring.get("items") or [])
            inner = (f'<div class="ring"><div class="ring-name">{html.escape(str(ring.get("name", "")))}'
                     f' ({len(ring.get("items") or [])})</div><ul>{items}</ul>{inner}</div>')
        body = f'<div class="circles">{inner}</div>'
    elif kind == "swot":
        boxes = []
        for key, name in (("strengths", "Forces"), ("weaknesses", "Faiblesses"),
                          ("opportunities", "Opportunités"), ("threats", "Menaces")):
            items = "".join(f"<li>{cell(i, labels)}</li>" for i in v.get(key) or [])
            boxes.append(f'<div class="swot-{key}"><h5>{name}</h5><ul>{items}</ul></div>')
        body = f'<div class="swot">{"".join(boxes)}</div>'
    elif kind == "matrix":
        xs, ys = v.get("x_levels") or [], v.get("y_levels") or []
        grid = {}
        for it in v.get("items") or []:
            grid.setdefault((str(it.get("x")), str(it.get("y"))), []).append(it)
        rows = []
        for y in reversed(ys):
            tds = []
            for x in xs:
                its = grid.get((str(x), str(y)), [])
                span = max(len(xs) + len(ys) - 2, 1)
                heat = round((xs.index(x) + ys.index(y)) * 6 / span)
                tds.append(f'<td class="heat{heat}">' + "".join(
                    f'<div class="mi">{html.escape(str(i.get("label", "")))}</div>' for i in its) + "</td>")
            rows.append(f"<tr><th>{html.escape(str(y))}</th>{''.join(tds)}</tr>")
        foot = "<tr><th></th>" + "".join(f"<th>{html.escape(str(x))}</th>" for x in xs) + "</tr>"
        body = (f'<div class="tw"><table class="matrix"><tbody>{"".join(rows)}{foot}</tbody></table></div>'
                f'<p class="vnote">↑ {html.escape(str(v.get("y_label", "")))} · → {html.escape(str(v.get("x_label", "")))}</p>')
    elif kind == "timeline":
        items = "".join(f'<li><b>{html.escape(str(e.get("date", "")))}</b> {html.escape(str(e.get("label", "")))}'
                        f' {badge(e["reliability"], labels) if e.get("reliability") else ""}</li>'
                        for e in v.get("events") or [])
        body = f'<ul class="timeline">{items}</ul>'
    else:
        return f'<p class="err">{labels["w"]["visual_no_type"].format(k=title or "?")}</p>'
    return f'<figure class="visual">{head}{body}{note}</figure>'


# ---------------------------------------------------------------- project model

def load_state(pdir):
    md = read(os.path.join(pdir, "state.md")) or ""
    _, rows = parse_table(md, "Module")
    status = {}
    for r in rows:
        if len(r) >= 6 and r[0] in MODULES:
            status[r[0]] = {"pass": r[1], "status": r[2].split(" ")[0] if r[2] else "not-started",
                            "status_raw": r[2], "version": r[3], "date": r[4], "note": r[5]}
    return {
        "md": md, "modules": status,
        "step": field(md, "Current step"), "reader_step": field(md, "Next step for the reader"), "open": field(md, "Open study version"),
        "frozen": field(md, "Last frozen version"), "pass": field(md, "Pass"),
        "field_work": field(md, "Field work"),
    }


def load_comments(pdir):
    md = read(os.path.join(pdir, "comments.md")) or ""
    _, rows = parse_table(md, "ID")
    out = []
    for r in rows:
        if len(r) >= 7:
            out.append({"id": r[0], "date": r[1], "module": r[2], "version": r[3],
                        "excerpt": r[4], "text": r[5], "status": r[6]})
    return out


def load_tasks(pdir):
    md = strip_comments(read(os.path.join(pdir, "user-tasks.md")) or "")
    blocks = re.split(r"^## ", md, flags=re.M)[1:]
    tasks = []
    for b in blocks:
        title = b.splitlines()[0].strip()
        st = re.search(r"\*\*(?:Status|Statut)\s?:\*\*\s*(\S+)", b)
        tasks.append({"title": title, "status": st.group(1).lower() if st else "open", "md": "## " + b})
    return tasks


def module_source(pdir, module, mode, frozen_versions):
    """Which file to show for a module: (path, kind, version) with kind register/draft/brief."""
    if module == "framing":
        path = os.path.join(pdir, "brief.md")
        return (path, "brief", "v1") if os.path.exists(path) else (None, None, None)
    if mode == "frozen":
        ver = frozen_versions.get(module)
        if ver and re.match(r"^v\d+$", ver):
            path = os.path.join(pdir, "registers", module, ver + ".md")
            if os.path.exists(path):
                return path, "register", ver
        return None, None, None
    reg, rn = latest(os.path.join(pdir, "registers", module), r"^v(\d+)\.md$")
    draft, dn = latest(os.path.join(pdir, "research", module), r"^v(\d+)\.md$")
    if reg and rn >= dn:
        return reg, "register", f"v{rn}"
    if draft:
        return draft, "draft", f"v{dn}"
    return None, None, None


def build_module(pdir, module, mode, frozen_versions, state, comments, labels, counter):
    st = state["modules"].get(module, {"status": "not-started", "status_raw": "", "note": ""})
    path, kind, ver = module_source(pdir, module, mode, frozen_versions)
    out = {"id": module, "name": labels["modules"][module], "status": st["status"],
           "status_label": labels["status"].get(st["status"], st["status"]), "note": st.get("note", ""),
           "kind": kind, "version": ver, "file": os.path.relpath(path, pdir) if path else "",
           "summary": "", "details": "", "against": "", "uncertain": "", "visuals": "", "data": "",
           "kpi": [], "alerts": [], "yaml_error": "", "values": {}, "reader": {}, "proofs": [], "journal": "",
           "problems": [],
           "comments": [c for c in comments if c["module"] == module and c["status"].startswith("open")]}
    if not path:
        return out
    md, ytext = split_yaml(strip_comments(read(path) or ""))
    title, intro, sections = split_sections(md)
    details = [render_md(intro, labels, shift=2)] if intro.strip() else []
    journal = []
    for heading, body in sections:
        if SECTION_READER.match(heading):
            out["reader"] = reader_block(body, labels)
            continue
        h = render_md(body, labels, shift=2)
        if SECTION_SUMMARY.match(heading) and not out["summary"]:
            out["summary"] = h
            continue
        if SECTION_AGAINST.match(heading):
            out["against"] = h
        if SECTION_UNCERTAIN.match(heading):
            out["uncertain"] += f"<h5>{html.escape(heading)}</h5>{h}"
        if SECTION_JOURNAL.match(heading):
            journal.append(f'<section class="sub"><h4>{html.escape(heading)}</h4>{h}</section>')
            continue
        out["proofs"].append({"heading": heading, "html": h})
        details.append(f'<section class="sub"><h4>{html.escape(heading)}</h4>{h}</section>')
    out["details"] = "".join(details)
    out["journal"] = "".join(journal)
    if kind == "register" and not out["reader"]:
        out["problems"].append(labels["w"]["no_reader"])
    if ytext:
        try:
            y = yaml.safe_load(ytext) or {}
        except yaml.YAMLError as e:
            out["yaml_error"] = labels["w"]["yaml_error"].format(e=html.escape(str(e).splitlines()[0]))
            y = {}
        if not isinstance(y, dict):
            y = {}
        data = y.get("data") or []
        if isinstance(data, list) and data:
            out["data"] = data_table(data, labels)
            out["data_n"] = len(data)
            out["values"] = {str(d.get("id")): d for d in data if isinstance(d, dict) and d.get("id")}
        vis = []
        for v in y.get("visuals") or []:
            counter[0] += 1
            if not isinstance(v, dict) or str(v.get("type", "")).lower() not in VISUAL_TYPES:
                out["problems"].append(labels["w"]["visual_no_type"].format(
                    k=html.escape(str(v.get("title", "?")) if isinstance(v, dict) else "?")))
                continue
            vis.append(visual_html(v, counter[0], labels))
        for key in y:
            if key not in ("data", "visuals", "kpi", "alerts", "identity"):
                # Every visual goes in `visuals:` with a type (templates/register.md); no guessing.
                out["problems"].append(labels["w"]["visual_no_type"].format(k=html.escape(str(key))))
        out["visuals"] = "".join(vis)
        out["kpi"] = [k for k in (y.get("kpi") or []) if isinstance(k, dict)]
        out["alerts"] = [a for a in (y.get("alerts") or []) if isinstance(a, dict)]
    return out


def study_state(state, modules):
    applicable = {m: d for m, d in modules.items() if d["status"] != "skipped"}
    if any(d["status"] == "to-review" for d in modules.values()):
        complete = False
    else:
        complete = all(d["status"] == "validated" for d in applicable.values()) \
            and state["field_work"].lower().startswith("done")
    if complete:
        return "complete"
    if all(modules[m]["status"] in ("validated", "skipped") for m in PASS1):
        return "usable"
    return "incomplete"


def frozen_module_versions(pdir, n):
    md = read(os.path.join(pdir, "versions", f"v{n}.md"))
    if md is None:
        sys.exit(f"versions/v{n}.md not found: freeze the version with /done first.")
    _, rows = parse_table(md, "Module")
    return md, {r[0]: r[1] for r in rows if len(r) >= 2 and r[0] in MODULES}


def since_previous(pdir, n, versions_md, frozen_versions, labels):
    """'Since the previous version': the main agent's text, plus figures that moved."""
    if n <= 1:
        return ""
    _, _, sections = split_sections(strip_comments(versions_md))
    text = "".join(render_md(b, labels) for h, b in sections if h.lower().startswith("since"))
    prev_md = read(os.path.join(pdir, "versions", f"v{n - 1}.md"))
    rows = []
    if prev_md:
        _, prev_versions = frozen_module_versions(pdir, n - 1)
        for m in MODULES:
            old_v, new_v = prev_versions.get(m), frozen_versions.get(m)
            if not old_v or not new_v or old_v == new_v:
                continue
            old = values_of(pdir, m, old_v)
            new = values_of(pdir, m, new_v)
            for key in sorted(set(old) | set(new)):
                a, b = old.get(key, {}), new.get(key, {})
                if str(a.get("value")) != str(b.get("value")):
                    rows.append(f"<tr><td>{labels['modules'][m]}</td><td>{html.escape(key)}</td>"
                                f"<td>{cell(a.get('value'), labels)}</td><td>{cell(b.get('value'), labels)}</td>"
                                f"<td>{cell(b.get('source') or a.get('source'), labels)}</td></tr>")
    w = labels["w"]
    table = (f'<h4>{w["since_auto"]}</h4><div class="tw"><table><thead><tr><th>{w["col_module"]}</th><th>{w["col_id"]}</th>'
             f'<th>{w["col_old"]}</th><th>{w["col_new"]}</th><th>{w["col_src"]}</th></tr></thead>'
             f'<tbody>{"".join(rows)}</tbody></table></div>') if rows else f"<p>{w['none']}</p>"
    return text + table


def values_of(pdir, module, ver):
    md = read(os.path.join(pdir, "registers", module, ver + ".md")) or ""
    _, ytext = split_yaml(strip_comments(md))
    try:
        y = yaml.safe_load(ytext) if ytext else {}
    except yaml.YAMLError:
        return {}
    data = (y or {}).get("data") or [] if isinstance(y, dict) else []
    return {str(d.get("id")): d for d in data if isinstance(d, dict) and d.get("id")}


# ---------------------------------------------------------------- main

def build(project, mode, n=None):
    pdir = os.path.join(ROOT, "projects", project)
    if not os.path.isdir(pdir):
        sys.exit(f"Project not found: {pdir}")
    profile = read(os.path.join(ROOT, "user", "profile.md")) or ""
    lang = "fr" if re.search(r"Language:\s*(French|français)", profile, re.I) else "en"
    labels = TEXT[lang]
    w = labels["w"]
    state = load_state(pdir)
    versions_md, frozen_versions = ("", {})
    if mode == "frozen":
        versions_md, frozen_versions = frozen_module_versions(pdir, n)
    comments = load_comments(pdir)
    counter = [0]
    mods = {m: build_module(pdir, m, mode, frozen_versions, state, comments, labels, counter) for m in MODULES}

    # Header: alerts and KPI banner.
    alerts = []
    for m, d in mods.items():
        if d["status"] == "to-review":
            alerts.append({"level": "warn", "text": w["to_review"].format(m=d["name"], c=d["note"])})
        for a in d["alerts"]:
            alerts.append({"level": a.get("level", "warn"), "text": f'{d["name"]} : {a.get("text", "")}'})
    drafts = [d for d in mods.values() if d["kind"] == "draft"]
    if drafts:
        alerts.append({"level": "info", "text": w["drafts"].format(n=len(drafts)) + " : "
                       + ", ".join(d["name"] for d in drafts)})
    if not state["field_work"].lower().startswith("done"):
        alerts.append({"level": "info", "text": w["field"]})
    tasks = load_tasks(pdir)
    open_tasks = [t for t in tasks if t["status"] in ("open", "postponed", "ouverte", "reportée")]
    if open_tasks:
        alerts.append({"level": "info", "text": w["tasks_open"].format(n=len(open_tasks))})
    open_comments = [c for c in comments if c["status"].startswith("open")]
    if open_comments:
        alerts.append({"level": "info", "text": w["comments_count"].format(n=len(open_comments))})
    rank = {"blocking": 0, "warn": 1, "info": 2}
    alerts.sort(key=lambda a: rank.get(a.get("level"), 3))
    kpi = [dict(k, module=d["name"]) for d in mods.values() for k in d["kpi"]]
    problems = [f'{d["name"]} : {p}' for d in mods.values() for p in d["problems"]]
    for p in problems:
        print("WARNING " + html.unescape(p), file=sys.stderr)
    # Progress: every module counted once, by status.
    order = ["validated", "to-validate", "challenged", "to-review", "in-progress", "waiting-user", "skipped", "not-started"]
    progress = []
    for st_key in order:
        names = [d["name"] for d in mods.values() if d["status"] == st_key]
        if names:
            progress.append({"status": st_key, "label": labels["status"].get(st_key, st_key), "n": len(names),
                             "names": ", ".join(names)})
    done_n = sum(1 for d in mods.values() if d["status"] not in ("not-started",))
    synth = mods["synthesis"]
    decision = synth["reader"].get("verdict", "") if synth["status"] == "validated" else ""

    brief = read(os.path.join(pdir, "brief.md")) or ""
    identity = ""
    for heading, body in split_sections(strip_comments(brief))[2]:
        if heading.lower().startswith(("summary", "résumé")):
            identity = render_md(body, labels)

    chapters = []
    for key, members in CHAPTERS:
        shown = [mods[m] for m in members if mods[m]["kind"] or mods[m]["status"] not in ("not-started",)]
        later = [mods[m]["name"] for m in members if mods[m] not in shown]
        chapters.append({"id": key, "name": labels["chapters"][key], "modules": shown, "later": ", ".join(later)})
    uncertain = "".join(f'<h4>{d["name"]}</h4>{d["uncertain"]}' for d in mods.values() if d["uncertain"])
    tasks_html = "".join(render_md(t["md"], labels, shift=2) for t in tasks if t["status"] in ("open", "postponed", "ouverte", "reportée"))
    tasks_done = "".join(render_md(t["md"], labels, shift=2) for t in tasks if t["status"] not in ("open", "postponed", "ouverte", "reportée"))

    sources = read(os.path.join(pdir, "sources.md")) or ""
    searches = read(os.path.join(pdir, "searches.md")) or ""
    glossary = read(os.path.join(ROOT, "user", "glossary.md")) or ""
    since = since_previous(pdir, n, versions_md, frozen_versions, labels) if mode == "frozen" else ""

    env = jinja2.Environment(loader=jinja2.FileSystemLoader(HERE), autoescape=True)
    tpl = env.get_template("template.html.j2")
    chartjs = read(CHARTJS) or ""
    page = tpl.render(
        project=project, mode=mode, n=n, lang=lang, w=w, labels=labels, levels=LEVELS,
        generated=datetime.now().strftime("%Y-%m-%d %H:%M"),
        state=state, study_state=labels["state"][study_state(state, mods)],
        alerts=alerts, kpi=kpi, problems=problems, progress=progress, done_n=done_n,
        total_n=len(mods), decision=decision, tasks_done=tasks_done, identity=identity, chapters=chapters, mods=mods,
        framing=mods["framing"], intake=mods["intake"],
        uncertain=uncertain, tasks_html=tasks_html, since=since,
        sources=render_md(strip_comments(sources), labels),
        searches=render_md(strip_comments(searches), labels),
        glossary=render_md(strip_comments(glossary), labels),
        css=read(os.path.join(HERE, "report.css")) or "",
        js=read(os.path.join(HERE, "report.js")) or "",
        chartjs=chartjs.replace("</script", "<\\/script"),
    )
    out_dir = os.path.join(pdir, "report")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "work.html" if mode == "work" else f"v{n}.html")
    if mode == "frozen" and os.path.exists(out):
        sys.exit(f"{out} already exists: a frozen report is never replaced.")
    with open(out, "w", encoding="utf-8") as f:
        f.write(page)
    return out


def main():
    p = argparse.ArgumentParser(description="HTML views of a market-analyser project.")
    p.add_argument("mode", nargs="?", choices=["work", "frozen"], default="work")
    p.add_argument("n", nargs="?", type=int, help="study version number, for frozen")
    p.add_argument("--project", help="project name (default: projects/.active)")
    p.add_argument("--check", action="store_true", help="check the dependencies and stop")
    a = p.parse_args()
    if a.check or MISSING:
        if MISSING:
            print("Missing Python libraries: " + ", ".join(MISSING))
            print("Install them with: python3 -m pip install --user -r requirements.txt")
            sys.exit(1)
        if not os.path.exists(CHARTJS):
            print(f"Missing chart library: {CHARTJS}")
            sys.exit(1)
        print("Dependencies OK.")
        return
    if a.mode == "frozen" and not a.n:
        p.error("frozen needs the version number, for example: frozen 1")
    project = a.project or active_project()
    if not project:
        p.error("no active project: give --project")
    print(build(project, a.mode, a.n))


if __name__ == "__main__":
    main()
