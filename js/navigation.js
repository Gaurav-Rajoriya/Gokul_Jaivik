(function () {
  var hdr = document.getElementById("hdr"), nav = document.getElementById("nav"), burger = document.getElementById("burger");
  if (!hdr) return;
  var open = false;
  function setOpen(v) {
    open = v; nav.classList.toggle("is-open", v); hdr.classList.toggle("nav-open", v);
    burger.setAttribute("aria-expanded", String(v)); document.documentElement.style.overflow = v ? "hidden" : "";
    if (window.GJU && GJU.lenis) { v ? GJU.lenis.stop() : GJU.lenis.start(); }
  }
  burger.addEventListener("click", function () { setOpen(!open); });
  nav.addEventListener("click", function (e) { if (e.target.closest("a") && open) setOpen(false); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { if (open) { setOpen(false); burger.focus(); } document.querySelectorAll(".has-dd.open").forEach(function (d) { d.classList.remove("open"); d.querySelector(".dd-toggle").setAttribute("aria-expanded", "false"); }); }
  });
  document.querySelectorAll(".dd-toggle").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = b.closest(".has-dd"), v = !p.classList.contains("open"); p.classList.toggle("open", v); b.setAttribute("aria-expanded", String(v));
    });
  });
  matchMedia("(min-width:901px)").addEventListener("change", function (m) { if (m.matches && open) setOpen(false); });
  var last = 0, ticking = false;
  function onScroll() {
    var y = window.scrollY || 0;
    hdr.classList.toggle("is-stuck", y > 40);
    if (!open) hdr.classList.toggle("is-hidden", y > last && y > 400);
    last = y; ticking = false;
  }
  window.addEventListener("scroll", function () { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  hdr.addEventListener("focusin", function () { hdr.classList.remove("is-hidden"); });
  onScroll();
})();
