"""English books page (en-books.html), 14-12-2026 (Jeffrey: book purchases via collensgroup.com, also in English).
Same checkout as the Dutch page (edge function "collensgroup"), but with the English editions (product ids en-*).
English editions: delivered by email as PDF; covers on this page are still the Dutch artwork until English covers are made.
"""
import json as _json
from boek_pagina import CG_API, _KOOP_CSS

_PROD = {
 "en-deel1": ("Part 1 — Claude for Beginners", "4.99"),
 "en-deel2": ("Part 2 — Programming with Claude AI", "4.99"),
 "en-deel3": ("Part 3 — Business with Claude AI", "4.99"),
 "en-deel4": ("Part 4 — My Masterprompts", "4.99"),
 "en-reader": ("Claude, Step by Step (the reader)", "4.99"),
 "en-bonus-remote": ("Earning Remotely with Claude AI", "4.99"),
 "en-reader-klas": ("Claude, Step by Step: class licence (up to 25 learners)", "49.00"),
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
 '<details class="koop-cadeau"><summary>\U0001F381 This is a gift</summary><label>Name of the person who gets it<input type="text" name="cnaam" autocomplete="off"></label><label>Their email address<input type="email" name="cemail" autocomplete="off" placeholder="name@example.com"></label><label>Personal message (optional)<textarea name="cbericht" maxlength="400"></textarea></label><p style="font-size:13px;margin:6px 0 0">We email the e-book to them with your name and message. You get a copy of the link too.</p></details>'
 '<label class="koop-check"><input type="checkbox" name="akkoord" required><span>I agree to the <a href="actievoorwaarden.html" target="_blank" rel="noopener">terms</a> and to digital delivery of my e-book.</span></label>'
 '<p class="koop-fout" id="koop-fout" role="alert" hidden></p>'
 '<button type="submit" class="knop geel koop-betaal">Pay securely</button>'
 '<p class="koop-veilig">Secure payment via Mollie (iDEAL, card and more). No account needed.</p>'
 '</form></div></div>'
)

_SCRIPT = (
 "<script>(function(){"
 "var API=" + _json.dumps(CG_API) + ";var P=" + _MAP_JS + ";"
 "try{var rq=new URLSearchParams(location.search).get('ref');if(rq&&/^[a-z0-9-]{2,40}$/i.test(rq))localStorage.setItem('cg_ref',JSON.stringify({r:rq.toLowerCase(),t:Date.now()}));}catch(x){}"
 "function refNu(){try{var o=JSON.parse(localStorage.getItem('cg_ref')||'null');if(o&&Date.now()-o.t<30*864e5)return o.r;}catch(x){}return '';}"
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
 "var cad=null;var ce=(form.cemail&&form.cemail.value||'').trim();if(ce){if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(ce)){fout.textContent='Please enter a valid email address for the gift.';fout.hidden=false;return;}cad={naam:(form.cnaam.value||'').trim(),email:ce,bericht:(form.cbericht.value||'').trim()};}"
 "var btn=form.querySelector('.koop-betaal');btn.disabled=true;var oud=btn.textContent;btn.textContent='One moment\\u2026';"
 "try{sessionStorage.setItem('cg_boek',JSON.stringify({id:huidig,naam:(P[huidig]||{}).naam||huidig,bedrag:bedrag}));}catch(x){}"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'bestel',taal:'en',items:[{id:huidig,aantal:1}],klant:{naam:naam,email:email},akkoord:true,code:(toegepast?toegepast.code:''),cadeau:cad,ref:refNu(),terug:(location.pathname.replace(/^\\/|\\.html$/g,'')||'')})})"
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
  ["112 pages", "December 2026 edition", "80 prompts to copy", "30 workflows by profession"], "€4.99"),
 (2, "Programming with Claude AI", "Build your own website or app. Even without experience.",
  "For anyone who wants to build. You learn the basics of HTML, CSS and JavaScript and let Claude do the heavy lifting, while you understand what is happening.",
  ["Your own website, built step by step", "Your own app, with Claude as your partner", "Masterprompts that make AI predictable"],
  ["97 pages", "December 2026 edition", "20 masterprompts", "Cheat sheets + example site"], "€4.99"),
 (3, "Business with Claude AI", "Let AI do the work. You stay in control.",
  "For entrepreneurs who already use Claude. Build a small AI team that prepares marketing, sales, search visibility and admin, while you approve and decide.",
  ["An AI team with memory, limits and daily reports", "Marketing, sales and SEO prepared for you", "Clear rules: what AI may do alone and what never"],
  ["143 pages", "December 2026 edition", "30 masterprompts", "20 work instructions", "12 templates"], "€4.99"),
 (4, "My Masterprompts", "The prompts I use myself, ready to copy.",
  "The complete prompt library behind Collens Group: the eleven masterprompts that run my agency, websites, SEO, marketing and client work, each with an explanation of when and how to use it.",
  ["11 complete masterprompts, ready to adapt", "Diagrams that show how autonomy stays safe", "Templates, a 30-minute method and a workbook"],
  ["118 pages", "December 2026 edition", "11 masterprompts", "13 diagrams and charts", "Templates"], "€4.99"),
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

# 16-12-2026: bonus guide sold separately
BONUS_PANEL = (
 '<div class="boek-details"><article class="boek-paneel boek-p4" id="earning-remotely"><div class="boek-tekst">'
 '<p class="boek-deel">Guide · Sold separately</p><h3>Earning Remotely with Claude AI</h3>'
 '<p class="boek-pitch">25 masterprompts, explained simply, to find, win and serve clients from anywhere: choose your path, package your offer, find real clients, deliver, get paid and stay safe.</p>'
 '<ul class="boek-punten">' + "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in [
   "25 masterprompts in 8 steps, ready to copy",
   "A 7-day plan to get started",
   "December 2026 edition: ten money-saving tips and the new EU rules"]) + '</ul>'
 '<ul class="boek-stats"><li>16 pages</li><li>25 masterprompts</li><li>7-day plan</li></ul>'
 '<div class="boek-koop"><div class="boek-prijs">€4.99<small>English · PDF by email</small></div>'
 f'<p class="knoppen">{_buy("en-bonus-remote", "Buy the guide")}</p></div></div>'
 '<div class="boek-beeld"><img src="img/boek-visual-bonus.png" alt="Cover and inside page of Earning Remotely with Claude AI" width="960" height="900" loading="lazy"></div></article></div>')

BOEK_PAGINAS_EN = [
 {"slug": "en-books", "lang": "en", "kort": "Books",
  "titel": "Books about Claude AI by Jeffrey Collens | Collens Group",
  "desc": "Practical books by Jeffrey Collens in plain English about Claude AI: using it, building with it and doing business with it. Every book \u20ac4.99, delivered by email.",
  "h1": "Learn it yourself: books about Claude AI",
  "lead": "Practical books in plain English, written from the daily practice of Collens Group. Every book costs \u20ac4.99, you pay securely and receive your e-book by email.",
  "knop": ("See the books", "#part-1"),
  "secties": [
   ("The books: which part fits you?", "<p>Four books, four steps. Start where you are now and buy only what you need. Every part is full of practical examples and exercises you can use straight away.</p>" + DETAIL_EN),
   ("Sold separately: Earning Remotely with Claude AI", "<p>Want to earn with your skills from anywhere? This short guide gives you 25 masterprompts for the whole journey, from your first offer to repeat clients.</p>" + BONUS_PANEL),
   ("Why this series?",
    "<p>Everything in these books is something we use ourselves: for our own website, our apps and the daily work of our company. What went wrong is in there too, with the rules that prevent it now. Part 1 teaches you to use AI, part 2 to build with it, part 3 to run your business with it, and part 4 gives you the masterprompts behind it all.</p>"),
   ("How do I buy a book?",
    "<p>Order directly on this page: click <strong>Buy</strong> next to the book you want, enter your email address and pay securely via Mollie (iDEAL, card and more). Every book costs \u20ac4.99. No account needed. Have a discount code? Enter it in the order window. You receive your e-book by email.</p>" + BUY_BLOCK)],
  "faq": [
   ("Do I need to read the books in order?", "No. Every book can be read on its own and you only buy the part you need. New to AI? Start with part 1. Want to build websites or apps? Part 2 is next, and you do not need to know how to code. Part 3 is for business owners who already use Claude. Part 4 is the prompt library itself, for anyone who wants to copy and adapt my masterprompts."),
   ("How do I pay and receive the book?", "You order on this page and pay securely via Mollie. No account is needed. After payment, you receive your English e-book by email."),
   ("Can I use the masterprompts and templates?", "Yes, that is what they are for. You may copy and adapt them for your own business and your own clients, also commercially. What is not allowed: sharing or reselling the book or the files themselves. Every copy is a personal licence."),
   ("Do I need a paid Claude subscription?", "You can start part 1 with the free version of Claude. Some features, such as connecting email and calendar or scheduled tasks, need a paid plan. Each book tells you what you need for which part."),
   ("Are these books made by Anthropic?", "No. The books are written by Jeffrey Collens, founder of Collens Group, and are not affiliated with Anthropic, the company that makes Claude. Claude changes quickly, so button names and screens may differ slightly from the book.")],
  "offers": [("Claude, Step by Step (reader)", 4.99), ("Claude for Beginners", 4.99), ("Programming with Claude AI", 4.99), ("Business with Claude AI", 4.99), ("My Masterprompts", 4.99), ("Earning Remotely with Claude AI", 4.99)],
  "ld": {"@type": "CollectionPage", "name": "Books: the Claude AI Complete series", "inLanguage": "en", "publisher": {"@id": "#org"}},
  "rel": [("en-about.html", "About us"), ("en-ai-automation.html", "AI automation"), ("en.html", "Home")]},
]


# ---------- 15-12-2026: Claude, Step by Step (the reader, B1 English) + free quiz + free chapter opt-in ----------
LEADS_API = "https://eyrfizayagcwaxbxyeuh.supabase.co/functions/v1/cg-leads"

READER_PANEL = (
 '<div class="boek-details"><article class="boek-paneel boek-p5" id="reader"><div class="boek-tekst">'
 '<p class="boek-deel">New · The reader in easy English</p><h3>Claude, Step by Step</h3>'
 '<p class="boek-pitch">All four books in one reader, written in simple English (level B1). Short sentences, clear steps, 26 pictures and a test after every chapter, with the answers on the back of the page.</p>'
 '<ul class="boek-punten">' + "".join(f"<li>{_VINK}<span>{p}</span></li>" for p in [
   "From your first question to your own AI team",
   "24 chapters, 24 tests, a final test and a word list",
   "Facts checked on 15 December 2026"]) + '</ul>'
 '<ul class="boek-stats"><li>157 pages</li><li>26 pictures</li><li>24 tests + answers</li></ul>'
 '<div class="boek-koop"><div class="boek-prijs">€4.99<small>English (B1) · PDF by email</small></div>'
 f'<p class="knoppen">{_buy("en-reader", "Buy the reader")} <a class="knop" href="en-claude-step-by-step.html">Free quiz + free chapter</a></p></div></div>'
 '<div class="boek-beeld"><img src="img/boek-visual-reader.png" alt="Cover and inside pages of Claude, Step by Step" width="960" height="900" loading="lazy"></div></article></div>')

_QUIZ = [
 ("Which company makes Claude?", ["Google", "Anthropic", "Microsoft"], 1, "Claude is made by Anthropic. Chapter 1."),
 ("What is a “hallucination” in AI?", ["A picture made by AI", "An answer that sounds true but is not true", "A very long answer"], 1, "That is why you always check important facts. Chapter 1."),
 ("A good question has four parts: Role, Task, Context and Format. What is “Context”?", ["What Claude must know", "How long the answer must be", "Who Claude should be"], 0, "Context is the background Claude needs. Chapter 3."),
 ("Where do you put fixed rules that Claude reads in every chat about one subject?", ["In a new chat each time", "In the instructions of a project", "In your email signature"], 1, "Project instructions are read at the start of every chat in that project. Chapter 5."),
 ("Which of these should you never paste into a chat?", ["Your type of business", "A public product description", "Passwords and bank numbers"], 2, "Never share passwords, codes, bank or ID numbers. Chapter 11."),
 ("What does CSS do on a website?", ["The look: colours, fonts and layout", "It stores the customer data", "It sends the emails"], 0, "HTML is the structure, CSS the look, JavaScript the actions. Chapter 13."),
 ("In the Netherlands, may you send a cold marketing email to a sole trader (eenmanszaak)?", ["Yes, always", "No, not without their consent first", "Only on Mondays"], 1, "Sole traders are protected like private persons. Chapter 19."),
 ("Which action should an AI helper always ask you about first?", ["Making a draft", "Doing research", "Spending money or deleting things"], 2, "Money, contracts, deleting and publishing: always ask first. Chapter 23."),
]

def _quiz_html():
    qs = ""
    for i, (q, opts, good, why) in enumerate(_QUIZ):
        lab = "".join(f'<label data-o="{j}"><input type="radio" name="q{i}" value="{j}">{o}</label>' for j, o in enumerate(opts))
        qs += f'<li class="q" data-good="{good}"><p>{q}</p>{lab}<p class="uitleg">{why}</p></li>'
    return ('<form class="quiz" id="quiz" novalidate><ol>' + qs + '</ol>'
            '<button type="submit" class="knop geel">Show my score</button>'
            '<div class="quiz-score" id="quiz-score" role="status"></div></form>')

_OPTIN = (
 '<form class="optin" id="optin" novalidate><h3>Get chapter 1 free</h3>'
 '<p>The complete first chapter as a PDF, with the test and the answers on the back. We send it to your email.</p>'
 '<label>Your first name (optional)<input type="text" name="naam" autocomplete="given-name"></label>'
 '<label>Email address<input type="email" name="email" autocomplete="email" required placeholder="name@example.com"></label>'
 '<label class="hp" aria-hidden="true">Leave empty<input type="text" name="hp" tabindex="-1" autocomplete="off"></label>'
 '<label class="check"><input type="checkbox" name="ok" required><span>Yes, send me the free chapter and two more emails with a tip and the offer for the full book. I can unsubscribe at any time.</span></label>'
 '<button type="submit" class="knop geel">Send me chapter 1</button>'
 '<p class="klein">We use your email only for this. No spam, no sharing. Every email has an unsubscribe link. See our <a href="privacy.html" style="color:#F2B705">privacy statement</a>.</p>'
 '<div id="optin-uit" role="status"></div></form>')

_LP_SCRIPT = (
 "<script>(function(){"
 "var API=" + _json.dumps(LEADS_API) + ";var score=null;"
 "var q=new URLSearchParams(location.search);var m=document.getElementById('lp-melding');"
 "if(m){var t='';if(q.get('unsubscribed')==='1')t='You are unsubscribed. You will not get any more emails from us.';"
 "else if(q.get('link')==='expired')t='This download link has expired. Fill in the form below and we send you a new one.';"
 "else if(q.get('link'))t='This link does not work. Fill in the form below and we send you a new one.';"
 "if(t){m.textContent=t;m.hidden=false;}}"
 "var f=document.getElementById('quiz');if(f)f.addEventListener('submit',function(e){e.preventDefault();var n=0,leeg=0;"
 "f.querySelectorAll('li.q').forEach(function(li,i){var g=li.getAttribute('data-good');var c=li.querySelector('input:checked');"
 "li.classList.remove('goed','fout');li.querySelectorAll('label').forEach(function(l){l.classList.remove('juist','gekozen');if(l.getAttribute('data-o')===g)l.classList.add('juist');});"
 "if(!c){leeg++;li.classList.add('fout');return;}c.parentNode.classList.add('gekozen');if(c.value===g){n++;li.classList.add('goed');}else li.classList.add('fout');});"
 "f.classList.add('klaar');score=n;var s=document.getElementById('quiz-score');s.style.display='block';"
 "var tip=n>=7?'Great start. The book takes you further: building websites and apps, an AI team and your own masterprompts.':(n>=4?'A good base. The explanation under each question shows the chapter where you learn it.':'No problem: that is why the book starts at the very beginning. The explanation under each question shows the chapter.');"
 "s.innerHTML='Your score: <strong>'+n+' / 8</strong><br>'+tip+' <a href=\"#free\" style=\"color:#F2B705\">Get chapter 1 free</a> or <a href=\"#buy\" style=\"color:#F2B705\">get the full book</a>.';"
 "try{if(window.cgEvent)window.cgEvent('quiz_complete',{score:n});}catch(x){}});"
 "var o=document.getElementById('optin');if(o)o.addEventListener('submit',function(e){e.preventDefault();var u=document.getElementById('optin-uit');"
 "var em=o.email.value.trim();if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(em)){u.innerHTML='<p class=\"err\">Please enter a valid email address.</p>';return;}"
 "if(!o.ok.checked){u.innerHTML='<p class=\"err\">Please tick the box so we may email you the chapter.</p>';return;}"
 "var b=o.querySelector('button');b.disabled=true;"
 "fetch(API,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({actie:'aanmelden',email:em,naam:o.naam.value.trim(),score:score,toestemming:true,hp:o.hp.value,bron:'reader-page'})})"
 ".then(function(r){return r.json().catch(function(){return{};});}).then(function(j){if(j&&j.ok){o.querySelectorAll('label,button').forEach(function(x){x.style.display='none';});"
 "u.innerHTML='<p class=\"ok\">Done! Check your inbox for an email from info@collensgroup.com and click the button to download chapter 1. Not there in 5 minutes? Look in your spam folder.</p>';"
 "try{if(window.cgEvent)window.cgEvent('generate_lead',{source:'reader_free_chapter'});}catch(x){}}"
 "else{b.disabled=false;u.innerHTML='<p class=\"err\">'+((j&&j.fout)||'Something went wrong. Please try again later.')+'</p>';}})"
 ".catch(function(){b.disabled=false;u.innerHTML='<p class=\"err\">Something went wrong. Please try again later.</p>';});});"
 "})();</script>")

_BUYBOX = (
 '<div class="bundels" id="buy"><article class="bundel bundel-top"><img src="img/boek-visual-reader.png" alt="Claude, Step by Step: cover and inside pages" width="960" height="900" loading="lazy">'
 '<div class="bundel-tekst"><h3>Claude, Step by Step</h3><p>157 pages in simple English (B1). 24 chapters with clear steps, 26 pictures, a test after every chapter with the answers on the back, a final test and a word list. PDF, sent to your email after payment.</p>'
 '<div class="bundel-prijs"><strong>€4.99</strong><span>One payment, no subscription</span></div>'
 + _buy("en-reader", "Buy the book") + '</div></article></div>')

READER_PAGE = {
 "slug": "en-claude-step-by-step", "lang": "en", "kort": "Claude, Step by Step",
 "titel": "Claude, Step by Step: learn Claude AI in easy English | Collens Group",
 "desc": "Learn Claude AI step by step in simple English (B1): 24 chapters, pictures and a test after every chapter. Take the free 2-minute quiz and get chapter 1 free.",
 "h1": "Claude, Step by Step",
 "lead": "Learn Claude AI in simple English, one clear step at a time. From your first question to your own AI team, with a test after every chapter. Start with the free 2-minute quiz.",
 "knop": ("Get the book – €4.99", "#buy"),
 "secties": [
  ("How well do you know Claude? Free quiz, 2 minutes",
   '<p class="lp-melding" id="lp-melding" hidden></p><p>Eight questions from the book. You see your score and, for every question, the chapter where you learn it.</p>' + _quiz_html()),
  ("Read chapter 1 for free", '<div id="free"></div><p>Try the book before you buy it. Chapter 1 explains what Claude is, what it does well and where you must check it, with the first test and the answers.</p>' + _OPTIN),
  ("What is in the book?",
   '<p>Everything from the four Claude AI books by Jeffrey Collens, rewritten in simple English. Every chapter has the same parts: what you will learn, the explanation in small pieces, a step-by-step task, a short summary, new words and a test.</p>'
   '<ul><li><strong>Part 1 – Using Claude every day.</strong> Getting started, asking good questions, ten everyday jobs, projects, memory, files, research and sources, connecting your apps, scheduled tasks, safety and privacy, and earning money honestly with your new skills.</li>'
   '<li><strong>Part 2 – Building with Claude.</strong> HTML, CSS and JavaScript explained simply, your own website and hosting, a first app with a database, testing and fixing problems.</li>'
   '<li><strong>Part 3 – Business with an AI team.</strong> Roles and limits for AI helpers, marketing that sounds human, finding customers the right way, SEO and digital products, admin and a 90-day plan.</li>'
   '<li><strong>Part 4 – Masterprompts.</strong> What a masterprompt is, how to give AI freedom with safe limits, and how to write your own in 30 minutes.</li></ul>'
   '<p><img src="img/boek-visual-reader.png" alt="Inside pages of Claude, Step by Step with pictures and a test" width="960" height="900" loading="lazy" style="max-width:520px;width:100%;height:auto"></p>'),
  ("Get the full book", _BUYBOX),
  ("Give it as a gift", '<p>Looking for a Christmas present for someone who wants to learn AI? Click <strong>Buy the book</strong> and open <strong>This is a gift</strong>. Fill in their name, their email address and, if you like, a personal message. After your payment they receive the e-book by email within minutes, with your name and message. You get a copy of the link as well, so you can also print it or forward it yourself.</p>'),
  ("For teachers and language schools", '<p>The book works well in class: simple English at level B1, short chapters and a test after every chapter with the answers on the back. With the <strong>class licence</strong> you may share the PDF with up to 25 learners in one course or group, for as long as that course runs. You may not post it publicly online.</p>'
   '<div class="bundels"><article class="bundel"><div class="bundel-tekst"><h3>Class licence</h3><p>One PDF for you and up to 25 learners in one course or group. You receive it by email after payment. Need an invoice for your school, or a licence for more learners? Email info@collensgroup.com.</p>'
   '<div class="bundel-prijs"><strong>€49</strong><span>One payment, for one course or group</span></div>' + _buy("en-reader-klas", "Buy the class licence") + '</div></article></div>'),
  ("Questions before you buy?", '<p>Email <a href="mailto:info@collensgroup.com">info@collensgroup.com</a>. Jeffrey answers every email himself.</p>' + BUY_BLOCK + _LP_SCRIPT),
 ],
 "faq": [
  ("Who is this book for?", "For anyone who wants to learn Claude AI and prefers simple English: beginners, people who speak English as a second language, students, freelancers and small business owners. You do not need any technical knowledge."),
  ("What does level B1 mean?", "B1 is an intermediate level of English. The sentences are short, hard words are explained the first time you meet them, and you can find them again in the word list at the back."),
  ("How do the tests work?", "Every chapter ends with a test of 8 questions on its own page. The correct answers are on the back of that page, so you can answer first and then check. If you print the book on both sides of the paper, this works on paper too."),
  ("Is this the same as the four separate books?", "It covers the content of all four books, but shorter and in simpler English, with tests. The separate books go deeper and have many more ready-made prompts. If you want all the details, get the separate books: they are \u20ac4.99 each too."),
  ("How do I receive the book?", "You pay securely via Mollie (iDEAL, card and more). After payment you get an email with a download link for the PDF. No account is needed."),
  ("Can I give the book as a gift?", "Yes. In the order window, open “This is a gift” and fill in the name and email address of the person who gets it. They receive the e-book by email with your name and an optional personal message."),
  ("What is the class licence?", "For teachers and language schools: you may share the PDF with up to 25 learners in one course or group, for as long as that course runs. It costs €49, one payment. You may not post the PDF publicly online."),
  ("Is this book made by Anthropic?", "No. It is written by Jeffrey Collens of Collens Group and is not affiliated with Anthropic, the company that makes Claude. Claude changes quickly; the facts in the book were checked on 15 December 2026."),
 ],
 "offers": [("Claude, Step by Step (PDF)", 4.99), ("Claude, Step by Step: class licence", 49.00)],
 "ld": {"@type": "Book", "name": "Claude, Step by Step", "inLanguage": "en", "bookFormat": "https://schema.org/EBook", "numberOfPages": 157,
        "author": {"@type": "Person", "name": "Jeffrey Collens"}, "publisher": {"@id": "#org"},
        "offers": {"@type": "Offer", "price": "4.99", "priceCurrency": "EUR", "availability": "https://schema.org/InStock"}},
 "rel": [("en-books.html", "All books"), ("en-ai-automation.html", "AI automation"), ("en.html", "Home")],
}
BOEK_PAGINAS_EN[0]["secties"].insert(0, ("New: everything in one easy-English reader", "<p>Want to learn it all in simple English, with a test after every chapter? Start here.</p>" + READER_PANEL))
BOEK_PAGINAS_EN.append(READER_PAGE)
