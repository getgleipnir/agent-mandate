// getgleipnir.com: the wiring film that follows the scroll position, plus two small effects.
// Uses GSAP + ScrollTrigger (assets/vendor). Without them, without JS, with reduced motion
// or in data-saver mode the page shows the plain list of steps instead.
(function () {
  "use strict";
  var calm = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var saver = navigator.connection && navigator.connection.saveData;
  if (calm || saver) return;

  function film(box) {
    var phone = window.matchMedia("(max-width: 760px)").matches;
    var count = phone ? 72 : 144, dir = "/assets/film/" + (phone ? "m/" : "d/");
    var canvas = box.querySelector("canvas"), ctx = canvas.getContext("2d");
    var steps = box.querySelectorAll(".steps li"), bars = box.querySelectorAll(".film-bar i");
    var pics = new Array(count), state = { f: 0 }, shown = -1, step = -1;
    canvas.width = phone ? 720 : 1280; canvas.height = phone ? 540 : 720;

    function nearest(i) {           // the closest picture that has already arrived
      for (var d = 0; d < count; d++) {
        if (pics[i - d]) return i - d;
        if (pics[i + d]) return i + d;
      }
      return -1;
    }
    function draw() {
      var i = nearest(Math.round(state.f));
      if (i >= 0 && i !== shown) { ctx.drawImage(pics[i], 0, 0); shown = i; }
    }
    function follow() {
      var p = state.f / (count - 1) * steps.length, s = Math.min(steps.length - 1, Math.floor(p));
      bars.forEach(function (b, i) { b.style.transform = "scaleX(" + Math.max(0, Math.min(1, p - i)) + ")"; });
      if (s !== step) { step = s; steps.forEach(function (li, i) { li.classList.toggle("on", i === s); }); }
      draw();
    }
    // every 8th picture first, then the gaps; six at a time
    var order = [], seen = {};
    [8, 4, 2, 1].forEach(function (g) { for (var i = 0; i < count; i += g) if (!seen[i]) { seen[i] = 1; order.push(i); } });
    function next() {
      if (!order.length) return;
      var i = order.shift(), im = new Image();
      im.onload = function () { im.decode().catch(function () {}).then(function () { pics[i] = im; draw(); next(); }); };
      im.onerror = next;
      im.src = dir + ("00" + i).slice(-3) + ".webp";
    }
    ScrollTrigger.create({ trigger: box, start: "top 200%", once: true, onEnter: function () { for (var k = 0; k < 6; k++) next(); } });
    gsap.to(state, { f: count - 1, ease: "none", onUpdate: follow, scrollTrigger: { trigger: box, start: "top top", end: "bottom bottom", scrub: 0.5 } });
    follow();
  }

  function counters() {
    document.querySelectorAll(".stats b").forEach(function (b) {
      var node = b.firstChild, m = node && node.nodeType === 3 && node.nodeValue.match(/^(\D*)(\d+)([.,]\d+)?$/);
      if (!m) return;
      var end = parseFloat(m[2] + (m[3] || "").replace(",", ".")), sep = m[3] ? m[3][0] : "", text = node.nodeValue, v = { n: 0 };
      gsap.to(v, { n: end, duration: 1.4, ease: "power2.out", scrollTrigger: { trigger: b, start: "top 88%", once: true },
        onUpdate: function () { node.nodeValue = m[1] + (sep ? v.n.toFixed(1).replace(".", sep) : Math.round(v.n)); },
        onComplete: function () { node.nodeValue = text; } });
    });
  }

  function script(src, ok, fail) {
    var el = document.createElement("script");
    el.src = src; el.onload = ok; el.onerror = fail;
    document.head.appendChild(el);
  }

  document.addEventListener("DOMContentLoaded", function () {
    var box = document.getElementById("film");
    if (box) box.classList.add("film-on");       // reserve the height now, so nothing jumps later
    function plain() { if (box) box.classList.remove("film-on"); }
    function start() {
      gsap.registerPlugin(ScrollTrigger);
      ScrollTrigger.config({ ignoreMobileResize: true });
      if (box) film(box);
      counters();
      if (document.querySelector(".hero-media")) gsap.to(".hero-media", { yPercent: 14, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
    }
    // the library comes after the page itself, so it does not slow down the first view
    function load() { script("/assets/vendor/gsap.min.js", function () { script("/assets/vendor/ScrollTrigger.min.js", start, plain); }, plain); }
    if (document.readyState === "complete") load(); else window.addEventListener("load", load, { once: true });
  });
})();
