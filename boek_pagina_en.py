"""English books page (en-books.html), 14-12-2026 (Jeffrey: book purchases via collensgroup.com, also in English).
Same checkout as the Dutch page (edge function "collensgroup"), but with the English editions (product ids en-*).
English editions: delivered by email as PDF; covers on this page are still the Dutch artwork until English covers are made.
"""
import json as _json
from boek_pagina import CG_API, _KOOP_CSS

_PROD = {
 "en-deel1": ("Part 1 — Claude for Beginners", "29.99"),
 "en-deel2": ("Part 2 — Programming with Claude AI", "39.99"),
 "en-deel3": ("Part 3 — Business with Claude AI", "44.99"),
 "en-deel4": ("Part 4 — My Masterprompts", "34.99"),
 "en-bundel-compleet": ("Claude AI Complete (Part 1–4)", "84.95"),
}
_MAP_JS = _json.dumps({k: {"naam": v[0], "prijs": v[1]} for k, v in _PROD.items()}, ensure_ascii=False)


def _buy(pid, label):
    return f'<button type="button" class="knop geel" data-koop="{pid}">{label}</button>'


_HTML = (
 '<div id="koop-modal" class="koop-overlay" hidden>'
 '<div class="koop-box" role="dialog" aria-modal="true" aria-labelledby="koop-titel">'
 '<button type="button" class="koop-x" aria-label="Close" data-koop-sluit>&times;</button>'
 '<p class="koop-eyebrow">Order</p><h3 id="koop-titel">Your order</h3>'
 '<div class="koop-regel"><span id="koop-naam"></span><strong id="koop-prijs"></strong></div>'
 '<form id="koop-form" novalidate>'
 '<label>Your name<input type="text" name="naam" autocomplete="name" placeholder="First and last name"></label>'
 '<label>Email address<input type="email" name="email" autocomplete="email" required placeholder="name@example.com"></label>'
 '<p class="koop-lever">Your e-book is sent to this email address.</p>'
 '<div class="koop-coderij"><label>Discount code (optional)<input type="text" name="code" autocomplete="off" placeholder="e.g. CLAUDE95-XXXX"></label><button type="button" class="koop-codebtn" data-code-toepassen>Apply</button></div>'
 '<p class="koop-codeok" id="koop-codeok" hidden></p>'
 '<label class="koop-check"><input type="checkbox" name="akkoord" required><span>I agree to the <a href="actievoorwaarden.html" target="_blank" rel="noopener">terms</a> and to digital delivery of my e-book.</span></label>'
 '<p class="koop-fout" id="koop-fout" role="alert" hidden></p>'
 '<button type="submit" class="knop geel koop-betaal">Pay securely</button>'
 '<p class="koop-veilig">Secure payment via Mollie (iDEAL, card and more). No account needed.</p>'
 '</form></div></div>'
)

_SCRIPT = (
 "<script>(function(){"
 "var API=" + _json.dumps(CG_API) + ";var P=" + _MAP_JS + ";"
 "var m=document.getElementById('koop-modal');if(!m)return;"
 "var form=document.getElementById('koop-form');var fout=document.getElementById('koop-fout');var codeOk=document.getElementById('koop-codeok');var huidig=null;var toegepast=null;var bedrag=0;"
 "function fmt(s){return '\\u20ac'+String(s);}"
 "function zetPrijs(prijs,oud){bedrag=parseFloat(String(prijs).replace(',','.'))||0;var el=document.getElementById('koop-prijs');el.innerHTML=(oud?'<span class=\"koop-oud\">'+fmt(oud)+'</span>':'')+fmt(prijs);}"
 "function betaalTekst(){var btn=form.querySelector('.koop-betaal');btn.textContent=(toegepast&&toegepast.gratis)?'Order free with code':'Pay securely';}"
 "function open(id){var p=P[id];if(!p)return;huidig=id;toegepast=null;document.getElementById('koop-naam').textContent=p.naam;zetPrijs(p.prijs);fout.hidden=true;codeOk.hidden=true;form.reset();betaalTekst();m.hidden=false;document.body.style.overflow='hidden';try{if(window.cgEvent)window.cgEvent('begin_checkout',{currency:'EUR',value:bedrag,items:[{item_id:id,item_name:p.naam,price:bedrag,quantity:1}]});}catch(x){}var e=form.querySelector('[name=email]');setTimeout(function(){try{e.focus();}catch(x){}},60);}"
 "function sluit(){m.hidden=true;document.body.style.overflow='';}"
 "document.addEventListener('click',function(ev){var b=ev.target.closest('[data-koop]');if(b){ev.preventDefault();open(b.getAttribute('data-koop'));return;}"
 "if(ev.target.closest('[data-koop-sluit]')||ev.target===m){sluit();}});"
 "document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!m.hidden)sluit();});"
 "form.addEventListener('input',function(ev){if(ev.target.name==='code'&&toegepast){toegepast=null;codeOk.hidden=true;zetPrijs(P[huidig].prijs);betaalTekst();}});"
 "var cbtn=document.querySelector('[data-code-toepassen]');"
 "if(cbtn)cbtn.addEventListener('click',function(){var inp=form.querySelector('[name=code]');var code=(inp.value||'').trim().toUpperCase();if(!code){inp.focus();return;}cbtn.disabled=true;var ocb=cbtn.textContent;cbtn.textContent='\\u2026';fout.hidden=true;"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'checkcode',code:code,items:[{id:huidig,aantal:1}]})}).then(function(r){return r.json().catch(function(){return{};});}).then(function(j){cbtn.disabled=false;cbtn.textContent=ocb;"
 "if(j&&j.ok){toegepast={code:code,gratis:!!j.gratis};zetPrijs(j.nieuw_totaal,P[huidig].prijs);codeOk.textContent=j.gratis?'\\u2705 Free with this code!':'\\u2705 Discount applied: \\u20ac'+j.korting+'.';codeOk.hidden=false;betaalTekst();}"
 "else{toegepast=null;codeOk.hidden=true;zetPrijs(P[huidig].prijs);betaalTekst();fout.textContent='This discount code is not valid, has expired or was already used.';fout.hidden=false;}}).catch(function(){cbtn.disabled=false;cbtn.textContent=ocb;fout.textContent='No connection. Please try again.';fout.hidden=false;});});"
 "form.addEventListener('submit',function(ev){ev.preventDefault();fout.hidden=true;"
 "var email=(form.email.value||'').trim();var naam=(form.naam.value||'').trim();"
 "if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(email)){fout.textContent='Please enter a valid email address.';fout.hidden=false;return;}"
 "if(!form.akkoord.checked){fout.textContent='Please agree to the terms to order.';fout.hidden=false;return;}"
 "var btn=form.querySelector('.koop-betaal');btn.disabled=true;var oud=btn.textContent;btn.textContent='One moment\\u2026';"
 "try{sessionStorage.setItem('cg_boek',JSON.stringify({id:huidig,naam:(P[huidig]||{}).naam||huidig,bedrag:bedrag}));}catch(x){}"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'bestel',taal:'en',items:[{id:huidig,aantal:1}],klant:{naam:naam,email:email},akkoord:true,code:(toegepast?toegepast.code:'')})})"
 ".then(function(r){return r.json().catch(function(){return{};});})"
 ".then(function(j){if(j&&j.gratis){window.location.href='en-books?betaald=1&nr='+encodeURIComponent(j.nr||'');}else if(j&&j.checkout){window.location.href=j.checkout;}else{fout.textContent='Payment is not possible right now. Please try again later.';fout.hidden=false;btn.disabled=false;btn.textContent=oud;}})"
 ".catch(function(){fout.textContent='No connection. Please try again.';fout.hidden=false;btn.disabled=false;btn.textContent=oud;});});"
 "var q=new URLSearchParams(location.search);"
 "if(q.get('betaald')==='1'){var nr=(q.get('nr')||'').replace(/[^A-Za-z0-9-]/g,'');var el=document.createElement('div');el.className='koop-bedankt';"
 "el.innerHTML='<div class=\"koop-bedankt-in\"><strong>Thank you for your order!</strong> Your order'+(nr?' (no. '+nr+')':'')+' is confirmed. Your e-book(s) will be sent to your email address \\u2014 please also check your spam folder. <button type=\"button\" aria-label=\"Close\" data-bedankt-x>&times;</button></div>';"
 "document.body.appendChild(el);el.addEventListener('click',function(ev){if(ev.target.closest('[data-bedankt-x]'))el.remove();});"
 "var sb=null;try{sb=JSON.parse(sessionStorage.getItem('cg_boek')||'null');}catch(_){}var val=sb?(parseFloat(sb.bedrag)||0):0;"
 "(function pur(n2){try{if(window.cgEvent){window.cgEvent('purchase',{transaction_id:nr||('boek-'+Date.now()),currency:'EUR',value:val,items:sb?[{item_id:sb.id,item_name:sb.naam,price:val,quantity:1}]:[]});try{sessionStorage.removeItem('cg_boek');}catch(_){}}else if(n2>0){setTimeout(function(){pur(n2-1);},200);}}catch(x){}})(25);}"
 "})();</script>"
)

BUY_BLOCK = _KOOP_CSS + _HTML + _SCRIPT

_VINK = '<svg viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="currentColor" opacity=".18"/><path d="M6 10.3l2.6 2.6L14.2 7.4" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>'

_BOOKS = [
 (1, "Claude for Beginners", "Work smarter with AI. Starting today.",
  "For anyone who is just starting. In plain English you learn, step by step, how to use Claude in your work, until you have an assistant that knows your business.",
  ["Ask good questions with one simple formula", "Your own assistant that knows your business, prices and tone", "Connect email and calendar safely"],
  ["106 pages", "80 prompts to copy", "30 workflows by profession"], "€29.99"),
 (2, "Programming with Claude AI", "Build your own website or app. Even without experience.",
  "For anyone who wants to build. You learn the basics of HTML, CSS and JavaScript and let Claude do the heavy lifting, while you understand what is happening.",
  ["Your own website, built step by step", "Your own app, with Claude as your partner", "Masterprompts that make AI predictable"],
  ["92 pages", "20 masterprompts", "Cheat sheets + example site"], "€39.99"),
 (3, "Business with Claude AI", "Let AI do the work. You stay in control.",
  "For entrepreneurs who already use Claude. Build a small AI team that prepares marketing, sales, search visibility and admin, while you approve and decide.",
  ["An AI team with memory, limits and daily reports", "Marketing, sales and SEO prepared for you", "Clear rules: what AI may do alone and what never"],
  ["139 pages", "30 masterprompts", "20 work instructions", "12 templates"], "€44.99"),
 (4, "My Masterprompts", "The prompts I use myself, ready to copy.",
  "The complete prompt library behind Collens Group: the eleven masterprompts that run my agency, websites, SEO, marketing and client work, each with an explanation of when and how to use it.",
  ["11 complete masterprompts, ready to adapt", "Diagrams that show how autonomy stays safe", "Templates, a 30-minute method and a workbook"],
  ["114 pages", "11 masterprompts", "13 diagrams and charts", "Templates"], "€34.99"),
]


def _panel(n, title, head, pitch, points, stats, price):
    li = "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in points)
    st = "".join(f"<li>{x}</li>" for x in stats)
    return (f'<article class="boek-paneel boek-p{n}" id="part-{n}"><div class="boek-tekst">'
            f'<p class="boek-deel">Part {n} · {title}</p><h3>{head}</h3><p class="boek-pitch">{pitch}</p>'
            f'<ul class="boek-punten">{li}</ul><ul class="boek-stats">{st}</ul>'
            f'<div class="boek-koop"><div class="boek-prijs">{price}<small>English edition · PDF by email</small></div>'
            f'<p class="knoppen">{_buy(f"en-deel{n}", f"Buy part {n}")}</p></div></div>'
            f'<div class="boek-beeld"><img src="img/boek-visual-deel{n}.png" alt="Cover and inside pages of {title}" width="960" height="900" loading="lazy"></div></article>')


_BUNDLE = ('<div class="bundels"><article class="bundel bundel-top"><img src="img/bundel-claude-compleet.jpg" alt="Bundle Claude AI Complete" width="960" height="540" loading="lazy">'
           '<div class="bundel-tekst"><h3>Claude AI Complete</h3><p>All 4 parts: getting started, building, running a business with AI and the complete masterprompt library. Includes the bonus guide <em>Earning Remotely with Claude AI: 25 masterprompts</em>.</p>'
           '<div class="bundel-prijs"><strong>€84.95</strong><s>€149.96</s><span>Save €65</span></div>'
           + _buy("en-bundel-compleet", "Buy the bundle") + '</div></article></div>')

DETAIL_EN = '<div class="boek-details">' + "".join(_panel(*b) for b in _BOOKS) + '</div>'

BOEK_PAGINAS_EN = [
 {"slug": "en-books", "lang": "en", "kort": "Books",
  "titel": "Books about Claude AI by Jeffrey Collens | Collens Group",
  "desc": "Claude AI Complete by Jeffrey Collens: practical books in plain English about using, building and doing business with AI. Order directly, delivered by email.",
  "h1": "Learn it yourself: books about Claude AI",
  "lead": "Practical books in plain English, written from the daily practice of Collens Group. Every part can be ordered on its own, you pay securely and receive your e-book by email.",
  "knop": ("See the books", "#part-1"),
  "secties": [
   ("The books: which part fits you?", "<p>Four books, four steps. Start where you are now and buy only what you need. Every part is full of practical examples and exercises you can use straight away.</p>" + DETAIL_EN),
   ("Better value as a bundle", "<p>Want more than one part? The bundle costs less than buying them separately, and includes a free bonus guide with 25 masterprompts for earning money remotely.</p>" + _BUNDLE + BUY_BLOCK),
   ("Why this series?",
    "<p>Everything in these books is something we use ourselves: for our own website, our apps and the daily work of our company. What went wrong is in there too, with the rules that prevent it now. Part 1 teaches you to use AI, part 2 to build with it, part 3 to run your business with it, and part 4 gives you the masterprompts behind it all.</p>"),
   ("How do I buy a book?",
    "<p>Order directly on this page: click <strong>Buy</strong> next to the part or bundle you want, enter your email address and pay securely via Mollie (iDEAL, card and more). No account needed. Have a discount code? Enter it in the order window. You receive your e-book by email.</p>")],
  "faq": [
   ("Do I need to read the books in order?", "No. Every book can be read on its own and you only buy the part you need. New to AI? Start with part 1. Want to build websites or apps? Part 2 is next, and you do not need to know how to code. Part 3 is for business owners who already use Claude. Part 4 is the prompt library itself, for anyone who wants to copy and adapt my masterprompts."),
   ("How do I pay and receive the book?", "You order on this page and pay securely via Mollie. No account is needed. After payment, you receive your English e-book by email."),
   ("Can I use the masterprompts and templates?", "Yes, that is what they are for. You may copy and adapt them for your own business and your own clients, also commercially. What is not allowed: sharing or reselling the book or the files themselves. Every copy is a personal licence."),
   ("Do I need a paid Claude subscription?", "You can start part 1 with the free version of Claude. Some features, such as connecting email and calendar or scheduled tasks, need a paid plan. Each book tells you what you need for which part."),
   ("Are these books made by Anthropic?", "No. The books are written by Jeffrey Collens, founder of Collens Group, and are not affiliated with Anthropic, the company that makes Claude. Claude changes quickly, so button names and screens may differ slightly from the book.")],
  "offers": [("Claude for Beginners", 29.99), ("Programming with Claude AI", 39.99), ("Business with Claude AI", 44.99), ("My Masterprompts", 34.99), ("Claude AI Complete bundle", 84.95)],
  "ld": {"@type": "CollectionPage", "name": "Books: the Claude AI Complete series", "inLanguage": "en", "publisher": {"@id": "#org"}},
  "rel": [("en-about.html", "About us"), ("en-ai-automation.html", "AI automation"), ("en.html", "Home")]},
]
