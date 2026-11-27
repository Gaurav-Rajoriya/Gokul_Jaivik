/* Sliders: transform-based (no native scrollbar), seamless loop via clones, autoplay with pause,
   drag/swipe, keyboard-reachable controls. Independent of GSAP so it always works. */
(function () {
  var reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  var G = window.GJU || {};
  var all = [];
  document.querySelectorAll("[data-slider]").forEach(function (el) { try { all.push(init(el)); } catch (e) { console.error(e); } });
  window.addEventListener("pagehide", function () { all.forEach(function (s) { s && s.destroy(); }); });

  function init(el) {
    var vp = el.querySelector(".slider__viewport"), track = el.querySelector(".slider__track");
    var items = [].slice.call(track.children), N = items.length; if (N < 2) return null;
    items.forEach(function (it, i) { it.setAttribute("data-si", i); });
    items.forEach(function (it) {
      var c = it.cloneNode(true); c.setAttribute("data-clone", "1"); c.setAttribute("aria-hidden", "true");
      [].forEach.call(c.querySelectorAll("a,button"), function (x) { x.tabIndex = -1; }); track.appendChild(c);
    });
    var ctl = document.querySelector('.slider__ctl[data-for="' + el.id + '"]');
    var ms = parseInt(el.getAttribute("data-autoplay"), 10) || 4000;
    var step = 0, idx = 0, timer = null, settleT = null, last = 0;
    var userPaused = reduced, hover = false, interacting = false, visible = true;

    function measure() {
      var cs = getComputedStyle(track), gap = parseFloat(cs.columnGap || cs.gap) || 0;
      step = items[0].getBoundingClientRect().width + gap;
    }
    function set(i, anim) {
      track.style.transition = anim && !reduced ? "transform .9s cubic-bezier(.22,.8,.2,1)" : "none";
      track.style.transform = "translate3d(" + (-i * step) + "px,0,0)";
    }
    function settle() { clearTimeout(settleT); if (idx >= N) { idx -= N; set(idx, false); } }
    function go(i) { settle(); idx = i; set(idx, true); clearTimeout(settleT); settleT = setTimeout(settle, reduced ? 20 : 1000); }
    function next() { settle(); go(idx + 1); }
    function prev() { settle(); if (idx === 0) { idx = N; set(idx, false); void track.offsetWidth; } go(idx - 1); }
    track.addEventListener("transitionend", function (e) { if (e.target === track && e.propertyName === "transform") settle(); });

    function canRun() { return !userPaused && !hover && !interacting && visible && !document.hidden && !el.matches(":focus-within") && Date.now() - last > 1500; }
    function start() { stop(); if (!reduced) timer = setInterval(function () { if (canRun()) next(); }, ms); }
    function stop() { clearInterval(timer); timer = null; }

    /* controls */
    function labelPP() {
      if (!ctl) return; var b = ctl.querySelector('[data-act="toggle"]'); if (!b) return;
      ctl.classList.toggle("is-paused", userPaused); b.setAttribute("aria-label", G.t ? G.t(userPaused ? "sl.play" : "sl.pause") : "");
      b.setAttribute("data-i18n-attr", "aria-label:" + (userPaused ? "sl.play" : "sl.pause"));
    }
    if (ctl) ctl.addEventListener("click", function (e) {
      var b = e.target.closest("[data-act]"); if (!b) return; last = Date.now();
      var a = b.getAttribute("data-act");
      if (a === "next") next(); else if (a === "prev") prev(); else { userPaused = !userPaused; labelPP(); }
    });
    document.addEventListener("gju:lang", labelPP); labelPP();

    /* pause on hover / focus, resume when leaving */
    el.addEventListener("mouseenter", function () { hover = true; });
    el.addEventListener("mouseleave", function () { hover = false; last = Date.now(); });
    el.addEventListener("focusin", function (e) {
      var it = e.target.closest(".slider__item"); if (!it || it.hasAttribute("data-clone")) return;
      var r = it.getBoundingClientRect(), v = vp.getBoundingClientRect();
      if (r.left < v.left - 1 || r.right > v.right + 1) { vp.scrollLeft = 0; go(parseInt(it.getAttribute("data-si"), 10)); }
    });

    /* drag / swipe */
    var sx = 0, dx = 0, drag = false, moved = false, pid = null, base = 0;
    vp.addEventListener("pointerdown", function (e) {
      if (e.button > 0 || e.target.closest(".sbtn")) return;
      settle();
      sx = e.clientX; dx = 0; drag = true; moved = false; pid = e.pointerId; base = idx * step; interacting = true;
    });
    vp.addEventListener("pointermove", function (e) {
      if (!drag || e.pointerId !== pid) return; dx = e.clientX - sx;
      if (!moved && Math.abs(dx) > 6) {
        moved = true; vp.classList.add("is-drag"); try { vp.setPointerCapture(pid); } catch (x) {}
        if (idx === 0) { idx = N; base = idx * step; }   // jump to the identical clone only once a real drag begins (never on a plain click)
      }
      if (moved) { track.style.transition = "none"; track.style.transform = "translate3d(" + (dx - base) + "px,0,0)"; }
    });
    function end() {
      if (!drag) return; drag = false; interacting = false; last = Date.now(); vp.classList.remove("is-drag");
      if (moved) { var th = Math.min(70, step * 0.2); go(dx < -th ? idx + 1 : dx > th ? idx - 1 : idx); }
    }
    vp.addEventListener("pointerup", end); vp.addEventListener("pointercancel", end);
    vp.addEventListener("click", function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    vp.addEventListener("dragstart", function (e) { e.preventDefault(); });

    /* only run while on screen */
    var io = "IntersectionObserver" in window ? new IntersectionObserver(function (en) { visible = en[0].isIntersecting; }, { threshold: 0.15 }) : null; if (io) io.observe(el);
    var ro = "ResizeObserver" in window ? new ResizeObserver(function () { measure(); set(idx, false); }) : null; if (ro) ro.observe(vp);
    measure(); set(0, false); start();
    return { destroy: function () { stop(); clearTimeout(settleT); if (io) io.disconnect(); if (ro) ro.disconnect(); } };
  }
})();
