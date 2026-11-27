/* Enquiry form: validation, loading state, FormSubmit (AJAX or redirect), honeypot spam protection */
(function () {
  var form = document.getElementById("enq"); if (!form) return;
  var G = window.GJU || {}, C = window.GJU_CONFIG || {}, status = document.getElementById("status"), btn = document.getElementById("send");
  var q = new URLSearchParams(location.search).get("product"), sel = document.getElementById("product");
  if (q && sel && Array.prototype.some.call(sel.options, function (o) { return o.value === q; })) sel.value = q;
  function setErr(id, key) { var f = document.getElementById(id), e = document.getElementById(id + "-e"); if (!f) return; var box = f.closest(".fld"); box.classList.toggle("bad", !!key); f.setAttribute("aria-invalid", key ? "true" : "false"); if (key) f.setAttribute("aria-describedby", id + "-e"); e.textContent = key ? G.t(key) : ""; e.dataset.k = key || ""; }
  function validate() {
    var ok = true, v = function (id) { return (document.getElementById(id).value || "").trim(); };
    var rules = [["name", function (x) { return x ? "" : "v.req"; }], ["email", function (x) { return !x ? "v.req" : (/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(x) ? "" : "v.email"); }],
      ["phone", function (x) { if (!x) return "v.req"; var d = x.replace(/[\s\-().]/g, ""); return /^\+?\d{7,15}$/.test(d) ? "" : "v.phone"; }],
      ["subject", function (x) { return x ? "" : "v.req"; }], ["message", function (x) { return !x ? "v.req" : (x.length < 10 ? "v.msg" : ""); }]];
    var firstBad = null;
    rules.forEach(function (r) { var k = r[1](v(r[0])); setErr(r[0], k); if (k) { ok = false; if (!firstBad) firstBad = r[0]; } });
    if (firstBad) document.getElementById(firstBad).focus();
    return ok;
  }
  document.addEventListener("gju:lang", function () { form.querySelectorAll(".err").forEach(function (e) { if (e.dataset.k) e.textContent = G.t(e.dataset.k); }); if (status && status.dataset.k) status.textContent = G.t(status.dataset.k); });
  function say(key, cls) { status.className = "status " + (cls || ""); status.dataset.k = key; status.textContent = G.t(key); }
  function target() { var a = C.formsubmitAlias || C.businessEmail; return a ? encodeURIComponent(a) : ""; }
  form.addEventListener("submit", function (e) {
    e.preventDefault(); status.textContent = ""; status.dataset.k = "";
    if (!validate()) return;
    if (form.elements._honey && form.elements._honey.value) { say("f.ok", "ok"); form.reset(); return; }   // bot: pretend success
    var tgt = target(); if (!tgt) { say("f.noemail", "bad"); return; }
    var data = { name: form.elements["name"].value.trim(), email: form.elements["email"].value.trim(), phone: form.elements["phone"].value.trim(), subject: form.elements["subject"].value.trim(), product: form.elements["product"].value || "General", message: form.elements["message"].value.trim(),
      _subject: "Website enquiry: " + form.elements["subject"].value.trim(), _template: "table", _honey: "" };
    if (C.formMode === "redirect") {
      var f2 = document.createElement("form"); f2.method = "POST"; f2.action = "https://formsubmit.co/" + tgt;
      Object.keys(data).concat(["_captcha"]).forEach(function (k) { var i = document.createElement("input"); i.type = "hidden"; i.name = k; i.value = k === "_captcha" ? "true" : data[k]; f2.appendChild(i); });
      document.body.appendChild(f2); f2.submit(); return;
    }
    form.classList.add("is-busy"); btn.querySelector("span").textContent = G.t("f.sending"); btn.setAttribute("aria-disabled", "true");
    fetch("https://formsubmit.co/ajax/" + tgt, { method: "POST", headers: { "Content-Type": "application/json", Accept: "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok || (j.success !== true && j.success !== "true")) throw new Error(j.message || "fail"); }); })
      .then(function () { say("f.ok", "ok"); form.reset(); if (q && sel) sel.value = ""; })
      .catch(function () { say("f.err", "bad"); })
      .finally(function () { form.classList.remove("is-busy"); btn.querySelector("span").setAttribute("data-i18n", "f.send"); btn.querySelector("span").textContent = G.t("f.send"); btn.removeAttribute("aria-disabled"); });
  });
  form.querySelectorAll("input,textarea").forEach(function (i) { i.addEventListener("input", function () { if (i.closest(".fld").classList.contains("bad")) setErr(i.id, ""); }); });
})();
