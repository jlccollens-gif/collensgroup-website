/* Suismuis Home – pagina-bewerker voor Kim (alleen geladen als zij in haar bestelbalie is ingelogd). Collens Group. */
(function () {
  "use strict";
  var ses = ""; try { ses = JSON.parse(localStorage.getItem("suismuis-beheer-sessie") || '""'); } catch (e) {}
  if (!ses || !window.SuisCMS) return;
  var me = document.currentScript || document.querySelector('script[src*="suiscms.js"]');
  var aan = me && me.getAttribute("data-bewerk") === "1";
  var lijst = SuisCMS.lijst();
  var css = document.createElement("style");
  css.textContent = ".cms-balk{position:fixed;z-index:9999;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:8px;align-items:center;flex-wrap:wrap;justify-content:center;background:#3d3128;color:#f6efe6;padding:10px 14px;border-radius:14px;box-shadow:0 10px 30px rgba(0,0,0,.25);font:14px/1.3 system-ui,sans-serif;max-width:calc(100% - 24px)}" +
    ".cms-balk button,.cms-balk a{font:inherit;border:0;border-radius:9px;padding:8px 12px;cursor:pointer;background:#f6efe6;color:#3d3128;text-decoration:none}.cms-balk .hoofd{background:#b19b86;color:#fff;font-weight:600}.cms-balk span{opacity:.85}" +
    "[data-cms-aan]{outline:1px dashed rgba(177,155,134,.9);outline-offset:3px;cursor:text;min-height:1em}[data-cms-aan]:focus{outline:2px solid #b19b86;background:rgba(255,250,240,.6)}[data-cms-gewijzigd]{outline:2px solid #6f9a6f!important}" +
    ".cms-foto{position:absolute;z-index:50;background:#3d3128;color:#fff;border:0;border-radius:8px;padding:6px 10px;font:13px system-ui,sans-serif;cursor:pointer;box-shadow:0 4px 14px rgba(0,0,0,.25)}";
  document.head.appendChild(css);
  var balk = document.createElement("div"); balk.className = "cms-balk"; document.body.appendChild(balk);
  if (!aan) {
    var u = location.pathname + (location.search ? location.search + "&" : "?") + "bewerk=1";
    balk.innerHTML = lijst.length ? '<span>Ingelogd als beheer</span><a class="hoofd" href="' + u + '">✏️ Deze pagina bewerken</a><a href="beheer.html">Bestelbalie</a>' : '<span>Ingelogd als beheer · deze pagina wordt automatisch opgebouwd</span><a href="beheer.html">Bestelbalie</a>';
    return;
  }
  var tekst = {}, foto = {};
  balk.innerHTML = '<span id="cms-st">Klik op een tekst om hem te wijzigen, of op ‘Foto wijzigen’.</span><button class="hoofd" id="cms-op">Opslaan</button><button id="cms-terug">Origineel terugzetten…</button><a href="' + location.pathname + location.search.replace(/[?&]bewerk=1/, "").replace(/^&/, "?") + '">Stoppen</a>';
  var st = document.getElementById("cms-st");
  lijst.forEach(function (x) {
    var el = x.el; el.setAttribute("contenteditable", "true"); el.setAttribute("data-cms-aan", "1"); el.spellcheck = true;
    if (el.tagName === "A") el.addEventListener("click", function (e) { e.preventDefault(); });
    el.addEventListener("input", function () { tekst[x.key] = el.innerHTML; el.setAttribute("data-cms-gewijzigd", "1"); st.textContent = "Niet opgeslagen wijzigingen"; });
    el.addEventListener("keydown", function (e) { if (e.key === "Enter" && !/^(P|LI|BLOCKQUOTE|DD)$/.test(el.tagName)) e.preventDefault(); });
  });
  document.addEventListener("click", function (e) { var a = e.target.closest("a"); if (a && a.closest("[data-cms-aan]")) e.preventDefault(); }, true);
  /* foto's: knop boven elke grote, vaste foto */
  var kies = document.createElement("input"); kies.type = "file"; kies.accept = "image/jpeg,image/png,image/webp"; kies.hidden = true; document.body.appendChild(kies);
  var doel = null;
  var fotos = [].filter.call(document.querySelectorAll("main img, header img"), function (im) { return !im.closest("[id$='grid'],#pdp,#mand,#zoekres,.producten") && im.getAttribute("src") && im.getBoundingClientRect().width > 60; });
  fotos.forEach(function (im) {
    var k = document.createElement("button"); k.type = "button"; k.className = "cms-foto"; k.textContent = "📷 Foto wijzigen";
    var plek = function () { var r = im.getBoundingClientRect(); k.style.left = (r.left + scrollX + 10) + "px"; k.style.top = (r.top + scrollY + 10) + "px"; };
    plek(); addEventListener("resize", plek); setInterval(plek, 1500);
    k.addEventListener("click", function () { doel = im; kies.click(); });
    document.body.appendChild(k);
  });
  function verklein(file) {
    return new Promise(function (ok, nee) {
      var r = new FileReader(); r.onerror = nee;
      r.onload = function () { var img = new Image(); img.onerror = nee; img.onload = function () {
        var m = 2000, s = Math.min(1, m / Math.max(img.width, img.height)), c = document.createElement("canvas");
        c.width = Math.round(img.width * s); c.height = Math.round(img.height * s); c.getContext("2d").drawImage(img, 0, 0, c.width, c.height);
        ok(c.toDataURL("image/jpeg", 0.86)); }; img.src = r.result; };
      r.readAsDataURL(file);
    });
  }
  function api(d) { return fetch(API, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(d) }).then(function (r) { return r.json().then(function (j) { j._status = r.status; return j; }); }); }
  kies.addEventListener("change", function () {
    var f = kies.files[0], im = doel; kies.value = ""; if (!f || !im) return;
    st.textContent = "Foto uploaden…";
    verklein(f).then(function (data) { return api({ actie: "product_foto", sessie: ses, data: data }); }).then(function (j) {
      if (j.fout) { st.textContent = j.fout; return; }
      var org = im.getAttribute("data-cms-org") || im.getAttribute("src");
      im.setAttribute("data-cms-org", org); im.removeAttribute("srcset"); im.src = j.url; foto[org] = j.url;
      st.textContent = "Foto klaar — klik op Opslaan";
    }, function () { st.textContent = "Deze foto kon niet gelezen worden."; });
  });
  document.getElementById("cms-op").addEventListener("click", function () {
    var t = {}; Object.keys(tekst).forEach(function (k) { t[k] = SuisCMS.veilig(tekst[k]); });
    if (!Object.keys(t).length && !Object.keys(foto).length) { st.textContent = "Er is nog niets gewijzigd."; return; }
    st.textContent = "Opslaan…";
    api({ actie: "site_opslaan", sessie: ses, patch: { teksten: t, fotos: foto } }).then(function (j) {
      if (j.fout) { st.textContent = j._status === 401 ? "Log opnieuw in via de bestelbalie." : j.fout; return; }
      tekst = {}; foto = {}; try { sessionStorage.removeItem("suis-eigen2"); } catch (e) {}
      [].forEach.call(document.querySelectorAll("[data-cms-gewijzigd]"), function (e) { e.removeAttribute("data-cms-gewijzigd"); });
      st.textContent = "Opgeslagen ✓ Bezoekers zien het binnen 2 minuten.";
    }, function () { st.textContent = "Geen verbinding, probeer het opnieuw."; });
  });
  document.getElementById("cms-terug").addEventListener("click", function () {
    if (!confirm("Alle aanpassingen op déze pagina (teksten en foto's) terugzetten naar het origineel?")) return;
    var t = {}, f = {}, site = window.SUIS_SITE || {};
    lijst.forEach(function (x) { if ((site.teksten || {})[x.key] != null && x.key.charAt(0) !== "*") t[x.key] = null; });
    fotos.forEach(function (im) { var o = im.getAttribute("data-cms-org"); if (o) f[o] = null; });
    api({ actie: "site_opslaan", sessie: ses, patch: { teksten: t, fotos: f } }).then(function () { try { sessionStorage.removeItem("suis-eigen2"); } catch (e) {} location.reload(); });
  });
  addEventListener("beforeunload", function (e) { if (Object.keys(tekst).length || Object.keys(foto).length) { e.preventDefault(); e.returnValue = ""; } });
})();
