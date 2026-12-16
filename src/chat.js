/* Chat-adviseur van Collens Group. Verschijnt alleen als /api/chat meldt dat hij actief is. */
(() => {
  const TAAL = (document.documentElement.lang || "nl").slice(0, 2);
  const T = {
    nl: { spreek: "Spreek je vraag in", stop: "Stop en verstuur", luistert: "Luistert… tik op ■ om te versturen", nietgehoord: "Ik verstond het niet. Probeer het nog eens of typ je vraag.", knop: "Vraag het de Collens-assistent (AI)", kort: "Assistent", titel: "Collens-assistent · AI", sub: "Collens Group · 24/7 online", sluit: "Sluiten", plek: "Typ je vraag…", stuur: "Versturen",
          hallo: "Hoi! Ik help je graag kiezen. Weet je nog niet precies wat je nodig hebt? Vertel wat je wilt bereiken, dan denk ik met je mee en adviseer ik welke oplossing en welk pakket passen.",
          snel: ["Ik weet nog niet wat ik nodig heb", "Wat kost een website?", "Ik heb een idee voor een app"], denkt: "Assistent typt…", fout: "Sorry, dat lukte even niet. Probeer het nog eens, of mail naar info@collensgroup.com.",
          noot: "De Collens-assistent is AI (Claude), geen mens. Deel geen gevoelige gegevens.", privacy: "Privacy", opnieuw: "Nieuw gesprek", klaar: "Doorgestuurd: we mailen je zo snel mogelijk." },
    en: { spreek: "Speak your question", stop: "Stop and send", luistert: "Listening… tap ■ to send", nietgehoord: "I didn't catch that. Please try again or type your question.", knop: "Not sure? Ask our advisor", kort: "Advice", titel: "Online advisor", sub: "Collens Group · online 24/7", sluit: "Close", plek: "Type your question…", stuur: "Send",
          hallo: "Hi! I'm happy to help you choose. Not sure exactly what you need? Tell me what you want to achieve and I'll think along and recommend the solution and package that fit.",
          snel: ["I'm not sure what I need", "How much is a website?", "I have an idea for an app"], denkt: "Advisor is typing…", fout: "Sorry, something went wrong. Please try again, or email info@collensgroup.com.",
          noot: "You're chatting with an AI advisor (Claude). Don't share sensitive information.", privacy: "Privacy", opnieuw: "New chat", klaar: "Sent: we'll email you as soon as possible." },
    de: { spreek: "Frage einsprechen", stop: "Stoppen und senden", luistert: "Hört zu… tippen Sie auf ■ zum Senden", nietgehoord: "Das habe ich nicht verstanden. Bitte erneut versuchen oder tippen.", knop: "Unsicher? Fragen Sie den Berater", kort: "Beratung", titel: "Online-Berater", sub: "Collens Group · 24/7 online", sluit: "Schließen", plek: "Ihre Frage…", stuur: "Senden",
          hallo: "Hallo! Ich helfe Ihnen gern bei der Wahl. Sie wissen noch nicht genau, was Sie brauchen? Erzählen Sie, was Sie erreichen möchten, dann denke ich mit und empfehle die passende Lösung.",
          snel: ["Ich weiß noch nicht, was ich brauche", "Was kostet eine Website?", "Ich habe eine App-Idee"], denkt: "Berater schreibt…", fout: "Entschuldigung, das hat nicht geklappt. Bitte erneut versuchen oder an info@collensgroup.com schreiben.",
          noot: "Sie chatten mit einem KI-Berater (Claude). Teilen Sie keine sensiblen Daten.", privacy: "Datenschutz", opnieuw: "Neues Gespräch", klaar: "Weitergeleitet: Wir melden uns so schnell wie möglich per E-Mail." },
    fr: { spreek: "Dites votre question", stop: "Arrêter et envoyer", luistert: "À l’écoute… touchez ■ pour envoyer", nietgehoord: "Je n'ai pas compris. Réessayez ou écrivez votre question.", knop: "Un doute ? Demandez au conseiller", kort: "Conseil", titel: "Conseiller en ligne", sub: "Collens Group · en ligne 24h/24", sluit: "Fermer", plek: "Votre question…", stuur: "Envoyer",
          hallo: "Bonjour ! Je vous aide volontiers à choisir. Vous ne savez pas encore ce qu'il vous faut ? Dites-moi ce que vous voulez accomplir, je réfléchis avec vous et vous recommande la bonne solution.",
          snel: ["Je ne sais pas ce qu'il me faut", "Combien coûte un site web ?", "J'ai une idée d'application"], denkt: "Le conseiller écrit…", fout: "Désolé, une erreur s'est produite. Réessayez ou écrivez à info@collensgroup.com.",
          noot: "Vous discutez avec un conseiller IA (Claude). Ne partagez pas d'informations sensibles.", privacy: "Confidentialité", opnieuw: "Nouvelle discussion", klaar: "Envoyé : nous vous écrirons au plus vite." },
    es: { spreek: "Di tu pregunta", stop: "Parar y enviar", luistert: "Escuchando… toca ■ para enviar", nietgehoord: "No lo he entendido. Inténtalo de nuevo o escribe tu pregunta.", knop: "¿Dudas? Pregunta al asesor", kort: "Asesor", titel: "Asesor en línea", sub: "Collens Group · en línea 24/7", sluit: "Cerrar", plek: "Escribe tu pregunta…", stuur: "Enviar",
          hallo: "¡Hola! Te ayudo a elegir. ¿Aún no sabes exactamente lo que necesitas? Cuéntame qué quieres conseguir y pienso contigo qué solución y paquete te encajan.",
          snel: ["No sé qué necesito", "¿Cuánto cuesta una web?", "Tengo una idea para una app"], denkt: "El asesor escribe…", fout: "Lo siento, algo falló. Inténtalo de nuevo o escribe a info@collensgroup.com.",
          noot: "Hablas con un asesor de IA (Claude). No compartas datos sensibles.", privacy: "Privacidad", opnieuw: "Nueva conversación", klaar: "Enviado: te escribiremos lo antes posible." },
    th: { spreek: "พูดคำถามของคุณ", stop: "หยุดและส่ง", luistert: "กำลังฟัง… แตะ ■ เพื่อส่ง", nietgehoord: "ฟังไม่ชัด ลองอีกครั้งหรือพิมพ์คำถามของคุณ", knop: "ยังไม่แน่ใจ? ถามที่ปรึกษา", kort: "ปรึกษา", titel: "ที่ปรึกษาออนไลน์", sub: "Collens Group · ออนไลน์ 24/7", sluit: "ปิด", plek: "พิมพ์คำถามของคุณ…", stuur: "ส่ง", hallo: "สวัสดี! ยินดีช่วยคุณเลือก ยังไม่แน่ใจว่าต้องการอะไรใช่ไหม? บอกเราว่าคุณอยากทำอะไรให้สำเร็จ แล้วเราจะช่วยคิดและแนะนำโซลูชันกับแพ็กเกจที่เหมาะสม", snel: ["ยังไม่รู้ว่าต้องการอะไร", "ทำเว็บไซต์ราคาเท่าไร?", "ฉันมีไอเดียแอป"], denkt: "ที่ปรึกษากำลังพิมพ์…", fout: "ขออภัย เกิดข้อผิดพลาด ลองอีกครั้ง หรืออีเมลถึง info@collensgroup.com", noot: "คุณกำลังคุยกับที่ปรึกษา AI (Claude) โปรดอย่าแชร์ข้อมูลที่ละเอียดอ่อน", privacy: "ความเป็นส่วนตัว", opnieuw: "เริ่มแชทใหม่", klaar: "ส่งแล้ว: เราจะอีเมลถึงคุณโดยเร็วที่สุด" },
    my: { spreek: "မေးခွန်းကို အသံဖြင့်ပြောပါ", stop: "ရပ်ပြီး ပို့ရန်", luistert: "နားထောင်နေသည်… ပို့ရန် ■ ကိုနှိပ်ပါ", nietgehoord: "နားမလည်ပါ။ ထပ်ကြိုးစားပါ သို့မဟုတ် မေးခွန်းကို ရိုက်ထည့်ပါ။", knop: "မသေချာဘူးလား။ အကြံပေးကို မေးပါ", kort: "အကြံပေး", titel: "အွန်လိုင်းအကြံပေး", sub: "Collens Group · 24/7 အွန်လိုင်း", sluit: "ပိတ်ရန်", plek: "မေးခွန်းကို ရိုက်ထည့်ပါ…", stuur: "ပို့ရန်", hallo: "မင်္ဂလာပါ။ ရွေးချယ်ရာတွင် ကူညီပေးပါမည်။ ဘာလိုအပ်သလဲ မသေချာသေးဘူးလား။ သင်ရရှိလိုသည်ကို ပြောပြပါ၊ အတူစဉ်းစားပြီး သင့်တော်သော ဖြေရှင်းချက်နှင့် ပက်ကေ့ချ်ကို အကြံပြုပါမည်။", snel: ["ဘာလိုအပ်သလဲ မသိသေးပါ", "ဝဘ်ဆိုက်တစ်ခု ဘယ်လောက်ကျသလဲ။", "အက်ပ်အိုင်ဒီယာ ရှိပါတယ်"], denkt: "အကြံပေး စာရိုက်နေသည်…", fout: "တောင်းပန်ပါသည်၊ အမှားတစ်ခုဖြစ်သွားသည်။ ထပ်ကြိုးစားပါ သို့မဟုတ် info@collensgroup.com သို့ အီးမေးလ်ပို့ပါ။", noot: "သင်သည် AI အကြံပေး (Claude) နှင့် စကားပြောနေသည်။ အရေးကြီးသော ကိုယ်ရေးအချက်အလက်များ မမျှဝေပါနှင့်။", privacy: "ကိုယ်ရေးလုံခြုံမှု", opnieuw: "စကားဝိုင်းအသစ်", klaar: "ပို့ပြီးပါပြီ- အမြန်ဆုံး အီးမေးလ်ဖြင့် ပြန်ကြားပါမည်။" },
  }[TAAL] || null;
  if (!T) return;
  const SLEUTEL = "cg-chat-v1";

  const css = `
.cg-fab[hidden],.cg-paneel[hidden],.chat-blok[hidden]{display:none!important}
.cg-fab{position:fixed;right:18px;bottom:18px;z-index:50;display:flex;align-items:center;gap:10px;background:#14213D;color:#fff;border:0;border-radius:999px;padding:12px 18px 12px 14px;font:700 16px/1.2 "Atkinson Hyperlegible",system-ui,sans-serif;box-shadow:0 10px 30px rgba(14,24,48,.28);cursor:pointer}
.cg-fab:hover{background:#2457D6}.cg-fab .cg-stip{width:9px;height:9px;border-radius:50%;background:#22C55E;box-shadow:0 0 0 3px rgba(34,197,94,.25)}
.cg-fab .cg-ico{display:none;width:24px;height:24px}.cg-fab{transition:padding .25s,background .2s}.cg-fab.cg-mini{width:56px;height:56px;padding:0;justify-content:center}@media (max-width:520px){.cg-fab.cg-mini{width:46px;height:46px}}.cg-fab.cg-mini .cg-lang,.cg-fab.cg-mini .cg-kort,.cg-fab.cg-mini .cg-stip{display:none!important}.cg-fab.cg-mini .cg-ico{display:block}.cg-fab.cg-mini:hover::after,.cg-fab.cg-mini:focus-visible::after{content:attr(aria-label);position:absolute;right:66px;white-space:nowrap;background:#14213D;color:#fff;padding:8px 12px;border-radius:8px;font-size:14px}.cg-fab .cg-kort{display:none}@media (max-width:520px){.cg-fab .cg-lang{display:none}.cg-fab .cg-kort{display:inline}}
.cg-paneel{position:fixed;right:18px;bottom:18px;z-index:60;width:min(410px,calc(100vw - 24px));height:min(640px,calc(100vh - 36px));display:flex;flex-direction:column;background:#F4F1EA;border-radius:24px;box-shadow:0 30px 70px -10px rgba(14,24,48,.45),0 0 0 1px rgba(14,24,48,.06);overflow:hidden;font-family:"Atkinson Hyperlegible",system-ui,sans-serif;animation:cgin .22s ease-out}
@keyframes cgin{from{opacity:0;transform:translateY(12px) scale(.98)}}
@media (max-width:520px){.cg-paneel{right:0;bottom:0;width:100vw;height:100dvh;border-radius:0}}
.cg-kop{display:flex;align-items:center;gap:12px;background:linear-gradient(135deg,#1B2C52 0%,#14213D 100%);color:#fff;padding:16px 12px 16px 18px}
.cg-av{position:relative;flex:none}.cg-av img{width:42px;height:42px;border-radius:14px;background:#fff;padding:5px;box-sizing:border-box;display:block}
.cg-av i{position:absolute;right:-2px;bottom:-2px;width:12px;height:12px;border-radius:50%;background:#22C55E;border:2px solid #14213D}
.cg-kop b{display:block;font-size:17px;letter-spacing:-.01em}.cg-kop small{color:#C9D3E6;font-size:13px}
.cg-kop .cg-acties{margin-left:auto;display:flex;gap:2px}.cg-kop button{display:grid;place-items:center;width:38px;height:38px;background:transparent;border:0;color:#fff;cursor:pointer;border-radius:12px;padding:0}
.cg-kop button:hover{background:rgba(255,255,255,.12)}
.cg-log{flex:1;overflow-y:auto;padding:18px 16px 12px;display:flex;flex-direction:column;gap:10px;background:#F4F1EA}
.cg-b{max-width:86%;padding:11px 14px;border-radius:18px;font-size:15.5px;line-height:1.5;white-space:pre-wrap;overflow-wrap:anywhere}
.cg-b.bot{background:#fff;color:#22304D;border-top-left-radius:6px;align-self:flex-start;box-shadow:0 1px 2px rgba(14,24,48,.06)}
.cg-wie{display:block;font-size:12px;font-weight:800;color:#B07F00;margin-bottom:3px;white-space:normal}
.cg-b.jij{background:#14213D;color:#fff;border-top-right-radius:6px;align-self:flex-end}
.cg-b a{color:#2457D6;font-weight:700}.cg-b ul{margin:4px 0;padding-left:20px;white-space:normal}
.cg-b.denkt{color:#5A6782;padding:13px 16px}.cg-b.ok{background:#E8F7EE;color:#14532D}
.cg-typ{display:inline-flex;gap:5px;align-items:center;height:12px}.cg-typ i{width:7px;height:7px;border-radius:50%;background:#9AA6BA;animation:cgtyp 1.2s infinite ease-in-out}
.cg-typ i:nth-child(2){animation-delay:.15s}.cg-typ i:nth-child(3){animation-delay:.3s}
@keyframes cgtyp{0%,60%,100%{transform:none;opacity:.5}30%{transform:translateY(-4px);opacity:1}}
.cg-snel{display:flex;flex-wrap:wrap;gap:8px;margin-top:2px}
.cg-snel button{background:#fff;border:1.5px solid #D9D2C3;color:#14213D;border-radius:14px;padding:9px 13px;font:700 14px/1.25 "Atkinson Hyperlegible",system-ui,sans-serif;cursor:pointer;text-align:left;transition:border-color .15s,background .15s}
.cg-snel button.zacht{background:#FCEFC4;border-color:#FCEFC4;color:#5C4300}
.cg-snel button:hover{border-color:#F2B705}.cg-snel button.zacht:hover{background:#F9E3A0;border-color:#F9E3A0}
.cg-kaarten{display:flex;flex-direction:column;gap:6px;align-self:flex-start;width:86%;margin-top:-2px}
.cg-kaart{display:flex;align-items:center;gap:11px;background:#fff;border:1px solid #E6E0D2;border-radius:14px;padding:9px 12px 9px 9px;color:#14213D;text-decoration:none;font-weight:700;font-size:14.5px;transition:border-color .15s,transform .15s}
.cg-kaart:hover{border-color:#F2B705;transform:translateX(2px)}
.cg-ico{flex:none;width:34px;height:34px;border-radius:10px;background:#14213D;color:#F2B705;display:grid;place-items:center}
.cg-kt{flex:1;line-height:1.3}.cg-kaart>svg{flex:none;color:#B07F00}
.cg-form{display:flex;gap:8px;align-items:flex-end;padding:10px 12px;border-top:1px solid #E6E0D2;background:#F4F1EA}
.cg-form textarea{flex:1;resize:none;border:1.5px solid #E1DACB!important;border-radius:16px;padding:12px 14px;font:16px/1.35 "Atkinson Hyperlegible",system-ui,sans-serif;height:48px;min-height:48px!important;max-height:120px;margin:0!important;background:#fff!important;color:#22304D!important;width:auto!important;box-sizing:border-box}
.cg-form textarea::placeholder{color:#8A8475}
.cg-form textarea:focus{outline:none;border-color:#14213D!important}
.cg-form button{flex:none;width:48px;height:48px;border-radius:50%;border:0;padding:0;display:grid;place-items:center;cursor:pointer}
.cg-form .cg-stuur{background:#14213D;color:#F2B705}.cg-form .cg-stuur:hover{background:#22345E}
.cg-form button:disabled{opacity:.45;cursor:default}
.cg-form .cg-mic{background:#fff;border:1.5px solid #E1DACB;color:#14213D;font-size:19px}.cg-form .cg-mic[hidden]{display:none}
.cg-form .cg-mic.aan{background:#C2410C;border-color:#C2410C;color:#fff;animation:cgpuls 1.2s ease-in-out infinite}
@keyframes cgpuls{50%{box-shadow:0 0 0 6px rgba(194,65,12,.25)}}
@media (prefers-reduced-motion:reduce){.cg-form .cg-mic.aan,.cg-typ i,.cg-paneel{animation:none}}
.cg-voet{display:flex;justify-content:center;flex-wrap:wrap;gap:4px 20px;padding:2px 14px 4px;background:#F4F1EA}
.cg-voet a,.cg-voet button{background:none;border:0;padding:4px 0;font:700 13px "Atkinson Hyperlegible",system-ui,sans-serif;color:#14213D;text-decoration:none;cursor:pointer}
.cg-voet a:hover,.cg-voet button:hover{text-decoration:underline}
.cg-noot{margin:0;padding:0 16px 12px;background:#F4F1EA;color:#7A7466;font-size:11.5px;text-align:center}
.chat-blok{background:#14213D;color:#fff;padding:44px 0}.chat-blok h2{color:#fff;font-size:clamp(26px,3.2vw,36px)}
.chat-blok-in{display:grid;grid-template-columns:auto 1fr auto;gap:24px;align-items:center}
.chat-blok-ico{width:58px;height:58px;border-radius:18px;background:#F2B705;color:#14213D;display:grid;place-items:center}.chat-blok-ico svg{width:30px;height:30px}
.chat-blok p{color:#C9D3E1;margin:10px 0 0;max-width:640px}
.chat-blok-actie{display:flex;flex-direction:column;align-items:flex-start;gap:8px}.chat-blok-actie small{color:#AEBBD2;font-size:14px}
.chat-blok-actie small::before{content:"";display:inline-block;width:8px;height:8px;border-radius:50%;background:#22C55E;margin-right:7px;vertical-align:middle}
@media (max-width:820px){.chat-blok-in{grid-template-columns:1fr;gap:16px}}`;

  let berichten = [], klaar = false;
  try { const s = JSON.parse(sessionStorage.getItem(SLEUTEL) || "null"); if (s && Array.isArray(s.b)) { berichten = s.b; klaar = !!s.k; } } catch (_) {}
  const bewaar = () => { try { sessionStorage.setItem(SLEUTEL, JSON.stringify({ b: berichten.slice(-40), k: klaar })); } catch (_) {} };

  const EXTRA = {
    nl: { wie: "Collens-assistent · AI-adviseur", online: "Online · meestal direct antwoord", snel2: ["Gratis concept aanvragen", "Ik wil Jeffrey spreken"], mail: "Mail ons" },
    en: { wie: "Advisor · Collens Group", online: "Online · usually replies instantly", snel2: ["Request a free concept", "I'd like to talk to a person"], mail: "Email us" },
    de: { wie: "Berater · Collens Group", online: "Online · antwortet meist sofort", snel2: ["Kostenloses Konzept anfragen", "Ich möchte mit einem Menschen sprechen"], mail: "E-Mail" },
    fr: { wie: "Conseiller · Collens Group", online: "En ligne · répond généralement tout de suite", snel2: ["Demander un concept gratuit", "Je voudrais parler à une personne"], mail: "E-mail" },
    es: { wie: "Asesor · Collens Group", online: "En línea · suele responder al instante", snel2: ["Pedir un concepto gratis", "Quiero hablar con una persona"], mail: "Correo" }
  }[TAAL] || { wie: T.titel, online: T.sub, snel2: [], mail: "info@collensgroup.com" };
  const PIJL = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  const ICO = { site: '<path d="M3 5h18v14H3z"/><path d="M3 9h18"/>', shop: '<path d="M5 8h14l-1 12H6z"/><path d="M9 8a3 3 0 0 1 6 0"/>', app: '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/>', game: '<rect x="2.5" y="7" width="19" height="11" rx="5"/><path d="M7 12.5h4M9 10.5v4M15.5 12h.01M17.5 14h.01"/>', ai: '<path d="M12 3l1.8 4.6L18.5 9l-4.7 1.8L12 15.5l-1.8-4.7L5.5 9l4.7-1.4z"/><path d="M18 15l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>', prijs: '<path d="M3 12l9-9h8v8l-9 9z"/><path d="M15.5 8.5h.01"/>', mail: '<path d="M3 6h18v12H3z"/><path d="M3 7l9 6 9-6"/>', pagina: '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5"/>' };
  function icoon(href) {
    const h = href.toLowerCase();
    const k = h.startsWith("mailto") ? "mail" : /contact/.test(h) ? "mail" : /webshop|web-shop/.test(h) ? "shop" : /game/.test(h) ? "game" : /chatbot|(^|[\/-])ai[-.]|automati/.test(h) ? "ai" : /(^|[\/-])apps?[-.]|mvp|development/.test(h) ? "app" : /prij|pricing|kosten|calculator|pakket/.test(h) ? "prijs" : /website|design/.test(h) ? "site" : "pagina";
    return '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ICO[k] + "</svg>";
  }
  const esc = s => s.replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  function opmaak(t) {
    let h = esc(t);
    h = h.replace(/\*\*([^*\n]+)\*\*/g, "<strong>$1</strong>");
    h = h.replace(/\[([^\]\n]+)\]\(([^)\s]+)\)/g, (m, tekst, url) => {
      const ok = /^(?:[a-z0-9-]+\.html(?:#[\w-]+)?|#[\w-]+|https:\/\/(?:www\.)?collensgroup\.com\/[^\s]*|mailto:info@collensgroup\.com)$/i.test(url);
      return ok ? `<a href="${url}">${tekst}</a>` : tekst;
    });
    h = h.replace(/(^|\s)(info@collensgroup\.com)/g, '$1<a href="mailto:$2">$2</a>');
    h = h.replace(/(?:^|\n)((?:[-•] .+(?:\n|$))+)/g, (m, blok) => "\n<ul>" + blok.trim().split("\n").map(r => "<li>" + r.replace(/^[-•] /, "") + "</li>").join("") + "</ul>");
    return h.replace(/<\/ul>\n+/g, "</ul>").replace(/\n+<ul>/g, "<ul>").trim();
  }

  let paneel, log, veld, knop, fab, bezig = false;

  function bel(rol, tekst, extra) {
    const d = document.createElement("div");
    d.className = "cg-b " + rol + (extra ? " " + extra : "");
    if (rol === "bot") {
      if (extra === "denkt" && !tekst) d.innerHTML = '<span class="cg-typ" aria-label="' + esc(T.denkt) + '"><i></i><i></i><i></i></span>';
      else d.innerHTML = (extra === "denkt" ? "" : '<span class="cg-wie">' + esc(EXTRA.wie) + "</span>") + opmaak(tekst);
    } else d.textContent = tekst;
    log.appendChild(d);
    if (rol === "bot" && !extra) kaarten(d);
    log.scrollTop = log.scrollHeight; return d;
  }
  // Links in een antwoord ook als tikbare kaarten tonen, zoals de suggesties van LubbyC
  function kaarten(d) {
    const gezien = new Set(), lijst = [];
    d.querySelectorAll("a[href]").forEach(a => {
      const h = a.getAttribute("href");
      if (gezien.has(h) || lijst.length >= 3) return; gezien.add(h); lijst.push([h, a.textContent]);
    });
    if (!lijst.length) return;
    const w = document.createElement("div"); w.className = "cg-kaarten";
    lijst.forEach(([h, t]) => {
      const a = document.createElement("a"); a.className = "cg-kaart"; a.href = h;
      a.innerHTML = '<span class="cg-ico">' + icoon(h) + '</span><span class="cg-kt">' + esc(t.charAt(0).toUpperCase() + t.slice(1)) + "</span>" + PIJL;
      w.appendChild(a);
    });
    log.appendChild(w);
  }

  function snelknoppen() {
    const w = document.createElement("div"); w.className = "cg-snel";
    T.snel.forEach(s => { const b = document.createElement("button"); b.type = "button"; b.className = "zacht"; b.textContent = s; b.onclick = () => { w.remove(); verstuur(s); }; w.appendChild(b); });
    EXTRA.snel2.forEach(s => { const b = document.createElement("button"); b.type = "button"; b.textContent = s; b.onclick = () => { w.remove(); verstuur(s); }; w.appendChild(b); });
    log.appendChild(w);
  }

  function teken() {
    log.innerHTML = "";
    bel("bot", T.hallo);
    berichten.forEach(b => bel(b.role === "user" ? "jij" : "bot", b.content));
    if (klaar) bel("bot", T.klaar, "ok");
    if (!berichten.length) snelknoppen();
  }

  async function verstuur(tekst) {
    tekst = (tekst || "").trim();
    if (!tekst || bezig) return;
    bezig = true; knop.disabled = true;
    log.querySelectorAll(".cg-snel").forEach(x => x.remove());
    berichten.push({ role: "user", content: tekst.slice(0, 2000) }); bewaar();
    bel("jij", tekst);
    const wacht = bel("bot", "", "denkt");
    try {
      const r = await fetch("/api/chat", { method: "POST", headers: { "content-type": "application/json" },
        body: JSON.stringify({ berichten, taal: TAAL, pagina: location.pathname }) });
      const d = await r.json().catch(() => ({}));
      wacht.remove();
      if (!r.ok || !d.antwoord) throw new Error(d.fout || r.status);
      let antw = d.antwoord;
      const m = antw.match(/\[\[AANVRAAG\]\]([\s\S]*?)\[\[\/AANVRAAG\]\]/);
      if (m) {
        const vak = document.querySelector('textarea[name="idee"]');
        if (vak) { vak.value = m[1].trim(); vak.dispatchEvent(new Event("input", { bubbles: true })); }
        antw = antw.replace(m[0], vak ? m[1].trim() + "\n\n" + (T.ingevuld || "✓ Ingevuld in het formulier.") : m[1].trim());
      }
      berichten.push({ role: "assistant", content: antw });
      bel("bot", antw);
      if (d.doorgestuurd && !klaar) { klaar = true; bel("bot", T.klaar, "ok"); if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "chat-aanvraag", event: true }); }
      bewaar();
    } catch (_) {
      wacht.remove();
      berichten.pop(); bewaar();
      bel("bot", T.fout);
      veld.value = tekst;
    } finally { bezig = false; knop.disabled = false; veld.focus(); }
  }

  // Spraakbericht: opnemen in de browser, omzetten naar tekst op de server, daarna als gewone vraag versturen
  function spraak(mic) {
    if (!window.MediaRecorder || !navigator.mediaDevices || !navigator.mediaDevices.getUserMedia) return;
    fetch("/api/spraak", { headers: { accept: "application/json" } }).then(r => (r.ok ? r.json() : null)).then(d => { if (d && d.actief) mic.hidden = false; }).catch(() => {});
    let rec = null, stukken = [], stroom = null, timer = null, bord = null;
    const type = ["audio/webm;codecs=opus", "audio/mp4", "audio/webm"].find(t => MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(t)) || "";
    async function start() {
      try { stroom = await navigator.mediaDevices.getUserMedia({ audio: true }); } catch (_) { return; }
      stukken = []; rec = new MediaRecorder(stroom, type ? { mimeType: type } : undefined);
      rec.ondataavailable = e => { if (e.data && e.data.size) stukken.push(e.data); };
      rec.onstop = verwerk;
      rec.start(); mic.classList.add("aan"); mic.innerHTML = "■"; mic.setAttribute("aria-label", T.stop); mic.title = T.stop;
      bord = bel("bot", T.luistert, "denkt");
      timer = setTimeout(stop, 60000);
    }
    function stop() { clearTimeout(timer); if (rec && rec.state !== "inactive") rec.stop(); if (stroom) stroom.getTracks().forEach(t => t.stop()); }
    async function verwerk() {
      mic.classList.remove("aan"); mic.innerHTML = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>'; mic.setAttribute("aria-label", T.spreek); mic.title = T.spreek;
      const blob = new Blob(stukken, { type: (rec && rec.mimeType) || type || "audio/webm" });
      if (blob.size < 2000) { if (bord) bord.remove(); return; }
      if (bord) bord.innerHTML = '<span class="cg-typ"><i></i><i></i><i></i></span>';
      mic.disabled = true;
      try {
        const r = await fetch("/api/spraak", { method: "POST", headers: { "content-type": blob.type.split(";")[0] }, body: blob });
        const d = await r.json().catch(() => ({}));
        if (bord) bord.remove();
        if (r.ok && d.tekst) verstuur(d.tekst); else bel("bot", T.nietgehoord);
      } catch (_) { if (bord) bord.remove(); bel("bot", T.nietgehoord); }
      finally { mic.disabled = false; }
    }
    mic.onclick = () => { if (bezig) return; if (rec && rec.state === "recording") stop(); else start(); };
  }

  function bouw() {
    const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    fab = document.createElement("button");
    fab.type = "button"; fab.className = "cg-fab"; fab.setAttribute("aria-haspopup", "dialog");
    fab.innerHTML = `<span class="cg-stip" aria-hidden="true"></span><span class="cg-lang">${esc(T.knop)}</span><span class="cg-kort">${esc(T.kort)}</span><svg class="cg-ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/></svg>`;
    fab.setAttribute("aria-label", T.knop);
    const klein = () => fab.classList.toggle("cg-mini", window.scrollY > 240);
    window.addEventListener("scroll", klein, { passive: true }); klein();
    fab.onclick = open;
    document.body.appendChild(fab);

    paneel = document.createElement("div");
    paneel.className = "cg-paneel"; paneel.hidden = true;
    paneel.setAttribute("role", "dialog"); paneel.setAttribute("aria-label", T.titel);
    paneel.innerHTML = `<div class="cg-kop"><span class="cg-av"><img src="/img/logo-icon-96.png" alt=""><i aria-hidden="true"></i></span><div><b>${esc(T.titel)}</b><small>${esc(EXTRA.online)}</small></div>
<div class="cg-acties"><button type="button" data-nieuw title="${esc(T.opnieuw)}" aria-label="${esc(T.opnieuw)}"><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.4-5.7L4 8.5"/><path d="M4 3.5v5h5"/></svg></button><button type="button" data-sluit aria-label="${esc(T.sluit)}"><svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div></div>
<div class="cg-log" role="log" aria-live="polite"></div>
<form class="cg-form"><button type="button" class="cg-mic" hidden aria-label="${esc(T.spreek)}" title="${esc(T.spreek)}"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg></button><textarea rows="1" maxlength="2000" aria-label="${esc(T.plek)}" placeholder="${esc(T.plek)}"></textarea><button type="submit" class="cg-stuur" aria-label="${esc(T.stuur)}" title="${esc(T.stuur)}">${PIJL}</button></form>
<div class="cg-voet"><button type="button" data-nieuw2>${esc(T.opnieuw)}</button><a href="mailto:info@collensgroup.com">${esc(EXTRA.mail)}</a><a href="/privacy.html">${esc(T.privacy)}</a></div>
<p class="cg-noot">${esc(T.noot)}</p>`;
    document.body.appendChild(paneel);
    log = paneel.querySelector(".cg-log"); veld = paneel.querySelector("textarea"); knop = paneel.querySelector(".cg-form button[type=submit]");
    spraak(paneel.querySelector(".cg-mic"));
    paneel.querySelector("[data-sluit]").onclick = sluit;
    const nieuw = () => { berichten = []; klaar = false; bewaar(); teken(); veld.focus(); };
    paneel.querySelector("[data-nieuw]").onclick = nieuw; paneel.querySelector("[data-nieuw2]").onclick = nieuw;
    paneel.querySelector("form").onsubmit = ev => { ev.preventDefault(); const t = veld.value; veld.value = ""; veld.style.height = ""; verstuur(t); };
    veld.addEventListener("keydown", ev => { if (ev.key === "Enter" && !ev.shiftKey) { ev.preventDefault(); paneel.querySelector("form").requestSubmit(); } });
    veld.addEventListener("input", () => { veld.style.height = "auto"; veld.style.height = Math.min(veld.scrollHeight, 120) + "px"; });
    paneel.addEventListener("keydown", ev => { if (ev.key === "Escape") sluit(); });
    teken();

    document.querySelectorAll("[data-chat-blok]").forEach(el => { el.hidden = false; });
    document.querySelectorAll("[data-chat-open]").forEach(el => el.addEventListener("click", ev => { ev.preventDefault(); open(); const v = el.getAttribute("data-chat-vraag"); if (v && !bezig) verstuur(v); }));
  }

  function open() { paneel.hidden = false; fab.hidden = true; log.scrollTop = log.scrollHeight; veld.focus(); if (window.goatcounter && goatcounter.count) goatcounter.count({ path: "chat-geopend", event: true }); }
  function sluit() { paneel.hidden = true; fab.hidden = false; fab.focus(); }

  fetch("/api/chat", { headers: { accept: "application/json" } })
    .then(r => (r.ok ? r.json() : null))
    .then(d => { if (d && d.actief) bouw(); })
    .catch(() => {});
})();
