(function(){var m=document.querySelector('.kr-menu'),kop=document.querySelector('.kr-kop'),topc='__TOPC__';
function toon(c){var n=0;document.querySelectorAll('.kr-rij').forEach(function(r){var z=(c==='alle'||r.dataset.cat===c);r.style.display=z?'':'none';if(z)n++;});
var kz=(c==='alle'||c===topc);kop.style.display=kz?'':'none';if(kz)n++;document.querySelector('.kr-leeg').style.display=n?'none':'block';
m.querySelectorAll('a').forEach(function(a){a.classList.toggle('actief',a.dataset.cat===c);});}
m.addEventListener('click',function(ev){var a=ev.target.closest('a');if(!a)return;ev.preventDefault();toon(a.dataset.cat);history.replaceState(null,'','#'+a.dataset.cat);});
var h=location.hash.slice(1);if(h&&m.querySelector('[data-cat="'+h+'"]'))toon(h);})();
