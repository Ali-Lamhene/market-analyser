/* market-analyser report: charts (Chart.js) and comments through the local server. */
(function () {
  "use strict";
  var T = JSON.parse(document.getElementById("i18n").textContent);
  var LEVEL_COLOR = { sourced: "#1a7f37", declared: "#2f5bd3", estimate: "#9a6700", hypothesis: "#8250df", unknown: "#8c959f" };
  var PALETTE = ["#2f5bd3", "#1a7f37", "#9a6700", "#8250df", "#cf222e", "#0a7ea4", "#bc4c00"];

  function alpha(hex, a) {
    var n = parseInt(hex.slice(1), 16);
    return "rgba(" + (n >> 16) + "," + ((n >> 8) & 255) + "," + (n & 255) + "," + a + ")";
  }
  // Estimates and hypotheses must not look like facts: lighter fill, dashed border.
  function styleFor(level, base) {
    var c = base || LEVEL_COLOR[level] || PALETTE[0];
    if (level === "unknown") c = LEVEL_COLOR.unknown;
    var weak = level === "estimate" || level === "hypothesis" || level === "unknown";
    return { color: c, fill: alpha(c, weak ? 0.25 : 0.75), dash: weak ? [6, 4] : [] };
  }
  function levelName(l) { return l ? " (" + (T.levels[l] || l) + ")" : ""; }

  function chartConfig(s) {
    var type = (s.type || "").toLowerCase();
    var unit = s.unit ? " " + s.unit : "";
    var opts = { responsive: true, maintainAspectRatio: false, plugins: { legend: { position: "bottom" } }, scales: {} };
    if (type === "bar" || type === "line") {
      var datasets = (s.series || []).map(function (se, i) {
        var st = styleFor(se.reliability, PALETTE[i % PALETTE.length]);
        var pts = se.reliabilities || [];
        return {
          label: (se.name || "") + levelName(se.reliability), data: se.values || [], type: type,
          borderColor: st.color, borderDash: st.dash, borderWidth: 2,
          backgroundColor: pts.length ? pts.map(function (l) { return styleFor(l, st.color).fill; }) : st.fill,
          tension: 0.2
        };
      });
      if (s.target && s.target.value !== undefined) {
        datasets.push({ label: s.target.label || "target", type: "line", data: (s.labels || []).map(function () { return s.target.value; }),
          borderColor: "#cf222e", borderDash: [4, 4], pointRadius: 0, borderWidth: 2, fill: false });
      }
      opts.scales.y = { beginAtZero: true, title: { display: !!(s.y_label || s.unit), text: s.y_label || s.unit } };
      if (s.x_label) opts.scales.x = { title: { display: true, text: s.x_label } };
      return { type: type, data: { labels: s.labels || [], datasets: datasets }, options: opts };
    }
    if (type === "scatter" || type === "bubble") {
      var pts = s.points || [];
      var ds = {
        label: s.title || "", data: pts.map(function (p) { return { x: p.x, y: p.y, r: type === "bubble" ? (p.size || 6) : 6, label: p.label, level: p.reliability }; }),
        backgroundColor: pts.map(function (p) { return styleFor(p.reliability).fill; }),
        borderColor: pts.map(function (p) { return styleFor(p.reliability).color; }), borderWidth: 2
      };
      opts.plugins.legend.display = false;
      opts.plugins.tooltip = { callbacks: { label: function (c) { var r = c.raw; return r.label + " (" + r.x + ", " + r.y + ")" + levelName(r.level); } } };
      // Margin around the points so that dots and their names are never cut at the edges.
      opts.layout = { padding: { top: 20, right: 60 } };
      opts.scales.x = { title: { display: true, text: s.x_label || "" }, min: s.x_min, max: s.x_max, grace: "15%" };
      opts.scales.y = { title: { display: true, text: s.y_label || "" }, min: s.y_min, max: s.y_max, grace: "15%" };
      return { type: "bubble", data: { datasets: [ds] }, options: opts, plugins: [pointLabels] };
    }
    if (type === "funnel") {
      var steps = s.steps || [];
      opts.indexAxis = "y"; opts.plugins.legend.display = false;
      opts.plugins.tooltip = { callbacks: { label: function (c) { return c.raw + unit + levelName(steps[c.dataIndex].reliability); } } };
      return { type: "bar", data: { labels: steps.map(function (x) { return x.label; }), datasets: [{
        data: steps.map(function (x) { return x.value; }),
        backgroundColor: steps.map(function (x) { return styleFor(x.reliability, PALETTE[0]).fill; }),
        borderColor: steps.map(function (x) { return styleFor(x.reliability, PALETTE[0]).color; }), borderWidth: 2 }] }, options: opts };
    }
    if (type === "gantt") {
      var tasks = s.tasks || [];
      var day = 864e5;
      var t0 = Math.min.apply(null, tasks.map(function (t) { return Date.parse(t.start); }));
      opts.indexAxis = "y"; opts.plugins.legend.display = false;
      var fmt = function (v) { return new Date(t0 + v * day).toISOString().slice(0, 10); };
      opts.scales.x = { ticks: { callback: fmt } };
      opts.plugins.tooltip = { callbacks: { label: function (c) { return fmt(c.raw[0]) + " → " + fmt(c.raw[1]); } } };
      return { type: "bar", data: { labels: tasks.map(function (t) { return t.label; }), datasets: [{
        data: tasks.map(function (t) { return [(Date.parse(t.start) - t0) / day, (Date.parse(t.end) - t0) / day]; }),
        backgroundColor: tasks.map(function (t, i) { return alpha(PALETTE[i % PALETTE.length], 0.7); }) }] }, options: opts };
    }
    return null;
  }
  // Writes each point's name next to it on scatter and bubble charts.
  var pointLabels = { id: "pointLabels", afterDatasetsDraw: function (chart) {
    var ctx = chart.ctx; ctx.save(); ctx.font = "12px system-ui"; ctx.fillStyle = "#1f2328";
    chart.data.datasets.forEach(function (ds, i) {
      chart.getDatasetMeta(i).data.forEach(function (el, j) { var r = ds.data[j]; if (r && r.label) ctx.fillText(r.label, el.x + 8, el.y - 6); });
    });
    ctx.restore();
  } };

  if (window.Chart) {
    document.querySelectorAll("script.chart-spec").forEach(function (el) {
      try {
        var cfg = chartConfig(JSON.parse(el.textContent));
        var canvas = document.getElementById(el.dataset.canvas);
        if (cfg && canvas) new Chart(canvas, cfg);
      } catch (e) { console.error("chart", e); }
    });
  }

  // Before printing, open every detail so the PDF holds everything.
  window.addEventListener("beforeprint", function () { document.querySelectorAll("details").forEach(function (d) { d.open = true; }); });

  // ------------------------------------------------------------ comments
  var banner = document.getElementById("cm-banner");
  if (location.protocol !== "http:") { banner.textContent = T.off; return; }
  fetch("/api/ping").then(function (r) { return r.ok ? r.json() : null; }).then(function (ok) {
    if (!ok) { banner.textContent = T.off; return; }
    banner.textContent = T.on;
    document.body.classList.add("cm-on");
    enableComments();
  }).catch(function () { banner.textContent = T.off; });

  function enableComments() {
    var btn = document.createElement("button");
    btn.className = "cm-btn"; btn.type = "button"; btn.textContent = T.btn;
    var current = null;
    document.querySelectorAll(".c p, .c li, .c tr, .c h4").forEach(function (el) {
      el.addEventListener("mouseenter", function () {
        if (el.closest(".cm-form")) return;
        current = el;
        var host = el.tagName === "TR" ? el.lastElementChild : el;
        host.classList.add("cm-target"); host.appendChild(btn);
      });
    });
    btn.addEventListener("click", function (ev) { ev.stopPropagation(); if (current) openForm(current); });
  }

  function openForm(el) {
    var old = document.querySelector(".cm-form"); if (old) old.remove();
    var section = el.closest("[data-module]");
    var excerpt = el.textContent.replace(T.btn, "").replace(/\s+/g, " ").trim().slice(0, 160);
    var form = document.createElement("div"); form.className = "cm-form";
    var quote = document.createElement("div"); quote.className = "muted"; quote.textContent = "« " + excerpt + " »";
    var ta = document.createElement("textarea"); ta.placeholder = T.ph; ta.maxLength = 4000;
    var send = document.createElement("button"); send.type = "button"; send.textContent = T.send;
    var cancel = document.createElement("button"); cancel.type = "button"; cancel.textContent = T.cancel;
    form.append(quote, ta, send, cancel);
    var anchor = el.tagName === "TR" ? el.closest(".tw") : el;
    anchor.insertAdjacentElement("afterend", form); ta.focus();
    cancel.onclick = function () { form.remove(); };
    send.onclick = function () {
      if (!ta.value.trim()) return;
      send.disabled = true;
      fetch("/api/comment", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({
        module: section ? section.dataset.module : "general", version: section ? section.dataset.version : "",
        excerpt: excerpt, text: ta.value.trim() }) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (res) {
          if (!res.ok) throw new Error(res.j.error || "error");
          form.innerHTML = ""; var ok = document.createElement("p"); ok.className = "cm-ok";
          ok.textContent = T.ok + " (" + res.j.id + ")"; form.appendChild(ok);
        })
        .catch(function (e) { send.disabled = false; alertBox(form, T.err + " : " + e.message); });
    };
  }
  function alertBox(form, text) { var p = document.createElement("p"); p.className = "err"; p.textContent = text; form.appendChild(p); }
})();
