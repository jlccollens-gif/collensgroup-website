# Homepage-hero "Bouwtekening" (16-12-2026).
# De bezoeker typt een idee of kiest een voorbeeld; rechts tekent zich een bouwtekening
# die daarna inkleurt tot een mini-concept. De knop zet het idee in het aanvraagformulier.
# Geen externe bibliotheken; respecteert prefers-reduced-motion.

HERO_BP = r'''<section class="bp-hero" aria-labelledby="kop">
<div class="wrap bp-grid">
<div class="bp-links">
<h1 id="kop"><span class="bp-r1">Je website of app.</span><span class="bp-r2">Eerst gratis zien.</span></h1>
<p class="bp-lead">Voor ondernemers in Nederland en België. Binnen 48 uur krijg je een gratis concept van je website, webshop of app. Bevalt het, dan krijg je een vaste prijs en betaal je pas daarna. Ben je na twee correctierondes niet blij met het ontwerp, dan krijg je je geld terug. Probeer het hieronder alvast.</p>
<form class="bp-form" id="bp-form" autocomplete="off">
<label for="bp-idee">Wat wil je laten maken?</label>
<div class="bp-invoer"><input id="bp-idee" name="bp-idee" type="text" maxlength="90" placeholder="Bijvoorbeeld: website voor mijn kapsalon Studio Noor"><button type="submit" class="knop geel">Teken het</button></div>
<div class="bp-chips" role="group" aria-label="Of kies een voorbeeld">
<button type="button" data-t="kapsalon">Kapsalon</button><button type="button" data-t="restaurant">Restaurant</button><button type="button" data-t="webshop">Webshop</button><button type="button" data-t="app">App</button><button type="button" data-t="game">Game</button>
</div>
</form>
<div class="bp-door"><a class="knop geel" id="bp-stuur" href="#contact">Stuur dit idee en ontvang je echte concept</a><a class="bp-zacht" href="#diensten">Bekijk wat we maken</a></div>
<p class="bp-klein">Website vanaf €795, app vanaf €4.950, eindprijzen zonder btw. Vragen? App Jeffrey: <a href="https://wa.me/31616308229" rel="noopener" style="color:#fff">06 16308229</a>.</p>
</div>
<div class="bp-rechts">
<div class="bp-vel" aria-live="polite">
<svg id="bp-svg" viewBox="0 0 360 300" role="img" aria-label="Voorbeeld van je concept"></svg>
</div>
<ol class="bp-stappen" aria-label="Zo komt je concept tot stand"><li data-s="1">Schets</li><li data-s="2">Ontwerp</li><li data-s="3">Live</li></ol>
</div>
</div>
</section>
<script>
(function(){
var svg=document.getElementById('bp-svg'); if(!svg) return;
var rust=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var T={
 kapsalon:{naam:'Studio Noor',type:'site',p:['#1E2F33','#E8D5BE','#FFFFFF','#2E5E5A'],kop:'Knippen en kleuren',knop:'Maak een afspraak',rij:['Knippen dames','Knippen heren','Kleuren'],prijs:['€42','€29','€65']},
 restaurant:{naam:'Bistro De Haven',type:'site',p:['#2A1B2E','#F2E6CF','#FFFFFF','#7A3B52'],kop:'Vers van de kade',knop:'Reserveer een tafel',rij:['Lunch','Diner','Borrel'],prijs:['€12–17','vanaf €24','vanaf €8']},
 webshop:{naam:'Mila Living',type:'shop',p:['#1D2A44','#F1ECE4','#FFFFFF','#B08A3E'],kop:'Nieuw binnen',knop:'In winkelmand',prijs:['€24,95','€39,00','€18,50']},
 app:{naam:'Jouw app',type:'app',p:['#0F3D3E','#EAF4F1','#FFFFFF','#2BB673'],kop:'Goedemorgen',rij:['Afspraak vandaag','Spaarkaart 7/10','Nieuw bericht']},
 game:{naam:'Jouw merkgame',type:'game',p:['#14305E','#7CC4F2','#FFFFFF','#F2B705']},
 site:{naam:'Jouw bedrijf',type:'site',p:['#14213D','#E8EEF5','#FFFFFF','#2457D6'],kop:'Welkom',knop:'Neem contact op',rij:['Dienst 1','Dienst 2','Dienst 3'],prijs:['','','']}
};
function kies(t){t=(t||'').toLowerCase();
 if(/kap|barb|salon|nagel|beauty|wimper/.test(t))return'kapsalon';
 if(/restaur|caf|bistro|horeca|lunch|bar\b|eet/.test(t))return'restaurant';
 if(/shop|winkel|verkoop|product/.test(t))return'webshop';
 if(/\bapp\b|applicatie|iphone|android/.test(t))return'app';
 if(/game|spel/.test(t))return'game';
 return'site';}
function naamUit(t){var m=(t||'').match(/(?:voor|van)\s+(?:mijn|ons|onze|een)?\s*(?:kapsalon|salon|restaurant|bistro|café|cafe|webshop|winkel|bedrijf|zaak|praktijk)?\s*([A-Z][\wÀ-ÿ'&-]*(?:\s+[A-Z][\wÀ-ÿ'&-]*){0,2})/);return m?m[1].slice(0,22):null;}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
var n=0;
function L(x,y,w,h,r){n++;return '<rect class="bp-l" style="--i:'+n+'" x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+(r||3)+'" pathLength="1"/>';}
function F(x,y,w,h,c,r){return '<rect class="bp-f" style="--i:'+n+'" x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+(r||3)+'" fill="'+c+'"/>';}
function X(x,y,s,c,sz,w,a){return '<text class="bp-f" style="--i:'+n+'" x="'+x+'" y="'+y+'" fill="'+c+'" font-size="'+sz+'" font-weight="'+(w||600)+'"'+(a?' text-anchor="'+a+'"':'')+'>'+esc(s)+'</text>';}
function maat(x1,x2,y,lbl){return '<g class="bp-m"><line x1="'+x1+'" y1="'+y+'" x2="'+x2+'" y2="'+y+'"/><line x1="'+x1+'" y1="'+(y-4)+'" x2="'+x1+'" y2="'+(y+4)+'"/><line x1="'+x2+'" y1="'+(y-4)+'" x2="'+x2+'" y2="'+(y+4)+'"/><text x="'+((x1+x2)/2)+'" y="'+(y-5)+'" text-anchor="middle">'+lbl+'</text></g>';}
function site(d,naam){var p=d.p,o='';n=0;
 o+=L(20,20,320,250,8)+F(20,20,320,250,p[1],8);
 o+=L(20,20,320,30,8)+F(20,20,320,30,p[0],8)+F(20,40,320,10,p[0],0)+X(34,40,naam,p[2],11,700);
 o+=X(326,40,'Menu','#ffffff',8,500,'end');
 o+=L(34,62,170,96)+F(34,62,170,96,p[0],6)+X(46,92,d.kop,p[2],15,800)+X(46,108,naam,p[1],9,500);
 o+=L(46,124,96,22,11)+F(46,124,96,22,p[3],11)+X(94,139,d.knop,'#fff',8,700,'middle');
 o+=L(214,62,112,96,6)+'<g class="bp-f" style="--i:'+n+'"><rect x="214" y="62" width="112" height="96" rx="6" fill="'+p[3]+'" opacity=".85"/><circle cx="270" cy="100" r="22" fill="'+p[1]+'" opacity=".55"/><path d="M226 150 L258 118 L280 140 L298 122 L326 150 Z" fill="'+p[0]+'" opacity=".55"/></g>';
 for(var i=0;i<3;i++){var y=172+i*28;o+=L(34,y,292,22,4)+F(34,y,292,22,p[2],4)+X(44,y+15,d.rij[i],p[0],9,600)+X(318,y+15,d.prijs[i],p[3],9,700,'end');}
 return o+maat(20,340,12,'360 px · mobiel eerst');}
function shop(d,naam){var p=d.p,o='';n=0;
 o+=L(20,20,320,250,8)+F(20,20,320,250,p[1],8);
 o+=L(20,20,320,30,8)+F(20,20,320,30,p[0],8)+F(20,40,320,10,p[0],0)+X(34,40,naam,p[2],11,700)+X(326,40,'Winkelmand (1)',p[3],8,700,'end');
 o+=X(34,72,d.kop,p[0],15,800);
 for(var i=0;i<3;i++){var x=34+i*100;o+=L(x,84,92,150,6)+F(x,84,92,150,p[2],6)+'<g class="bp-f" style="--i:'+n+'"><rect x="'+(x+8)+'" y="92" width="76" height="74" rx="4" fill="'+[p[3],p[0],'#C9B79C'][i]+'" opacity=".8"/></g>'+X(x+8,182,['Vaas','Plaid','Kaars'][i],p[0],9,600)+X(x+8,197,d.prijs[i],p[3],10,800);
  o+=L(x+8,206,76,20,10)+F(x+8,206,76,20,p[0],10)+X(x+46,219,'Koop',p[2],8,700,'middle');}
 o+=L(34,244,292,16,4)+F(34,244,292,16,p[0],4)+X(180,255,'Veilig betalen met iDEAL',p[2],8,600,'middle');
 return o+maat(20,340,12,'webshop · tot 50 producten');}
function app(d,naam){var p=d.p,o='';n=0;
 o+=L(118,10,124,280,22)+F(118,10,124,280,p[0],22);
 o+=L(126,30,108,252,14)+F(126,30,108,252,p[1],14);
 o+=X(136,54,d.kop,p[0],11,800)+X(136,66,naam,p[3],8,700);
 for(var i=0;i<3;i++){var y=78+i*52;o+=L(134,y,92,44,8)+F(134,y,92,44,p[2],8)+'<g class="bp-f" style="--i:'+n+'"><circle cx="150" cy="'+(y+22)+'" r="9" fill="'+p[3]+'" opacity=".85"/></g>'+X(163,y+25,d.rij[i],p[0],6.5,700);}
 o+=L(134,240,92,32,10)+F(134,240,92,32,p[0],10);
 for(var j=0;j<4;j++){o+='<circle class="bp-f" style="--i:'+n+'" cx="'+(148+j*21)+'" cy="256" r="4" fill="'+(j?p[1]:p[3])+'"/>';}
 return o+'<g class="bp-m"><line x1="256" y1="10" x2="256" y2="290"/><line x1="252" y1="10" x2="260" y2="10"/><line x1="252" y1="290" x2="260" y2="290"/><text x="262" y="154">iOS + Android</text></g>';}
function game(d,naam){var p=d.p,o='';n=0;
 o+=L(118,10,124,280,22)+F(118,10,124,280,'#0E1830',22);
 o+=L(126,30,108,252,14)+F(126,30,108,252,p[1],14);
 o+='<g class="bp-f" style="--i:'+n+'"><rect x="126" y="170" width="108" height="112" rx="14" fill="#3FA36B"/><rect x="126" y="170" width="108" height="20" fill="#3FA36B"/><path d="M168 282 L176 170 L184 170 L192 282 Z" fill="#5B6678"/><rect x="178" y="190" width="4" height="12" fill="#fff"/><rect x="178" y="214" width="4" height="12" fill="#fff"/><rect x="178" y="238" width="4" height="12" fill="#fff"/></g>';
 n++;o+='<g class="bp-f" style="--i:'+n+'"><circle cx="150" cy="70" r="12" fill="#FFE07A"/><ellipse cx="206" cy="92" rx="18" ry="7" fill="#fff" opacity=".85"/></g>';
 o+=L(168,236,26,34,5)+F(168,236,26,34,'#E2483D',5)+F(172,242,18,10,'#BFE3FF',2);
 o+=L(134,38,58,18,9)+F(134,38,58,18,'#14213D',9)+X(163,51,'★ 0123','#F2B705',8,800,'middle');
 o+=X(180,128,naam,p[0],10,800,'middle');
 return o+'<g class="bp-m"><line x1="256" y1="10" x2="256" y2="290"/><line x1="252" y1="10" x2="260" y2="10"/><line x1="252" y1="290" x2="260" y2="290"/><text x="262" y="154">speelbaar in je browser</text></g>';}
var tim=[];
function stap(s){[].forEach.call(document.querySelectorAll('.bp-stappen li'),function(li){li.classList.toggle('aan',+li.getAttribute('data-s')<=s);});}
function teken(key,naam){tim.forEach(clearTimeout);tim=[];var d=T[key]||T.site;naam=naam||d.naam;
 var f={site:site,shop:shop,app:app,game:game}[d.type];
 svg.innerHTML=f(d,naam);svg.setAttribute('aria-label','Voorbeeld van een concept voor '+naam);
 svg.setAttribute('data-n',n);
 svg.classList.remove('kleur','teken');
 laatste={key:key,naam:naam};
 if(rust){svg.classList.add('kleur');stap(3);return;}
 void svg.getBoundingClientRect();svg.classList.add('teken');stap(1);
 tim.push(setTimeout(function(){svg.classList.add('kleur');stap(2);},900+n*45));
 tim.push(setTimeout(function(){stap(3);},1700+n*45));}
var laatste={key:'kapsalon',naam:null};
var inv=document.getElementById('bp-idee'),form=document.getElementById('bp-form');
form.addEventListener('submit',function(e){e.preventDefault();var t=inv.value.trim();if(!t){inv.focus();return;}teken(kies(t),naamUit(t));laatste.tekst=t;});
[].forEach.call(document.querySelectorAll('.bp-chips button'),function(b){b.addEventListener('click',function(){[].forEach.call(document.querySelectorAll('.bp-chips button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});teken(b.getAttribute('data-t'));laatste.tekst=null;});});
document.getElementById('bp-stuur').addEventListener('click',function(){var ta=document.querySelector('#contact textarea[name="idee"]');if(!ta)return;var t=laatste.tekst||({kapsalon:'Een website voor mijn kapsalon',restaurant:'Een website voor mijn restaurant',webshop:'Een webshop',app:'Een app voor mijn klanten',game:'Een game voor mijn merk',site:'Een website voor mijn bedrijf'})[laatste.key];if(!ta.value.trim())ta.value=t+'. ';try{ta.focus({preventScroll:true});}catch(e){}});
teken('kapsalon');
})();
</script>'''
