/* LubbyC — echte advertenties voor alle webspellen (geen nep-schermen).
   1) Tussen levels / na "game over": Google AdSense Ad Placement API (adBreak, type "next").
      Werkt pas als in AdSense de site is goedgekeurd én "Games / H5-advertenties" aan staat.
      Is er (nog) geen advertentie, dan gaat het spel gewoon meteen verder.
   2) In het resultaatscherm: een gewone AdSense-display-advertentie, zodra LC_AD_SLOT
      (adslot.js) is ingevuld. Duidelijk gelabeld en niet tegen knoppen aan.
   3) In de telefoon-app (WebView): de app toont zelf een AdMob-advertentie.
   Premium (?ads=0), "Geen reclame" voor dit spel (€2,99, Mollie) en de oude Spellen Plus zien nooit advertenties.
   4) Kopen: LCAds.buy() stuurt naar de spelpagina /spellen/<slug>?koop=1; daar wordt veilig afgerekend. */
(function () {
  var CLIENT = 'ca-pub-9818708135470865';
  // Spellen Plus (eenmalig gekocht via /spellen/plus, Mollie): geen advertenties, beloningen zonder reclame
  var PLUS = (function () { try { var p = JSON.parse(localStorage.getItem('lc_spellen_plus') || 'null'); return !!(p && p.ok && p.code); } catch (e) { return false; } })();
  // welk spel is dit? (uit de canonical: /spellen/<slug>)
  var SLUG = (function () { var l = document.querySelector('link[rel=canonical]'); var m = l && /\/spellen\/([a-z0-9-]+)/.exec(l.href); return m ? m[1] : ''; })();
  var NOBUY = { 'snack-squish': 1 };                  // spel ook voor kinderen: niets te koop
  var OWN = (function () { try { var m = JSON.parse(localStorage.getItem('lc_noads') || '{}'); return !!(SLUG && m[SLUG]); } catch (e) { return false; } })();
  var NO_ADS = /[?&]ads=0/.test(location.search) || PLUS || OWN;
  var IN_APP = !!window.ReactNativeWebView;
  var seq = 0, cbs = {};
  window.adsbygoogle = window.adsbygoogle || [];
  function adBreak(o) { window.adsbygoogle.push(o); }
  function adConfig(o) { window.adsbygoogle.push(o); }
  window.kvAdDone = function (id, ok) { var c = cbs[id]; delete cbs[id]; if (c) c(!!ok); };

  if (!NO_ADS && !IN_APP && !document.getElementById('lc-adsbygoogle')) {
    var s = document.createElement('script');
    s.id = 'lc-adsbygoogle'; s.async = true; s.crossOrigin = 'anonymous';
    s.setAttribute('data-ad-client', CLIENT);
    s.setAttribute('data-ad-frequency-hint', '180s');   // max 1 tussenadvertentie per 3 minuten
    s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + CLIENT;
    document.head.appendChild(s);
    try { adConfig({ preloadAdBreaks: 'on', sound: 'on' }); } catch (e) {}
  }

  var CAN_BUY = !!SLUG && !NOBUY[SLUG] && !NO_ADS && !IN_APP;
  function buy() {
    var url = '/spellen/' + SLUG + '?koop=1#geen-reclame';
    try { if (window.top !== window) { window.top.location.href = url; return; } } catch (e) {}
    location.href = url;
  }
  // korte, vriendelijke melding na een advertentie (hoogstens 1x per 10 min)
  function hint() {
    if (!CAN_BUY || window.KIT_CHILD) return;
    try { var last = +localStorage.getItem('lc_noads_hint') || 0; if (Date.now() - last < 600000) return; localStorage.setItem('lc_noads_hint', String(Date.now())); } catch (e) {}
    var b = document.createElement('button'); b.type = 'button';
    b.textContent = 'Liever geen reclame? Dit spel zonder reclame · €2,99';
    b.style.cssText = 'position:fixed;left:50%;bottom:14px;transform:translateX(-50%);z-index:2147483000;max-width:92vw;padding:10px 16px;border:0;border-radius:999px;background:#16322B;color:#E7D3A4;font:600 14px system-ui,sans-serif;box-shadow:0 4px 18px rgba(0,0,0,.35);cursor:pointer';
    b.onclick = function (e) { e.stopPropagation(); buy(); };
    document.body.appendChild(b); setTimeout(function () { b.remove(); }, 7000);
  }

  window.LCAds = {
    off: NO_ADS, plus: PLUS, slug: SLUG, price: '€2,99', buy: CAN_BUY ? buy : null,
    /* Advertentiemoment tussen twee schermen. done() wordt altijd precies één keer aangeroepen. */
    brk: function (name, done, hooks) {
      var called = false;
      function fin() { if (called) return; called = true; clearTimeout(t); if (hooks && hooks.after) hooks.after(); done && done(); }
      if (NO_ADS) return fin();
      if (IN_APP) {
        var id = ++seq; cbs[id] = fin;
        try { window.ReactNativeWebView.postMessage(JSON.stringify({ t: 'ad', k: 'i', id: id })); } catch (e) { fin(); }
        var t = setTimeout(fin, 30000); return;
      }
      // geen antwoord van AdSense (geblokkeerd of nog niet goedgekeurd): niet laten wachten
      var t = setTimeout(fin, 2500), shown = false;
      var fin0 = fin; fin = function () { fin0(); if (shown) setTimeout(hint, 400); };
      try {
        adBreak({
          type: 'next', name: name || 'level',
          beforeAd: function () { clearTimeout(t); shown = true; if (hooks && hooks.before) hooks.before(); },
          afterAd: function () {},
          adBreakDone: function () { fin(); }
        });
      } catch (e) { fin(); }
    },
    /* Advertentie met beloning (vrijwillig). ok(true) alleen als de video helemaal is bekeken. */
    reward: function (name, ok) {
      var done = false; function fin(v) { if (done) return; done = true; clearTimeout(t); ok && ok(v); }
      if (NO_ADS) return fin(true);
      if (IN_APP) { var id = ++seq; cbs[id] = fin; try { window.ReactNativeWebView.postMessage(JSON.stringify({ t: 'ad', k: 'r', id: id })); } catch (e) { fin(false); } var t = setTimeout(function () { fin(false); }, 60000); return; }
      var t = setTimeout(function () { fin(false); }, 2500), got = false;
      try {
        adBreak({
          type: 'reward', name: name || 'reward',
          beforeReward: function (showAdFn) { clearTimeout(t); showAdFn(); },
          beforeAd: function () { clearTimeout(t); },
          adViewed: function () { got = true; },
          adDismissed: function () { got = false; },
          adBreakDone: function () { fin(got); }
        });
      } catch (e) { fin(false); }
    },
    /* Display-advertentie in een resultaatscherm (box = leeg element). */
    slot: function (box) {
      if (!box) return;
      var slot = window.LC_AD_SLOT || '';
      if (NO_ADS || IN_APP || !slot) { box.style.display = 'none'; box.innerHTML = ''; return; }
      box.style.display = 'block';
      box.innerHTML = '<div class="lc-adlabel">Advertentie</div><ins class="adsbygoogle" style="display:block;min-height:90px" data-ad-client="' + CLIENT + '" data-ad-slot="' + slot + '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
      try { window.adsbygoogle.push({}); } catch (e) {}
    }
  };
  // oude naam, voor spellen die nog niet zijn omgebouwd
  window.lcShowAd = function (then) { window.LCAds.brk('level', then); };
})();
