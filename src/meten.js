/* Collens Group – bezoekersmeting (Google Analytics 4) met toestemming (AVG/Consent Mode v2). Zonder akkoord: geen analytische cookies. */
(function () {
  var s = document.currentScript, ID = s && s.getAttribute("data-ga");
  if (!ID || window.__cgMeten) return; window.__cgMeten = 1;
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  var K = "cg-cookies", v = null; try { v = localStorage.getItem(K); } catch (e) {}
  gtag("consent", "default", { analytics_storage: v === "ja" ? "granted" : "denied", ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", wait_for_update: 500 });
  gtag("js", new Date()); gtag("config", ID, { anonymize_ip: true });
  var g = document.createElement("script"); g.async = true; g.src = "https://www.googletagmanager.com/gtag/js?id=" + ID; document.head.appendChild(g);
  window.cgEvent = function (n, p) { try { gtag("event", n, p || {}); } catch (e) {} };
  // contact via mail of WhatsApp telt ook als aanvraag (nodig om advertenties te kunnen beoordelen)
  document.addEventListener("click", function (e) {
    var a = e.target && e.target.closest && e.target.closest("a[href]"); if (!a) return;
    var h = a.getAttribute("href") || "", m = /^mailto:/i.test(h) ? "mail" : (/wa\.me|whatsapp\.com/i.test(h) ? "whatsapp" : (/^tel:/i.test(h) ? "telefoon" : ""));
    if (m) { window.cgEvent("contact_click", { method: m }); window.cgEvent("generate_lead", { form: m }); }
  }, true);
  if (v) return;
  var en = !/^nl/i.test(document.documentElement.lang || "nl");
  var T = en ? ["We use analytics cookies to improve this site. Do you agree?", "Accept", "Only necessary"] : ["We gebruiken analytische cookies om de site te verbeteren. Is dat goed?", "Akkoord", "Alleen noodzakelijk"];
  function toon() {
    if (!document.body) return setTimeout(toon, 50);
    var b = document.createElement("div");
    b.setAttribute("role", "dialog"); b.setAttribute("aria-label", "Cookies");
    b.style.cssText = "position:fixed;left:12px;right:12px;bottom:12px;z-index:2147483000;max-width:560px;margin:0 auto;background:#fff;color:#222;border-radius:14px;box-shadow:0 8px 30px rgba(0,0,0,.18);padding:14px 16px;font:14px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;display:flex;flex-wrap:wrap;gap:10px;align-items:center";
    b.innerHTML = '<span style="flex:1 1 260px">' + T[0] + '</span><button type="button" data-k="nee" style="border:1px solid #ccc;background:#fff;color:#222;border-radius:9px;padding:8px 12px;font:inherit;cursor:pointer">' + T[2] + '</button><button type="button" data-k="ja" style="border:0;background:#222;color:#fff;border-radius:9px;padding:8px 14px;font:inherit;font-weight:600;cursor:pointer">' + T[1] + '</button>';
    b.addEventListener("click", function (e) {
      var k = e.target && e.target.getAttribute("data-k"); if (!k) return;
      try { localStorage.setItem(K, k); } catch (x) {}
      if (k === "ja") gtag("consent", "update", { analytics_storage: "granted" });
      b.remove();
    });
    document.body.appendChild(b);
  }
  toon();
})();
