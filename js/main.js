/* Shared bootstrap: apply optional business details from config, keep console clean */
(function () {
  var C = window.GJU_CONFIG || {};
  function put(sel, href, text) {
    document.querySelectorAll(sel).forEach(function (el) {
      el.removeAttribute("data-i18n"); el.classList.remove("ph", "ph-note");
      var a = document.createElement("a"); a.href = href; a.textContent = text; el.textContent = ""; el.appendChild(a);
    });
  }
  if (C.businessEmail) { put("#ftr-email", "mailto:" + C.businessEmail, C.businessEmail); put("#c-email", "mailto:" + C.businessEmail, C.businessEmail); }
  if (C.phone) put("#ftr-phone,#c-phone", "tel:" + C.phone.replace(/[^\d+]/g, ""), C.phone);
  if (C.address) { document.querySelectorAll("#ftr-addr,#c-addr").forEach(function (el) { el.removeAttribute("data-i18n"); el.classList.remove("ph", "ph-note"); el.textContent = C.address; }); }
  window.__gjuReady = true;
})();
