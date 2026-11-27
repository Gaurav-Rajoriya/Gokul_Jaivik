/* Manual EN / Hindi switcher. No Google Translate. Strings live in translations.js */
(function () {
  var KEY = "gju-lang", D = window.GJU_I18N || { en: {}, hi: {} };
  var G = (window.GJU = window.GJU || {});
  function get() { try { return localStorage.getItem(KEY) === "hi" ? "hi" : "en"; } catch (e) { return "en"; } }
  G.lang = get();
  G.t = function (k) { var d = D[G.lang] || {}; return d[k] != null ? d[k] : (D.en[k] != null ? D.en[k] : k); };
  function apply() {
    var doc = document, l = G.lang;
    doc.documentElement.lang = l;
    doc.querySelectorAll("[data-i18n]").forEach(function (el) {
      var k = el.getAttribute("data-i18n");
      if (D[l] && D[l][k] != null) el.textContent = D[l][k];
    });
    doc.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var i = pair.indexOf(":"); if (i < 1) return;
        var a = pair.slice(0, i).trim(), k = pair.slice(i + 1).trim();
        if (D[l] && D[l][k] != null) el.setAttribute(a, D[l][k]);
      });
    });
    var t = doc.querySelector("title[data-i18n]"); if (t) doc.title = t.textContent;
    doc.querySelectorAll("[data-lang]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-lang") === l)); });
    var og = doc.querySelector('meta[property="og:title"]'), d = doc.querySelector('meta[name="description"]'), od = doc.querySelector('meta[property="og:description"]');
    if (og && t) og.setAttribute("content", doc.title);
    if (od && d) od.setAttribute("content", d.getAttribute("content"));
  }
  G.setLang = function (l, animate) {
    if (l !== "en" && l !== "hi") return;
    var go = function () {
      G.lang = l; try { localStorage.setItem(KEY, l); } catch (e) {}
      apply(); document.dispatchEvent(new CustomEvent("gju:lang", { detail: l }));
      document.body.classList.remove("lang-swap");
    };
    if (animate && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
      document.body.classList.add("lang-swap"); setTimeout(go, 220);
    } else go();
  };
  document.addEventListener("click", function (e) {
    var b = e.target.closest("[data-lang]"); if (b) { e.preventDefault(); if (b.getAttribute("data-lang") !== G.lang) G.setLang(b.getAttribute("data-lang"), true); }
  });
  apply();
})();
