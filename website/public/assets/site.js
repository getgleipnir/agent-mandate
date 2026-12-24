// getgleipnir.com home page: videos in view, the 500 wires, the wire ducts,
// the connection list with its mounting plate, and the one long wire.
// Everything is drawn here from numbers, there are no pictures of plates or ducts to load.
(function () {
  "use strict";
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var ui = JSON.parse(document.body.dataset.ui);
  var $ = function (s) { return document.querySelector(s); };
  var all = function (s) { return Array.prototype.slice.call(document.querySelectorAll(s)); };
  var ORANGE = ["#A8420A", "#F26A1B", "#FFB27F"];
  var WIRES = { blue: ["#12266B", "#1F3F9E", "#6E8BE0"], red: ["#74090E", "#BE1E24", "#EE7B7F"], black: ["#050606", "#23282A", "#7B8386"],
                light: ["#2A6C99", "#4E9FD6", "#B4DDF6"], pe: ["#3F7A14", "#79B92B", "#F3E14B"], orange: ORANGE };

  function rnd(seed) { return function () { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }; }
  function near(el, fn, margin) {        // call fn(true/false) as el comes into or leaves view
    new IntersectionObserver(function (es) { es.forEach(function (x) { fn(x.isIntersecting); }); }, { rootMargin: margin || "0px" }).observe(el);
  }
  function fit(canvas) {
    var r = canvas.getBoundingClientRect(), d = Math.min(2, devicePixelRatio || 1), c = canvas.getContext("2d");
    canvas.width = Math.round(r.width * d); canvas.height = Math.round(r.height * d);
    c.setTransform(d, 0, 0, d, 0, 0); c.lineCap = "round";
    return { c: c, w: r.width, h: r.height, d: d };
  }
  function strand(c, path, col, w) {     // a wire: dark edge, colour, a thin line of light
    c.strokeStyle = col[0]; c.lineWidth = w; c.stroke(path);
    c.strokeStyle = col[1]; c.lineWidth = w * 0.74; c.stroke(path);
    c.save(); c.translate(-w * 0.17, -w * 0.12); c.strokeStyle = col[2]; c.lineWidth = Math.max(0.5, w * 0.17); c.stroke(path); c.restore();
  }
  function grad(c, x0, y0, x1, y1, stops) {
    var g = c.createLinearGradient(x0, y0, x1, y1);
    stops.forEach(function (s) { g.addColorStop(s[0], s[1]); });
    return g;
  }

  /* ---------- videos: load near the view, play in view ---------- */
  all("video[data-src]").forEach(function (v) {
    if (calm) { v.controls = !v.closest(".hero"); if (v.controls) v.src = v.dataset.src; return; }
    near(v, function (on) {
      if (on && !v.src) v.src = v.dataset.src;
      if (on) { var p = v.play(); if (p) p.catch(function () { v.controls = true; }); } else v.pause();
    }, "120px");
  });

  var top = $("#top"), menu = $(".menu");
  function bar() { top.classList.toggle("on", scrollY > 40 || menu.open); }
  addEventListener("scroll", bar, { passive: true }); menu.addEventListener("toggle", bar); bar();
  menu.addEventListener("click", function (ev) { if (ev.target.closest("a")) menu.open = false; });
  addEventListener("keydown", function (ev) { if (ev.key === "Escape" && menu.open) { menu.open = false; menu.firstElementChild.focus(); } });

  /* ---------- the whole wire: plays when it is in view, steps jump to their moment ---------- */
  (function () {
    var v = $("[data-film]"), btn = $(".film-btn"), steps = all(".steps li"), AT = [0, 4.6, 10.6, 24.2, 32.2], held = calm, raf = 0;
    function show() {
      var t = v.currentTime;
      if (t >= AT[4] - 0.05 && !v.paused) { v.currentTime = t = 0; }
      steps.forEach(function (li, i) {
        li.classList.toggle("on", t >= AT[i] && (t < AT[i + 1] || i === 3));
        li.firstChild.firstChild.style.setProperty("--p", Math.max(0, Math.min(1, (t - AT[i]) / (AT[i + 1] - AT[i]))));
      });
    }
    function tick() { show(); raf = v.paused ? 0 : requestAnimationFrame(tick); }
    function play() { if (!v.src) v.src = v.dataset.film; var p = v.play(); if (p) p.catch(function () {}); }
    v.addEventListener("play", function () { btn.textContent = btn.dataset.stop; if (!raf) tick(); });
    v.addEventListener("pause", function () { btn.textContent = btn.dataset.play; });
    v.addEventListener("ended", function () { v.currentTime = 0; if (!held) play(); });
    v.addEventListener("seeked", show);
    btn.addEventListener("click", function () { held = !v.paused; if (held) v.pause(); else play(); });
    steps.forEach(function (li, i) {
      li.lastChild.dataset.h = li.firstChild.textContent;
      li.firstChild.addEventListener("click", function () {
        held = false;
        if (!v.src) v.src = v.dataset.film;
        if (v.readyState) v.currentTime = AT[i]; else v.addEventListener("loadedmetadata", function () { v.currentTime = AT[i]; }, { once: true });
        play();
      });
    });
    near(v, function (on) { if (on) { if (!v.src && !calm) { v.preload = "auto"; v.src = v.dataset.film; } } }, "600px 0px");
    new IntersectionObserver(function (es) { es.forEach(function (x) { if (x.intersectionRatio >= 0.45) { if (!held) play(); } else v.pause(); }); }, { threshold: [0, 0.45] }).observe(v);
  })();

  /* ---------- 500 wires ---------- */
  var curtain = (function () {
    var cv = $(".curtain canvas"), N = 500, HOURS = 54, wires, view, back, shown = -1, target = 0, now = 0, raf = 0;
    var elW = $("#n-wire"), elH = $("#n-hour");
    function build() {
      view = fit(cv);
      var W = view.w, rows = W > 900 ? 2 : W > 560 ? 4 : 5, per = N / rows, rh = view.h / rows, p = W / per;
      var duct = Math.min(44, rh * 0.18), strip = Math.min(64, rh * 0.26), r = rnd(77), run = 0, kind = "blue";
      back = document.createElement("canvas"); back.width = cv.width; back.height = cv.height;
      var c = back.getContext("2d"); c.setTransform(view.d, 0, 0, view.d, 0, 0);
      wires = [];
      for (var k = 0; k < rows; k++) {
        var y = k * rh, y1 = y + rh - strip;
        c.fillStyle = grad(c, 0, y + duct, 0, y1, [[0, "#A4AAA7"], [0.25, "#C6CBC7"], [1, "#D9DDD9"]]); c.fillRect(0, y + duct, W, rh - duct);
        c.fillStyle = grad(c, 0, y, 0, y + duct, [[0, "#A9AFAE"], [0.55, "#B9BEBD"], [1, "#8B9291"]]); c.fillRect(0, y, W, duct);
        var tooth = Math.max(9, p * 4);
        for (var x = 0; x < W; x += tooth) { c.fillStyle = "#5E6666"; c.fillRect(x + tooth * 0.64, y + duct * 0.45, tooth * 0.36, duct * 0.55); }
        c.fillStyle = "#7B8280"; c.fillRect(0, y1 - 2, W, 2);
        for (var i = 0; i < per; i++) {
          var tx = i * p, hole = strip * 0.3;
          c.fillStyle = grad(c, tx, 0, tx + p, 0, [[0, "#F2F4F1"], [0.8, "#D9DCD8"], [1, "#969C99"]]); c.fillRect(tx, y1, p, strip);
          c.fillStyle = "#23282A"; c.fillRect(tx + p * 0.18, y1 + hole * 0.45, p * 0.64, hole);
          c.fillStyle = "#F26A1B"; c.fillRect(tx + p * 0.22, y1 + strip * 0.62, p * 0.56, strip * 0.18);
          if (run-- <= 0) { run = 3 + Math.floor(r() * 16); var q = r(); kind = q < 0.56 ? "blue" : q < 0.72 ? "red" : q < 0.86 ? "black" : q < 0.95 ? "light" : "pe"; }
          var last = k === rows - 1 && i === per - 1;
          var sx = (Math.floor((tx + (r() - 0.5) * p * 9) / tooth) + 0.82) * tooth, ex = tx + p / 2, s = y + duct * 0.8, en = y1 + hole;
          var sag = (r() - 0.5) * p * 7, a = new Path2D();
          a.moveTo(sx, s); a.bezierCurveTo(sx + sag, s + (en - s) * 0.42, ex + sag * 0.5, s + (en - s) * 0.6, ex, en);
          wires.push({ a: a, col: last ? ORANGE : WIRES[kind], w: Math.max(1.3, Math.min(6, p * 0.62)) });
        }
      }
      shown = -1; draw();
    }
    function draw() {
      var n = Math.round(now), c = view.c;
      if (n === shown) return;
      if (n < shown || shown < 0) { c.save(); c.setTransform(1, 0, 0, 1, 0, 0); c.drawImage(back, 0, 0); c.restore(); shown = 0; }
      for (var i = shown; i < n; i++) strand(c, wires[i].a, wires[i].col, wires[i].w);
      shown = n;
      elW.textContent = ui.wire + " " + n + " " + ui.of + " " + N;
      elH.textContent = ui.hour + " " + Math.round(n / N * HOURS) + " " + ui.of + " " + HOURS;
    }
    function step() { now += (target - now) * 0.14; if (Math.abs(target - now) < 0.6) now = target; draw(); raf = now === target ? 0 : requestAnimationFrame(step); }
    function scroll() {
      var b = cv.getBoundingClientRect(), v = innerHeight;
      if (b.top > v || b.bottom < 0) return;
      target = Math.round(N * Math.max(0, Math.min(1, (v * 0.92 - b.top) / (v * 0.78))));
      if (!raf) raf = requestAnimationFrame(step);
    }
    if (calm) now = target = N; else addEventListener("scroll", scroll, { passive: true });
    return function () { build(); if (!calm) scroll(); };
  })();

  /* ---------- wire ducts between the sections ---------- */
  var PITCH = 26, GAP = 12;
  function ducts() {
    all(".duct canvas").forEach(function (cv, no) {
      var v = fit(cv), c = v.c, W = v.w, H = v.h, t = 24, r = rnd(31 + no * 97), names = ["blue", "blue", "red", "black", "blue", "light", "pe", "blue", "black"];
      c.fillStyle = grad(c, 0, 0, 0, H, [[0, "#6F7675"], [0.2, "#868D8C"], [0.8, "#949B99"], [1, "#7B8281"]]); c.fillRect(0, 0, W, H);
      for (var i = 0; i < 9; i++) {
        var y = t + 7 + i * (H - 2 * t - 14) / 8, a = new Path2D(); a.moveTo(-10, y);
        for (var x = 0; x < W + 200; x += 200) { var y2 = y + (r() - 0.5) * 11; a.bezierCurveTo(x + 60, y, x + 120, y2, x + 200, y2); y = y2; }
        c.save(); c.shadowColor = "rgba(10,14,16,.45)"; c.shadowBlur = 5; c.shadowOffsetY = 3; c.strokeStyle = WIRES[names[i]][0]; c.lineWidth = 7; c.stroke(a); c.restore();
        strand(c, a, WIRES[names[i]], 7);
      }
      for (var q = -PITCH / 2 + GAP / 2; q < W; q += PITCH) {
        c.fillStyle = grad(c, 0, 0, 0, t, [[0, "#D5D9D6"], [0.75, "#BBC0BE"], [1, "#8F9694"]]); c.fillRect(q, 0, PITCH - GAP, t);
        c.fillStyle = grad(c, 0, H - t, 0, H, [[0, "#DDE1DE"], [0.3, "#C3C8C5"], [1, "#B2B8B5"]]); c.fillRect(q, H - t, PITCH - GAP, t);
      }
    });
  }
  // slots sit at multiples of PITCH (see the loop above)
  function slot(x) { return Math.round(x / PITCH) * PITCH; }

  /* ---------- last terminal strip ---------- */
  var B = 58, endX = 0;
  function strip() {
    var v = fit($("#strip canvas")), c = v.c, W = v.w, H = v.h, r = rnd(5), n = Math.ceil(W / B), goal = Math.round(n * (W > 820 ? 0.62 : 0.6));
    c.fillStyle = grad(c, 0, 96, 0, 172, [[0, "#777D7B"], [0.1, "#EEF0ED"], [0.25, "#8D9391"], [0.35, "#DDE0DD"], [0.7, "#C9CECB"], [0.8, "#7F8583"], [1, "#A9AEAB"]]); c.fillRect(0, 96, W, 76);
    for (var i = 0; i < n; i++) {
      var x = i * B;
      c.fillStyle = grad(c, x, 0, x + B, 0, [[0, "#F6F7F4"], [0.12, "#E6E8E4"], [0.88, "#D8DBD6"], [1, "#A2A7A3"]]); c.fillRect(x, 14, B - 1.5, 240);
      c.fillStyle = "#FBFBF9"; c.fillRect(x + 7, 112, B - 15, 42);
      c.fillStyle = "#14181A"; c.font = "600 21px 'Barlow Semi Condensed',sans-serif"; c.textAlign = "center"; c.fillText(i + 1, x + B / 2 - 1, 141);
      [[44, 70], [224, 172]].forEach(function (y) {
        var g = c.createRadialGradient(x + B / 2, y[0] - 4, 2, x + B / 2, y[0], 18); g.addColorStop(0, "#0E1112"); g.addColorStop(0.7, "#2B3032"); g.addColorStop(1, "#9BA19D");
        c.fillStyle = g; c.beginPath(); c.arc(x + B / 2 - 1, y[0], 17, 0, 7); c.fill();
        c.fillStyle = "#F26A1B"; c.fillRect(x + 16, y[1], B - 34, 18); c.fillStyle = "#8A3506"; c.fillRect(x + 21, y[1] + 7, B - 44, 4);
      });
      if (i === goal) endX = x + B / 2 - 1;
      {
        var a = new Path2D(), cx = x + B / 2 - 1, names = ["blue", "blue", "red", "blue", "black", "light"], col = WIRES[names[Math.floor(r() * 6)]];
        a.moveTo(cx, 226); a.bezierCurveTo(cx, 260, cx + (r() - 0.5) * 30, 270, cx + (r() - 0.5) * 60, H + 12); strand(c, a, col, 13);
      }
    }
  }

  /* ---------- the long wire ---------- */
  var long = (function () {
    var svg = $(".long"), paths = all(".long path"), run = $("#run"), len = 0, now = 0, target = 0, raf = 0, table = [];
    function build() {
      var W = run.clientWidth, H = run.clientHeight, base = run.getBoundingClientRect().top;
      var gut = parseFloat(getComputedStyle($(".list .wrap")).paddingLeft), side = Math.max(0, (W - 1280 - 2 * gut) / 2) + gut / 2;
      var L = Math.max(7, slot(side)), R = Math.min(W - 7, slot(W - side)), x = slot(W * 0.56), pts = [[x, -6]], phone = W < 820;
      if (phone) { L = 9; R = W - 9; }
      all(".duct").forEach(function (d) {
        var y = d.getBoundingClientRect().top - base + 52, to = d.dataset.duct === "left" ? L : R;
        pts.push([x, y], [to, y]); x = to;
      });
      var s = $("#strip").getBoundingClientRect().top - base;
      pts.push([x, s - 34], [endX, s - 34], [endX, s + 42]);
      var rad = 24, d = "M" + pts[0];
      for (var i = 1; i < pts.length - 1; i++) {
        var a = pts[i - 1], b = pts[i], c = pts[i + 1];
        var la = Math.hypot(b[0] - a[0], b[1] - a[1]), lb = Math.hypot(c[0] - b[0], c[1] - b[1]), q = Math.min(rad, la / 2, lb / 2);
        if (!la || !lb) continue;
        d += "L" + (b[0] + (a[0] - b[0]) / la * q) + " " + (b[1] + (a[1] - b[1]) / la * q) + "Q" + b[0] + " " + b[1] + " " + (b[0] + (c[0] - b[0]) / lb * q) + " " + (b[1] + (c[1] - b[1]) / lb * q);
      }
      d += "L" + pts[pts.length - 1];
      svg.setAttribute("viewBox", "0 0 " + W + " " + H);
      paths.forEach(function (p, i) { p.setAttribute("d", d); if (phone) p.style.strokeWidth = [6, 5, 1.2][i]; else p.style.strokeWidth = ""; });
      len = paths[0].getTotalLength(); table = [];
      for (var k = 0; k <= 400; k++) table.push(paths[0].getPointAtLength(len * k / 400).y);
      paths.forEach(function (p) { p.style.strokeDasharray = len; });
      if (calm) { now = target = len; put(); } else { put(); scroll(); }
    }
    function put() { paths.forEach(function (p) { p.style.strokeDashoffset = len - now; }); }
    function step() { now += (target - now) * 0.075; if (Math.abs(target - now) < 1) now = target; put(); raf = now === target ? 0 : requestAnimationFrame(step); }
    function scroll() {
      var y = innerHeight * 0.74 - run.getBoundingClientRect().top, k = 0;
      if (innerHeight + scrollY > document.documentElement.scrollHeight - 160) k = 400; else while (k < 400 && table[k + 1] <= y) k++;
      target = k ? len * k / 400 : 0;
      if (!raf && target !== now) raf = requestAnimationFrame(step);
    }
    if (!calm) addEventListener("scroll", scroll, { passive: true });
    return build;
  })();

  /* ---------- mounting plate and connection list, all in millimetres ---------- */
  (function () {
    var NS = "http://www.w3.org/2000/svg", svg = $("#plate"), body = $("#rows"), H = [30, 215, 400, 570], V = [28, 572], out = "", pins = {};
    function rect(x, y, w, h, fill, extra) { return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="' + h + '" fill="' + fill + '" ' + (extra || "") + "/>"; }
    function text(x, y, s, size, fill) { return '<text x="' + x + '" y="' + y + '" font-size="' + size + '" fill="' + fill + '" text-anchor="middle" font-family="Barlow Semi Condensed,sans-serif" font-weight="600">' + s + "</text>"; }
    function pin(name, x, y, dir) { pins[name] = [x, y, dir]; return '<circle cx="' + x + '" cy="' + y + '" r="3.6" fill="#0E1112" stroke="#8E9592" stroke-width="1"/>'; }
    out += '<defs><linearGradient id="zn" x2="1" y2="1"><stop offset="0" stop-color="#F0F2F0"/><stop offset=".5" stop-color="#DADEDB"/><stop offset="1" stop-color="#C4CAC7"/></linearGradient><filter id="sh" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="1.5" dy="4" stdDeviation="3" flood-color="#14181A" flood-opacity=".38"/></filter></defs>' + rect(0, 0, 600, 600, "url(#zn)");
    [122, 307, 485].forEach(function (y) { out += rect(56, y - 17, 488, 34, "#A9AFAC") + rect(56, y - 14, 488, 5, "#EEF0EE") + rect(56, y + 9, 488, 5, "#7F8583"); });
    var teeth = "", floor = "";
    V.forEach(function (x) { floor += rect(x - 20, 10, 40, 580, "#969C9B"); for (var y = 56; y < 545; y += 12) teeth += rect(x - 20, y, 7, 7, "#C9CECB") + rect(x + 13, y, 7, 7, "#C9CECB"); });
    H.forEach(function (y) { floor += rect(8, y - 20, 584, 40, "#969C9B"); for (var x = 56; x < 542; x += 10) teeth += rect(x, y - 20, 6, 7, "#C9CECB") + rect(x, y + 13, 6, 7, "#C9CECB"); });
    var dev = "", holes = "";
    function box(x, y, w, h, fill, label, col) { dev += rect(x, y, w, h, fill, 'rx="2"') + rect(x + 4, y + h * 0.3, w - 8, h * 0.4, "#fff", 'opacity=".09"') + text(x + w / 2, y + h / 2 + 6, label, 17, col); }
    box(70, 74, 88, 96, "#C9CECB", "G1", "#14181A"); holes += pin("G1:L", 92, 82, -1) + pin("G1:N", 112, 82, -1) + pin("G1:+", 98, 162, 1) + pin("G1:-", 126, 162, 1);
    box(172, 70, 226, 104, "#2A3033", "A1", "#F2F3F0"); holes += pin("A1:L+", 186, 166, 1) + pin("A1:M", 202, 166, 1);
    for (var i = 1; i <= 8; i++) holes += pin("A1:" + i, 220 + i * 18, 166, 1);
    box(414, 80, 44, 84, "#E9EBE8", "F1", "#14181A"); holes += pin("F1:1", 436, 88, -1) + pin("F1:2", 436, 156, 1);
    for (i = 1; i <= 5; i++) { box(76 + (i - 1) * 56, 262, 46, 90, i % 2 ? "#3A4245" : "#333A3D", "K" + i, "#F2F3F0"); holes += pin("K" + i + ":A1", 99 + (i - 1) * 56, 270, -1) + pin("K" + i + ":14", 99 + (i - 1) * 56, 344, 1); }
    for (i = 1; i <= 40; i++) { var tx = 70 + i * 11; dev += rect(tx - 5.2, 452, 10.4, 66, i % 9 === 0 ? "#4E9FD6" : "#EDEFEC", 'stroke="#A9AFAC" stroke-width=".6"') + rect(tx - 3, 470, 6, 5, "#F26A1B") + rect(tx - 3, 495, 6, 5, "#F26A1B"); holes += pin("X1:" + i, tx, i < 5 ? 510 : 460, i < 5 ? 1 : -1); }
    out += '<g filter="url(#sh)">' + floor + "</g><g>" + teeth + '</g><g filter="url(#sh)">' + dev + "</g>" + holes + text(56, 489, "X1", 15, "#14181A");
    out += '<g id="laid-w" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#sh)"></g><g id="grip" opacity="0"><circle r="25" fill="#F4F5F3" stroke="#AEB4B1" stroke-width="1.5"/><circle r="15" fill="#D9DDDA"/><rect x="-13" y="-5" width="10" height="10" rx="1.5" fill="#3A4245"/><rect x="3" y="-5" width="10" height="10" rx="1.5" fill="#3A4245"/></g>';
    svg.innerHTML = out;

    var LIST = [["X1:1", "F1:1", "black"], ["F1:2", "G1:L", "black"], ["X1:2", "G1:N", "black"], ["G1:+", "A1:L+", "blue"], ["G1:-", "A1:M", "blue"],
      ["A1:1", "K1:A1", "blue"], ["A1:2", "K2:A1", "blue"], ["A1:3", "K3:A1", "blue"], ["A1:4", "K4:A1", "blue"], ["A1:5", "K5:A1", "blue"],
      ["K1:14", "X1:10", "red"], ["K2:14", "X1:11", "red"], ["K3:14", "X1:12", "red"], ["K4:14", "X1:13", "red"], ["K5:14", "X1:14", "red"],
      ["A1:6", "X1:28", "blue"], ["A1:7", "X1:29", "blue"], ["A1:8", "X1:30", "blue"]];
    function level(p) { var best = 0; H.forEach(function (y, i) { if ((y - p[1]) * p[2] > 0 && (Math.abs(y - p[1]) < Math.abs(H[best] - p[1]) || (H[best] - p[1]) * p[2] < 0)) best = i; }); return best; }
    function route(w, i) {
      var a = pins[w[0]], b = pins[w[1]], la = level(a), lb = level(b), off = ((i * 5) % 11 - 5) * 2.1, pts = [[a[0], a[1]], [a[0], H[la] + off]];
      if (la !== lb) { var v = Math.abs(a[0] - V[0]) + Math.abs(b[0] - V[0]) < Math.abs(a[0] - V[1]) + Math.abs(b[0] - V[1]) ? V[0] : V[1]; pts.push([v + off, H[la] + off], [v + off, H[lb] + off]); }
      pts.push([b[0], H[lb] + off], [b[0], b[1]]);
      var d = "M" + pts[0];
      for (var k = 1; k < pts.length - 1; k++) {
        var p = pts[k - 1], q = pts[k], n = pts[k + 1], l1 = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, l2 = Math.hypot(n[0] - q[0], n[1] - q[1]) || 1, r = Math.min(9, l1 / 2, l2 / 2);
        d += "L" + (q[0] + (p[0] - q[0]) / l1 * r) + " " + (q[1] + (p[1] - q[1]) / l1 * r) + "Q" + q + " " + (q[0] + (n[0] - q[0]) / l2 * r) + " " + (q[1] + (n[1] - q[1]) / l2 * r);
      }
      return d + "L" + pts[pts.length - 1];
    }
    var holder = $("#laid-w"), grip = $("#grip"), play = $("#play"), info = $("#laid"), scroller = $(".scroller");
    var rows = LIST.map(function (w, i) {
      var g = document.createElementNS(NS, "g"), d = route(w, i), col = WIRES[w[2]];
      g.innerHTML = '<path d="' + d + '" stroke="' + col[0] + '" stroke-width="5"/><path d="' + d + '" stroke="' + col[1] + '" stroke-width="3.8"/><path d="' + d + '" stroke="' + col[2] + '" stroke-width=".8"/>';
      g.style.display = "none"; holder.appendChild(g);
      var ps = Array.prototype.slice.call(g.children), len = ps[0].getTotalLength(), tr = document.createElement("tr");
      tr.innerHTML = '<td><button type="button"><i class="sw"></i>' + (i + 1) + "</button></td><td>" + w[0] + "</td><td>" + w[1] + "</td><td>" + Math.round(len) + " mm</td>";
      tr.querySelector(".sw").style.setProperty("--c", col[1]);
      tr.addEventListener("click", function () { auto(false); lay(i); });
      body.appendChild(tr);
      return { g: g, ps: ps, len: len, tr: tr, done: false };
    });
    var raf = 0, timer = 0, playing = false, cur = -1, seen = false;
    function count() { info.textContent = rows.filter(function (r) { return r.done; }).length + " " + ui.of + " " + rows.length + " " + ui.laid; }
    function finish(r) { r.ps.forEach(function (p) { p.style.strokeDasharray = ""; p.style.strokeDashoffset = ""; }); r.g.style.display = ""; r.done = true; r.tr.classList.add("laid"); count(); }
    function stop() { cancelAnimationFrame(raf); clearTimeout(timer); if (cur >= 0 && !rows[cur].done) finish(rows[cur]); }
    function lay(i) {
      stop();
      rows.forEach(function (r, k) { r.tr.classList.toggle("cur", k === i); });
      var r = rows[i], head = 44, y = r.tr.offsetTop; cur = i; r.done = false; holder.appendChild(r.g);
      if (y - head < scroller.scrollTop || y + 44 > scroller.scrollTop + scroller.clientHeight) scroller.scrollTo({ top: y - scroller.clientHeight / 2, behavior: calm ? "auto" : "smooth" });
      if (calm) { finish(r); return; }
      r.g.style.display = ""; r.ps.forEach(function (p) { p.style.strokeDasharray = r.len; p.style.strokeDashoffset = r.len; });
      var t0 = 0, T = 700 + r.len * 1.9; grip.setAttribute("opacity", 1);
      (function tick(t) {
        if (t) { t0 = t0 || t; var u = Math.min(1, (t - t0) / T), k = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2, at = r.ps[0].getPointAtLength(r.len * k);
          r.ps.forEach(function (p) { p.style.strokeDashoffset = r.len * (1 - k); });
          grip.setAttribute("transform", "translate(" + at.x + " " + at.y + ")");
          if (u === 1) { finish(r); grip.setAttribute("opacity", 0); if (playing) timer = setTimeout(next, 350); return; } }
        raf = requestAnimationFrame(tick);
      })(0);
    }
    function next() { var i = rows.findIndex(function (r) { return !r.done; }); if (i < 0) auto(false); else lay(i); }
    function auto(on) { playing = on; play.textContent = on ? ui.pause : ui.play; play.disabled = false; }
    function clear() { cancelAnimationFrame(raf); clearTimeout(timer); cur = -1; grip.setAttribute("opacity", 0); rows.forEach(function (r) { r.done = false; r.g.style.display = "none"; r.tr.classList.remove("laid", "cur"); }); scroller.scrollTop = 0; count(); }
    play.addEventListener("click", function () {
      if (playing) { auto(false); return; }
      if (rows.every(function (r) { return r.done; })) clear();
      auto(true); if (cur < 0 || rows[cur].done) next();
    });
    $("#reset").addEventListener("click", function () { auto(false); clear(); });
    count(); auto(false);
    if (calm) rows.forEach(finish);
    else near(svg, function (on) { if (on && !seen) { seen = true; auto(true); next(); } else if (!on && playing) auto(false); }, "-25% 0px");
  })();

  /* ---------- mail links: many office computers have no mail program, so the address is copied too ---------- */
  var toast, gone;
  all('a[href^="mailto:"]').forEach(function (a) {
    a.addEventListener("click", function () {
      var mail = a.href.slice(7).split("?")[0];
      if (!navigator.clipboard) return;
      navigator.clipboard.writeText(mail).then(function () {
        if (!toast) { toast = document.createElement("p"); toast.className = "toast"; toast.setAttribute("role", "status"); document.body.appendChild(toast); }
        toast.textContent = ui.copied + ": " + mail; toast.hidden = false;
        clearTimeout(gone); gone = setTimeout(function () { toast.hidden = true; }, 6000);
      }, function () {});
    });
  });

  /* ---------- sizes ---------- */
  var width = 0, high = 0;
  function layout() {
    var w = document.documentElement.clientWidth, h = $("#run").clientHeight;
    if (w !== width) { width = w; curtain(); ducts(); strip(); } else if (h === high) return;
    high = h; long();
  }
  new ResizeObserver(layout).observe($("#run"));
  layout();
  if (document.fonts) document.fonts.ready.then(function () { strip(); long(); });
})();
