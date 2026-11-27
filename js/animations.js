/* GSAP motion layer. Everything degrades to fully visible content if GSAP is missing or motion is reduced. */
(function () {
  var root = document.documentElement, G = (window.GJU = window.GJU || {});
  var reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  function showAll() { root.classList.add("no-anim"); var p = document.getElementById("preloader"); if (p) p.style.display = "none"; window.__gjuReady = true; }
  if (!window.gsap || reduced) { showAll(); splitAll(true); document.addEventListener("gju:lang", function () { splitAll(true); }); return; }
  var gsap = window.gsap, ST = window.ScrollTrigger; if (ST) gsap.registerPlugin(ST);
  var desktop = matchMedia("(min-width:901px)").matches;

  /* ---- word splitting (own implementation: SplitText is not on cdnjs) ---- */
  function splitAll(final) {
    document.querySelectorAll("[data-split]").forEach(function (el) {
      var txt = el.textContent.trim(); if (!txt) return;
      el.setAttribute("aria-label", txt);
      el.innerHTML = txt.split(/\s+/).map(function (w) { return '<span class="w" aria-hidden="true"><span class="wi">' + w.replace(/&/g, "&amp;").replace(/</g, "&lt;") + "</span></span>"; }).join(" ");
    });
  }
  splitAll();
  function srOnlyCleanup() {}

  /* ---- Footer brand signature: letter-by-letter ---- */
  var seg = window.Intl && Intl.Segmenter ? new Intl.Segmenter(undefined, { granularity: "grapheme" }) : null;
  function splitBrand() {
    document.querySelectorAll("[data-brand]").forEach(function (el) {
      var txt = el.textContent.trim(); if (!txt) return; el.setAttribute("aria-label", txt);
      el.innerHTML = txt.split(/\s+/).map(function (w) {
        var parts = seg ? Array.from(seg.segment(w), function (x) { return x.segment; }) : w.split("");
        return '<span class="bw" aria-hidden="true">' + parts.map(function (c) { return '<span class="bl">' + c + "</span>"; }).join("") + "</span>";
      }).join(" ");
    });
  }
  splitBrand();

  /* ---- Lenis ---- */
  if (window.Lenis && ST) {
    var lenis = new Lenis({ duration: 1.1, smoothWheel: true });
    G.lenis = lenis; lenis.on("scroll", ST.update);
    gsap.ticker.add(function (t) { lenis.raf(t * 1000); }); gsap.ticker.lagSmoothing(0);
    document.addEventListener("click", function (e) {
      var a = e.target.closest('a[href^="#"]'); if (!a || a.getAttribute("href").length < 2) return;
      var t = document.querySelector(a.getAttribute("href")); if (t) { e.preventDefault(); lenis.scrollTo(t, { offset: -70 }); }
    });
  }

  /* ---- Scroll animations (created once the page is revealed) ---- */
  var scrollInit = false;
  function initScroll() {
    if (scrollInit || !ST) return; scrollInit = true;
    document.querySelectorAll("[data-split]:not(.hl)").forEach(function (h) {
      if (h.closest(".hero") || h.tagName === "H1") return;
      gsap.from(h.querySelectorAll(".wi"), { yPercent: 115, duration: 1, ease: "power4.out", stagger: .05, scrollTrigger: { trigger: h, start: "top 88%", once: true } });
    });
    ST.batch("[data-reveal]", { start: "top 90%", once: true, onEnter: function (b) { gsap.to(b, { opacity: 1, y: 0, duration: 1, ease: "power3.out", stagger: .12, overwrite: true, onComplete: function () { b.forEach(function (el) { el.classList.add("in"); gsap.set(el, { clearProps: "opacity,transform" }); }); } }); } });
    document.querySelectorAll(".reveal-img").forEach(function (el) {
      var img = el.querySelector("img");
      gsap.fromTo(el, { clipPath: "inset(0 0 100% 0)" }, { clipPath: "inset(0 0 0% 0)", duration: 1.4, ease: "power4.inOut", clearProps: "clipPath", scrollTrigger: { trigger: el, start: "top 88%", once: true } });
      if (img) gsap.to(img, { scale: 1, duration: 1.8, ease: "power3.out", scrollTrigger: { trigger: el, start: "top 88%", once: true } });
    });
    document.querySelectorAll("[data-parallax]").forEach(function (el) {
      var n = parseFloat(el.getAttribute("data-parallax")) || 1;
      gsap.fromTo(el, { yPercent: -6 * n }, { yPercent: 6 * n, ease: "none", scrollTrigger: { trigger: el, start: "top bottom", end: "bottom top", scrub: true } });
    });
    if (document.querySelector(".hero__media")) {
      gsap.to(".hero__media", { yPercent: -5, ease: "none", scrollTrigger: { trigger: ".hero", start: "top top", end: "bottom top", scrub: true } });
      if (matchMedia("(hover:hover) and (pointer:fine)").matches) {
        var hero = document.querySelector(".hero"), qx = gsap.quickTo(".hero__pic", "x", { duration: .9, ease: "power3.out" }), qy = gsap.quickTo(".hero__pic", "y", { duration: .9, ease: "power3.out" }),
            rx = gsap.quickTo(".hero__ring", "x", { duration: 1.2, ease: "power3.out" });
        hero.addEventListener("mousemove", function (e) { var r = hero.getBoundingClientRect(), nx = (e.clientX - r.left) / r.width - .5, ny = (e.clientY - r.top) / r.height - .5; qx(nx * -16); qy(ny * -10); rx(nx * 22); });
      }
    }
    document.querySelectorAll("[data-count]").forEach(function (el) {
      var end = parseInt(el.getAttribute("data-count"), 10), o = { v: 0 };
      ST.create({ trigger: el, start: "top 90%", once: true, onEnter: function () { gsap.to(o, { v: end, duration: 1.6, ease: "power2.out", onUpdate: function () { el.textContent = Math.round(o.v); } }); } });
    });
    var fb = document.querySelector(".ftr__brand .bl");
    if (fb) gsap.from(".ftr__brand .bl", { yPercent: 115, duration: 1.1, ease: "power4.out", stagger: .045, scrollTrigger: { trigger: ".ftr__brand", start: "top 92%", once: true } });
    var jp = document.getElementById("jpath");
    if (jp) { var L = jp.getTotalLength(); gsap.set(jp, { strokeDasharray: L, strokeDashoffset: L }); gsap.to(jp, { strokeDashoffset: 0, ease: "none", scrollTrigger: { trigger: "body", start: "top top", end: "bottom bottom", scrub: .6 } }); }
    document.querySelectorAll(".ch__n").forEach(function (n) { gsap.fromTo(n, { y: 60 }, { y: -60, ease: "none", scrollTrigger: { trigger: n, start: "top bottom", end: "bottom top", scrub: true } }); });
    document.querySelectorAll(".ch .ch__img:not(.ch__ph)").forEach(function (n) { gsap.fromTo(n.querySelector("img"), { yPercent: -5 }, { yPercent: 5, ease: "none", scrollTrigger: { trigger: n, start: "top bottom", end: "bottom top", scrub: true } }); });
    ST.refresh();
  }

  /* ---- Intro (preloader + hero) ---- */
  function intro() {
    var tl = gsap.timeline({ onComplete: function () { var p = document.getElementById("preloader"); if (p) p.style.display = "none"; srOnlyCleanup(); } });
    var pre = document.getElementById("preloader");
    function pageIn() {
      var t2 = gsap.timeline({ defaults: { ease: "power4.out" } });
      var first = document.querySelector(".hero__h, h1[data-split]");
      var words = first ? first.querySelectorAll(".wi") : [];
      if (document.querySelector(".hero")) {
        t2.to(".hero__txt .eyebrow", { opacity: 1, duration: .8 }, 0)
          .from(words, { yPercent: 115, duration: 1.3, stagger: .09 }, .1)
          .to(".hero__sub,.hero__cta", { opacity: 1, duration: 1, stagger: .15 }, .6)
          .fromTo(".hero__media", { opacity: 0 }, { opacity: 1, duration: .5 }, .2)
          .fromTo(".hero__ring", { scale: .72, opacity: 0 }, { scale: 1, opacity: 1, duration: 1.8, ease: "power3.out" }, .25)
          .fromTo(".hero__pic", { clipPath: "inset(100% 0 0 0)" }, { clipPath: "inset(0% 0 0 0)", duration: 1.7, ease: "power4.inOut", clearProps: "clipPath" }, .35)
          .fromTo(".hero__pic img", { scale: 1.14, yPercent: 7 }, { scale: 1, yPercent: 0, duration: 2.2, ease: "power3.out" }, .35)
          .to(".draw", { strokeDashoffset: 0, duration: 3, ease: "power2.inOut", stagger: .3 }, 0);
      } else if (words.length) { t2.from(words, { yPercent: 115, duration: 1.2, stagger: .07 }, 0); }
      initScroll();
    }
    if (pre) {
      tl.to(".preloader__logo", { opacity: 1, duration: .6 }).to(".preloader__name span", { y: 0, duration: .8, ease: "power4.out" }, .2)
        .to(".preloader__bar i", { scaleX: 1, duration: .9, ease: "power2.inOut" }, .3)
        .to(pre, { yPercent: -100, duration: .9, ease: "power4.inOut", delay: .15 }, ">")
        .add(pageIn, "-=.45");
    } else { pageIn(); }
    window.__gjuReady = true;
  }
  var started = false;
  function start() { if (started) return; started = true; intro(); }
  if (document.readyState === "complete") start(); else { window.addEventListener("load", start); setTimeout(start, 2500); }

  /* ---- Language swap: re-split headings in final (visible) state ---- */
  document.addEventListener("gju:lang", function () { splitAll(true); splitBrand(); if (ST) ST.refresh(); });
  window.addEventListener("pagehide", function () { if (ST) ST.getAll().forEach(function (t) { t.kill(); }); if (G.lenis) G.lenis.destroy(); });

  /* ---- Magnetic buttons (fine pointers only) ---- */
  if (matchMedia("(hover:hover) and (pointer:fine)").matches) {
    document.querySelectorAll(".btn").forEach(function (b) {
      b.addEventListener("mousemove", function (e) { var r = b.getBoundingClientRect(); gsap.to(b, { x: (e.clientX - r.left - r.width / 2) * .18, y: (e.clientY - r.top - r.height / 2) * .25, duration: .4, ease: "power3.out" }); });
      b.addEventListener("mouseleave", function () { gsap.to(b, { x: 0, y: 0, duration: .6, ease: "elastic.out(1,.5)" }); });
    });
  }

  /* ---- Page transitions ---- */
  var wipe = document.getElementById("wipe");
  document.addEventListener("click", function (e) {
    var a = e.target.closest("a[href]"); if (!a || !wipe) return;
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    if (a.target && a.target !== "_self") return;
    var u; try { u = new URL(a.href, location.href); } catch (x) { return; }
    if (u.origin !== location.origin || !/\.html$|\/$/.test(u.pathname) || (u.pathname === location.pathname && u.search === location.search)) return;
    e.preventDefault();
    gsap.set(wipe, { visibility: "visible" }); gsap.to(wipe, { y: 0, yPercent: -100, duration: .6, ease: "power3.inOut", onComplete: function () { location.href = u.href; } });
  });
  window.addEventListener("pageshow", function (e) { if (e.persisted && wipe) gsap.set(wipe, { yPercent: 0, y: "100%" }); });
})();
