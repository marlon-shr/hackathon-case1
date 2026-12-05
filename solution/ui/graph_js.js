// Wissensnetz: alle sichtbaren Konzepte als bewegliches Netz (Canvas, eigene kleine Physik, keine Bibliothek).
// Daten kommen aus ui/graph.py; ein Klick auf einen Punkt meldet die uid an Python (Trigger "picked").
// Zustand (Positionen, Zoom) hängt am Wurzelelement und übersteht damit jeden Streamlit-Rerun.

export default function (component) {
  const { data, parentElement, setTriggerValue } = component;
  let g = parentElement.__kbGraph;
  if (!g) g = parentElement.__kbGraph = create(parentElement);
  g.trigger = setTriggerValue;
  g.update(data || {});
}

function create(root) {
  const wrap = document.createElement("div");
  wrap.className = "g-wrap";
  wrap.innerHTML =
    '<canvas></canvas><div class="g-tip"></div>' +
    '<div class="g-tools">' +
    '<button data-a="in"><svg viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></svg></button>' +
    '<button data-a="out"><svg viewBox="0 0 24 24"><path d="M5 12h14"/></svg></button>' +
    '<button data-a="fit"><svg viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></button>' +
    '<button data-a="shake"><svg viewBox="0 0 24 24"><path d="M20 12a8 8 0 1 1-2.3-5.6M20 4v4.5h-4.5"/></svg></button>' +
    '</div>';
  root.appendChild(wrap);
  const canvas = wrap.querySelector("canvas");
  const tip = wrap.querySelector(".g-tip");
  const ctx = canvas.getContext("2d");

  const S = {
    nodes: [], edges: [], adj: [], byUid: new Map(), pos: new Map(),
    k: 1, tx: 0, ty: 0, alpha: 0, w: 600, h: 600, dpr: 1,
    hover: -1, selected: "", query: "", theme: { colors: {} }, labels: {}, sig: "", touched: false, running: false,
    drag: null, trigger: null, anim: null,
  };

  // ---------------------------------------------------------------- Größe
  function resize() {
    S.dpr = window.devicePixelRatio || 1;
    S.w = wrap.clientWidth || 600;
    canvas.width = S.w * S.dpr;
    canvas.height = S.h * S.dpr;
    canvas.style.width = S.w + "px";
    canvas.style.height = S.h + "px";
    draw();
  }
  new ResizeObserver(resize).observe(wrap);

  // ---------------------------------------------------------------- Daten
  function build(d) {
    const nodes = (d.nodes || []).map((n, i) => {
      const old = S.pos.get(n.uid);
      return { ...n, i, x: old ? old.x : 0, y: old ? old.y : 0, vx: 0, vy: 0, deg: 0, fixed: false, known: !!old };
    });
    const edges = (d.edges || []).filter((e) => nodes[e[0]] && nodes[e[1]]);
    const adj = nodes.map(() => new Set());
    for (const [a, b] of edges) { adj[a].add(b); adj[b].add(a); }
    nodes.forEach((n, i) => { n.deg = adj[i].size; });
    // Startlage: jedes Bundle bekommt seinen Platz auf einem Kreis, Konzepte streuen um ihren Hub
    const bundles = [...new Set(nodes.map((n) => n.bundle))];
    const R = 120 + 26 * bundles.length;
    for (const n of nodes) {
      if (n.known) continue;
      const a = (bundles.indexOf(n.bundle) / bundles.length) * Math.PI * 2;
      const r = n.hub ? 0 : 30 + Math.random() * 90;
      const b = Math.random() * Math.PI * 2;
      n.x = Math.cos(a) * R + Math.cos(b) * r;
      n.y = Math.sin(a) * R + Math.sin(b) * r;
    }
    S.nodes = nodes; S.edges = edges; S.adj = adj;
    S.byUid = new Map(nodes.map((n) => [n.uid, n.i]));
    const fresh = nodes.some((n) => !n.known);
    S.alpha = fresh ? 1 : Math.max(S.alpha, 0.3);
    if (fresh) { S.autoFit = false; for (let t = 0; t < 140; t++) tick(); fit(false); }
  }

  // ---------------------------------------------------------------- Physik (Abstoßung, Federn, Schwerkraft)
  function tick() {
    const N = S.nodes, a = S.alpha;
    if (a < 0.004) return;
    const rep = 900 * a;
    for (let i = 0; i < N.length; i++) {
      const p = N[i];
      for (let j = i + 1; j < N.length; j++) {
        const q = N[j];
        let dx = p.x - q.x, dy = p.y - q.y, d2 = dx * dx + dy * dy;
        if (d2 > 90000) continue;          // weiter als 300 px: kein Einfluss
        if (d2 < 1) { dx = Math.random() - 0.5; dy = Math.random() - 0.5; d2 = 1; }
        const f = rep / d2;
        p.vx += dx * f * 0.05; p.vy += dy * f * 0.05;
        q.vx -= dx * f * 0.05; q.vy -= dy * f * 0.05;
      }
    }
    for (const [ai, bi] of S.edges) {
      const p = N[ai], q = N[bi];
      const dx = q.x - p.x, dy = q.y - p.y, d = Math.sqrt(dx * dx + dy * dy) || 1;
      const len = p.hub || q.hub ? 70 : 38;
      const s = ((d - len) / d) * a * 0.25 / Math.min(p.deg, q.deg || 1);
      p.vx += dx * s; p.vy += dy * s; q.vx -= dx * s; q.vy -= dy * s;
    }
    for (const n of N) {
      n.vx -= n.x * 0.012 * a; n.vy -= n.y * 0.012 * a;
      if (n.fixed) { n.vx = n.vy = 0; continue; }
      n.vx *= 0.55; n.vy *= 0.55;
      n.x += n.vx; n.y += n.vy;
      S.pos.set(n.uid, { x: n.x, y: n.y });
    }
    S.alpha *= 0.985;
  }

  // ---------------------------------------------------------------- Ansicht
  const toScreen = (n) => [n.x * S.k + S.tx, n.y * S.k + S.ty];
  const radius = (n) => (n.hub ? 9 : Math.min(2.6 + Math.sqrt(n.deg) * 0.8, 8));

  function fit(animate = true) {
    if (!S.nodes.length) return;
    let x0 = Infinity, y0 = Infinity, x1 = -Infinity, y1 = -Infinity;
    for (const n of S.nodes) { x0 = Math.min(x0, n.x); y0 = Math.min(y0, n.y); x1 = Math.max(x1, n.x); y1 = Math.max(y1, n.y); }
    const k = Math.min(S.w / (x1 - x0 + 80), S.h / (y1 - y0 + 80), 2.5);
    const tx = S.w / 2 - ((x0 + x1) / 2) * k, ty = S.h / 2 - ((y0 + y1) / 2) * k;
    animate ? moveTo(k, tx, ty) : Object.assign(S, { k, tx, ty });
  }

  function moveTo(k, tx, ty) {
    const from = { k: S.k, tx: S.tx, ty: S.ty }, t0 = performance.now();
    S.anim = (now) => {
      const p = Math.min((now - t0) / 420, 1), e = 1 - Math.pow(1 - p, 3);
      S.k = from.k + (k - from.k) * e; S.tx = from.tx + (tx - from.tx) * e; S.ty = from.ty + (ty - from.ty) * e;
      if (p >= 1) S.anim = null;
    };
    start();
  }

  function focusOn(i) {
    const n = S.nodes[i], k = Math.max(S.k, 1.4);
    moveTo(k, S.w / 2 - n.x * k, S.h / 2 - n.y * k);
  }

  function zoomAt(f, cx, cy) {
    const k = Math.min(Math.max(S.k * f, 0.15), 6);
    S.tx = cx - ((cx - S.tx) * k) / S.k; S.ty = cy - ((cy - S.ty) * k) / S.k; S.k = k;
    draw();
  }

  // ---------------------------------------------------------------- Zeichnen
  function draw() {
    const T = S.theme, N = S.nodes;
    ctx.setTransform(S.dpr, 0, 0, S.dpr, 0, 0);
    ctx.clearRect(0, 0, S.w, S.h);
    if (!N.length) return;
    const sel = S.byUid.has(S.selected) ? S.byUid.get(S.selected) : -1;
    const focus = S.hover >= 0 ? S.hover : sel;
    const near = focus >= 0 ? S.adj[focus] : null;
    const q = S.query;
    const match = (n) => !q || n.title.toLowerCase().includes(q) || n.uid.toLowerCase().includes(q);

    ctx.lineWidth = 1;
    ctx.strokeStyle = T.edge;
    ctx.beginPath();
    for (const [a, b] of S.edges) {
      if (focus >= 0 && (a === focus || b === focus)) continue;
      const [x1, y1] = toScreen(N[a]), [x2, y2] = toScreen(N[b]);
      ctx.moveTo(x1, y1); ctx.lineTo(x2, y2);
    }
    ctx.globalAlpha = focus >= 0 || q ? 0.35 : 1;
    ctx.stroke();
    ctx.globalAlpha = 1;
    if (focus >= 0) {
      ctx.strokeStyle = T.accent; ctx.lineWidth = 1.4; ctx.beginPath();
      const [fx, fy] = toScreen(N[focus]);
      for (const b of near) { const [x, y] = toScreen(N[b]); ctx.moveTo(fx, fy); ctx.lineTo(x, y); }
      ctx.stroke();
    }

    const labels = [];
    for (const n of N) {
      const [x, y] = toScreen(n);
      if (x < -20 || y < -20 || x > S.w + 20 || y > S.h + 20) continue;
      const lit = (focus < 0 || n.i === focus || near.has(n.i)) && match(n);
      const r = radius(n) * Math.max(Math.min(S.k, 1.8), 0.7);
      ctx.globalAlpha = lit ? 1 : 0.18;
      if (n.i === sel) {   // Ring mit Luft: Hintergrundfläche verdeckt die Kanten zwischen Punkt und Ring
        ctx.globalAlpha = 1; ctx.fillStyle = T.halo;
        ctx.beginPath(); ctx.arc(x, y, r + 8, 0, Math.PI * 2); ctx.fill();
        ctx.strokeStyle = T.accent; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(x, y, r + 7, 0, Math.PI * 2); ctx.stroke();
      }
      ctx.fillStyle = T.colors[n.bundle] || T.node;
      ctx.beginPath(); ctx.arc(x, y, r, 0, Math.PI * 2); ctx.fill();
      const show = n.hub || n.i === focus || n.i === sel || (near && near.has(n.i) && near.size < 40)
        || (q && match(n)) || S.k > 2.2;
      if (show && lit) labels.push([n, x, y, r]);
    }
    ctx.globalAlpha = 1;
    ctx.textAlign = "center"; ctx.textBaseline = "top";
    for (const [n, x, y, r0] of labels) {
      const r = n.i === sel ? r0 + 9 : r0;   // Beschriftung unter den Auswahlring
      const strong = n.hub || n.i === focus || n.i === sel;
      ctx.font = (strong ? "600 " : "400 ") + (n.hub ? 13 : 11.5) + "px -apple-system, 'SF Pro Text', Inter, sans-serif";
      const text = n.title.length > 42 ? n.title.slice(0, 40) + "…" : n.title;
      ctx.lineWidth = 3.5; ctx.strokeStyle = T.halo; ctx.strokeText(text, x, y + r + 4);
      ctx.fillStyle = strong ? T.text : T.muted; ctx.fillText(text, x, y + r + 4);
    }
  }

  // ---------------------------------------------------------------- Schleife (stoppt, wenn alles ruht)
  function loop(now) {
    if (!canvas.isConnected) { S.running = false; return; }
    if (S.alpha >= 0.004) tick();
    if (S.anim) S.anim(now);
    if (!S.touched && !S.autoFit && S.alpha < 0.05) { S.autoFit = true; fit(); }
    draw();
    if (S.alpha >= 0.004 || S.anim || S.drag) requestAnimationFrame(loop);
    else S.running = false;
  }
  function start() { if (!S.running) { S.running = true; requestAnimationFrame(loop); } }

  // ---------------------------------------------------------------- Maus und Touch
  function pick(cx, cy) {
    let best = -1, bd = Infinity;
    for (const n of S.nodes) {
      const [x, y] = toScreen(n), d = (x - cx) ** 2 + (y - cy) ** 2;
      const r = radius(n) * Math.max(Math.min(S.k, 1.8), 0.7) + 5;
      if (d < r * r && d < bd) { bd = d; best = n.i; }
    }
    return best;
  }
  const local = (e) => { const b = canvas.getBoundingClientRect(); return [e.clientX - b.left, e.clientY - b.top]; };

  canvas.addEventListener("pointerdown", (e) => {
    const [x, y] = local(e), i = pick(x, y);
    canvas.setPointerCapture(e.pointerId);
    S.touched = true;
    S.drag = { i, x, y, tx: S.tx, ty: S.ty, moved: false };
    if (i >= 0) { S.nodes[i].fixed = true; }
    start();
  });
  canvas.addEventListener("pointermove", (e) => {
    const [x, y] = local(e);
    if (S.drag) {
      const d = S.drag;
      if (Math.abs(x - d.x) + Math.abs(y - d.y) > 3) d.moved = true;
      if (d.i >= 0 && d.moved) {
        const n = S.nodes[d.i];
        n.x = (x - S.tx) / S.k; n.y = (y - S.ty) / S.k;
        S.alpha = Math.max(S.alpha, 0.25);
      } else if (d.i < 0) { S.tx = d.tx + x - d.x; S.ty = d.ty + y - d.y; }
      draw();
      return;
    }
    const h = pick(x, y);
    if (h !== S.hover) { S.hover = h; canvas.style.cursor = h >= 0 ? "pointer" : "grab"; draw(); }
    if (h >= 0) {
      const n = S.nodes[h];
      tip.textContent = "";
      const b = document.createElement("b"); b.textContent = n.title;
      const L = S.labels, s = document.createElement("span");
      s.textContent = n.hub ? (L.bundle || "Bundle") : `${n.bundle} · ${n.type || L.concept || ""}`;
      tip.append(b, s);
      tip.style.transform = `translate(${Math.min(x + 14, S.w - 260)}px, ${y + 14}px)`;
      tip.classList.add("on");
    } else tip.classList.remove("on");
  });
  const end = (e) => {
    const d = S.drag; S.drag = null;
    if (!d) return;
    if (d.i >= 0) S.nodes[d.i].fixed = false;
    if (!d.moved && d.i >= 0 && S.trigger) {
      S.selected = S.nodes[d.i].uid;
      draw();
      S.trigger("picked", S.selected);
    }
  };
  canvas.addEventListener("pointerup", end);
  canvas.addEventListener("pointercancel", end);
  canvas.addEventListener("pointerleave", () => { if (!S.drag) { S.hover = -1; tip.classList.remove("on"); draw(); } });
  canvas.addEventListener("wheel", (e) => {
    e.preventDefault(); S.touched = true;
    const [x, y] = local(e);
    zoomAt(Math.exp(-e.deltaY * 0.0015), x, y);
  }, { passive: false });
  canvas.addEventListener("dblclick", () => fit());
  wrap.querySelector(".g-tools").addEventListener("click", (e) => {
    const a = e.target.closest("button")?.dataset.a;
    S.touched = true;
    if (a === "in") zoomAt(1.3, S.w / 2, S.h / 2);
    if (a === "out") zoomAt(1 / 1.3, S.w / 2, S.h / 2);
    if (a === "fit") fit();
    if (a === "shake") { for (const n of S.nodes) { n.x += (Math.random() - 0.5) * 60; n.y += (Math.random() - 0.5) * 60; } S.alpha = 1; S.touched = false; S.autoFit = false; start(); }
  });

  // ---------------------------------------------------------------- Aufruf bei jedem Rerun
  // Farben nur aus style.css (Tokens erben in die Komponente hinein): eine Quelle für hell und dunkel
  function readTheme(d) {
    const cs = getComputedStyle(wrap), v = (name, fb) => (cs.getPropertyValue(name).trim() || fb);
    const colors = {};
    for (const [b, name] of Object.entries(d.colors || {})) colors[b] = v(name, "#888");
    S.theme = { colors, text: v("--text", "#1F1F1F"), muted: v("--muted", "#5F6368"), halo: v("--panel", "#FFF"),
      accent: v("--accent", "#0966E8"), edge: v("--g-edge", "rgba(128,128,128,.2)"), node: v("--muted", "#888") };
  }

  return {
    get trigger() { return S.trigger; },
    set trigger(f) { S.trigger = f; },
    update(d) {
      readTheme(d);
      S.labels = d.labels || {};
      for (const b of wrap.querySelectorAll(".g-tools button")) {
        const label = S.labels[b.dataset.a] || "";
        b.title = label; b.setAttribute("aria-label", label);
      }
      S.h = d.height || 620;
      wrap.style.height = S.h + "px";
      const sig = d.sig || String((d.nodes || []).length);
      if (sig !== S.sig) { S.sig = sig; S.focusN = undefined; resize(); build(d); }   // neue Daten: Auswahl neu übernehmen
      S.query = String(d.query || "").trim().toLowerCase();
      // Auswahl aus Python (Link im Detailbereich, erster Aufbau) nur bei neuem Zähler übernehmen:
      // eigene Klicks kennt das Netz schon, ein älterer Wert aus dem Rerun darf sie nicht überschreiben.
      const f = d.focus || {};
      if (f.n !== S.focusN) {
        S.focusN = f.n;
        S.selected = f.uid || "";
        if (S.byUid.has(S.selected)) focusOn(S.byUid.get(S.selected));
      }
      resize();
      start();
    },
  };
}
