/* Lightbox (any [data-lb] element, grouped by data-lb-group) and gallery category filter */
(function () {
  var G = (window.GJU = window.GJU || {});
  var lb = document.getElementById("lb");
  if (!lb && document.querySelector("[data-lb]")) {
    lb = document.createElement("div"); lb.className = "lb"; lb.id = "lb"; lb.setAttribute("role", "dialog"); lb.setAttribute("aria-modal", "true"); lb.setAttribute("aria-hidden", "true");
    lb.innerHTML = '<button class="lb__x" type="button">×</button><button class="lb__p" type="button">‹</button><figure class="lb__f"><img alt="" id="lb-img"><figcaption id="lb-cap"></figcaption></figure><button class="lb__n" type="button">›</button>';
    document.body.appendChild(lb);
  }
  if (lb) {
    var img = lb.querySelector("img"), cap = lb.querySelector("figcaption"), items = [], idx = 0, opener = null;
    function labels() { lb.querySelector(".lb__x").setAttribute("aria-label", G.t("lb.close")); lb.querySelector(".lb__p").setAttribute("aria-label", G.t("lb.prev")); lb.querySelector(".lb__n").setAttribute("aria-label", G.t("lb.next")); }
    function show(i) {
      idx = (i + items.length) % items.length; var el = items[idx], w = parseInt(el.getAttribute("data-lb-w"), 10) || 1000;
      img.style.opacity = 0; img.onload = function () { img.style.transition = "opacity .35s"; img.style.opacity = 1; };
      img.src = el.getAttribute("data-lb"); img.style.maxWidth = Math.min(window.innerWidth - 16, Math.round(w * 1.8)) + "px";
      var c = G.t(el.getAttribute("data-lb-cap")); img.alt = c; cap.textContent = c;
    }
    function open(el) {
      var g = el.getAttribute("data-lb-group");
      items = Array.prototype.filter.call(document.querySelectorAll('[data-lb][data-lb-group="' + g + '"]'), function (x) { return !x.closest(".is-hidden") && !x.closest("[data-clone]"); });
      var src = el.getAttribute("data-lb"), at = 0; items.forEach(function (x, i) { if (x.getAttribute("data-lb") === src) at = i; });
      opener = items[at]; labels(); show(at); lb.setAttribute("aria-hidden", "false");
      document.documentElement.style.overflow = "hidden"; if (G.lenis) G.lenis.stop(); lb.querySelector(".lb__x").focus();
    }
    function close() { lb.setAttribute("aria-hidden", "true"); document.documentElement.style.overflow = ""; if (G.lenis) G.lenis.start(); if (opener) opener.focus(); }
    document.addEventListener("click", function (e) {
      var el = e.target.closest("[data-lb]"); if (el) { open(el); return; }
      if (!lb || lb.getAttribute("aria-hidden") === "true") return;
      if (e.target.closest(".lb__x") || e.target === lb) close();
      else if (e.target.closest(".lb__p")) show(idx - 1); else if (e.target.closest(".lb__n")) show(idx + 1);
    });
    document.addEventListener("keydown", function (e) {
      if (lb.getAttribute("aria-hidden") === "true") return;
      if (e.key === "Escape") close(); else if (e.key === "ArrowLeft") show(idx - 1); else if (e.key === "ArrowRight") show(idx + 1);
      else if (e.key === "Tab") { var f = lb.querySelectorAll("button"), first = f[0], last = f[f.length - 1]; if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); } }
    });
    var sx = null; lb.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    lb.addEventListener("touchend", function (e) { if (sx == null) return; var d = e.changedTouches[0].clientX - sx; if (Math.abs(d) > 50) show(idx + (d < 0 ? 1 : -1)); sx = null; });
    document.addEventListener("gju:lang", function () { labels(); if (lb.getAttribute("aria-hidden") === "false") show(idx); });
  }
  /* Category filter (gallery page groups) */
  var chips = document.querySelectorAll(".chip"), groups = document.querySelectorAll(".ggroup");
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var f = c.getAttribute("data-filter");
      chips.forEach(function (x) { var on = x === c; x.classList.toggle("is-on", on); x.setAttribute("aria-pressed", String(on)); });
      groups.forEach(function (g) { var show = f === "all" || g.getAttribute("data-cat") === f; g.classList.toggle("is-hidden", !show); if (show && window.gsap && !matchMedia("(prefers-reduced-motion: reduce)").matches) gsap.fromTo(g, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .6, ease: "power3.out", clearProps: "transform,opacity" }); });
      if (window.ScrollTrigger) ScrollTrigger.refresh();
    });
  });
  /* Image loading effect */
  document.querySelectorAll(".gi img").forEach(function (im) { if (im.complete) im.classList.add("is-in"); else im.addEventListener("load", function () { im.classList.add("is-in"); }); im.addEventListener("error", function () { im.classList.add("is-in"); }); });
})();
