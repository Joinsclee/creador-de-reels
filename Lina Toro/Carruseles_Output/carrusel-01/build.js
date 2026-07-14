// Generador de los 17 slides del Carrusel 1 "Mi primer jabón vendible" — sistema visual SAVIAS
const fs = require('fs');
const path = require('path');
const OUT = path.join(__dirname, 'html');
fs.mkdirSync(OUT, { recursive: true });

const CSS = `
:root{--cream:#F5EFE6;--cream-deep:#EDE4D3;--paper:#FAF7F2;--sage:#9CAF88;--sage-deep:#7B8F6A;--sage-light:#DCE2CB;--gold:#B8943E;--gold-deep:#9C7A2E;--ink:#1F1F1B;--ink-soft:#4A4A45;--ink-mute:#7A7A72;--line:#D4CBB8;--dark:#2A2823;--coco:#A98C6B;--f-display:'Cormorant Garamond',Georgia,serif;--f-sc:'Cormorant SC',Georgia,serif;--f-body:'Lora',Georgia,serif}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#fff;font-family:var(--f-body);color:var(--ink);-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--cream)}
.slide.sage{background:var(--sage)}
.slide.dark{background:var(--dark)}
.content{position:absolute;inset:0;padding:190px 96px 152px;display:flex;flex-direction:column;justify-content:center;gap:30px;z-index:5}
.content.center{align-items:center;text-align:center}
.ui-tag{position:absolute;top:92px;left:96px;z-index:30;font-family:var(--f-sc);font-weight:600;font-size:32px;letter-spacing:.13em;text-transform:uppercase;color:var(--sage-deep);display:flex;align-items:center;gap:16px;max-width:840px;line-height:1.1}
.ui-tag::before{content:'';width:34px;height:1.5px;background:var(--gold);flex-shrink:0}
.ui-num{position:absolute;top:94px;right:96px;z-index:30;font-family:var(--f-display);font-style:italic;font-size:24px;color:var(--ink-mute)}
.footer{position:absolute;bottom:64px;left:96px;right:96px;z-index:30;display:flex;justify-content:space-between;align-items:center}
.brand{font-family:var(--f-sc);font-weight:600;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--sage-deep);display:flex;align-items:center;gap:12px}
.brand .star{color:var(--gold);font-size:20px;font-family:var(--f-body)}
.foot-note{font-family:var(--f-display);font-style:italic;font-size:25px;color:var(--ink-mute)}
.slide.dark .ui-tag,.slide.dark .brand{color:var(--cream)}
.slide.dark .ui-num{color:rgba(245,239,230,.72)}
.slide.sage .ui-tag,.slide.sage .brand{color:var(--ink)}
.slide.sage .ui-num{color:var(--ink-soft)}
.kicker{font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.18em;font-size:28px;color:var(--sage-deep);font-weight:600}
.display{font-family:var(--f-display);font-weight:400;line-height:1.06;color:var(--ink);letter-spacing:.005em}
.s-92{font-size:92px}.s-84{font-size:84px}.s-76{font-size:76px}.s-68{font-size:68px}.s-60{font-size:60px}.s-54{font-size:54px}
.pre{font-family:var(--f-display);font-style:italic;font-size:42px;color:var(--ink-soft);line-height:1.18}
.body{font-family:var(--f-body);font-size:37px;line-height:1.5;color:var(--ink-soft)}
.body.sm{font-size:32px}
.note{font-family:var(--f-body);font-size:31px;line-height:1.45;color:var(--ink-mute)}
em{font-style:italic}
.slide.dark .display,.slide.dark .body,.slide.dark .pre{color:var(--cream)}
.hl-gold,.hl-sage{position:relative;display:inline;z-index:1}
.hl-gold::before{content:'';position:absolute;left:-4px;right:-4px;bottom:5px;height:32%;background:rgba(184,148,62,.38);z-index:-1;transform:skew(-3deg)}
.hl-sage::before{content:'';position:absolute;left:-4px;right:-4px;bottom:6px;height:32%;background:rgba(156,175,136,.58);z-index:-1;transform:skew(-3deg)}
.ornament{font-family:var(--f-body);color:var(--gold);letter-spacing:.4em;font-size:30px}
.num-badge{display:inline-flex;align-items:center;justify-content:center;width:74px;height:74px;border:1.5px solid var(--gold);border-radius:50%;font-family:var(--f-display);font-weight:500;font-style:italic;font-size:44px;color:var(--gold-deep);background:var(--paper);flex-shrink:0}
.divider{width:84px;height:2px;background:var(--gold);margin:4px 0}
.heroimg{border-radius:8px;overflow:hidden;border:7px solid var(--paper);box-shadow:0 16px 44px rgba(0,0,0,.18);background-size:cover;background-position:center}
.ball{width:440px;height:440px;border-radius:50%;overflow:hidden;border:8px solid var(--paper);box-shadow:0 18px 44px rgba(0,0,0,.22);background-size:cover;background-position:center;flex-shrink:0}
.ball.lg{width:486px;height:486px}
.map{display:flex;flex-direction:column;gap:30px;margin-top:6px}
.maprow{display:flex;align-items:baseline;gap:22px;font-family:var(--f-display);font-size:50px;color:var(--ink)}
.maprow .arrow{color:var(--gold);font-size:42px}
.maprow .ingr{font-style:italic;color:var(--gold-deep)}
.rule{display:flex;gap:30px;align-items:flex-start}
.rule .body{padding-top:10px}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.grad{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(31,31,27,.32) 0%,rgba(31,31,27,.10) 30%,rgba(31,31,27,.55) 60%,rgba(31,31,27,.88) 100%)}
.hero-copy{position:absolute;left:96px;right:96px;bottom:152px;z-index:6;display:flex;flex-direction:column;gap:28px}
.swipe{font-family:var(--f-display);font-style:italic;font-size:36px;color:var(--sage-light)}
.rsub{font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.22em;font-size:23px;color:var(--sage-deep);font-weight:600}
.rtitle{font-family:var(--f-display);font-size:64px;color:var(--ink);line-height:1}
.pill{display:inline-flex;align-items:center;gap:12px;border:1.5px solid var(--gold);color:var(--gold-deep);font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.2em;font-weight:600;font-size:25px;padding:14px 28px;border-radius:44px;background:var(--paper)}
.kw{display:inline-block;font-family:var(--f-display);font-style:italic;font-weight:500;font-size:82px;color:var(--ink);border:2px solid var(--ink);background:var(--paper);padding:16px 46px;box-shadow:7px 7px 0 var(--gold-deep)}
.heart{font-style:normal}
`;

const head = `<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Cormorant+SC:wght@500;600&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap" rel="stylesheet">
<style>${CSS}</style></head><body>`;
const tail = `</body></html>`;

const foot = (right) => `<div class="footer"><div class="brand"><span class="star">✦</span> SAVIAS</div>${right ? `<div class="foot-note">${right}</div>` : ''}</div>`;
const frame = (n, tag, content, right) => `<div class="ui-tag">${tag}</div><div class="ui-num">${n} / 17</div>${content}${foot(right)}`;

const slides = [];
// 01 — Portada / Hook dolor (dark hero, foto real de los 3 jabones)
slides.push({ variant: 'dark', inner: `
<div class="bg" style="background-image:url('../img/hero_soaps.jpg')"></div>
<div class="grad"></div>
<div class="ui-tag">Mi primer jabón vendible</div><div class="ui-num">01 / 17</div>
<div class="hero-copy">
  <div class="ornament">✦ · ✦ · ✦</div>
  <div class="display s-84">Te hicieron creer que necesitabas <span class="hl-gold">mil insumos</span> para empezar a vender.</div>
  <div class="swipe">Desliza →</div>
</div>
${foot()}` });
// 02 — Hook reframe
slides.push({ inner: frame('02', 'La verdad', `<div class="content center">
  <div class="ornament">✦ · ✦ · ✦</div>
  <div class="display s-76">La verdad incómoda:<br>no necesitas <em>más</em> insumos.</div>
  <div class="display s-68">Necesitas saber <span class="hl-gold">cuáles sí sirven.</span></div>
</div>`) });
// 03 — Promesa del manual
slides.push({ inner: frame('03', 'El manual de hoy', `<div class="content">
  <div class="display s-76">Aquí tienes las <span class="hl-sage">3 recetas base</span> que cubren las 3 pieles más comunes.</div>
  <div class="divider"></div>
  <div class="body">Y con lo que ya hay en tu cocina.</div>
</div>`) });
// 04 — El principio
slides.push({ inner: frame('04', 'El principio', `<div class="content">
  <div class="pre">Antes de la receta, esto:</div>
  <div class="display s-68">Lo importante no es copiarla. Es <span class="hl-gold">aprender a leer el ingrediente</span> para la piel que tienes enfrente.</div>
</div>`) });
// 05 — El mapa de las 3 pieles
slides.push({ inner: frame('05', 'El mapa', `<div class="content">
  <div class="display s-54">Las pieles que te vas a encontrar siempre:</div>
  <div class="map">
    <div class="maprow"><span>Piel apagada</span><span class="arrow">→</span><span class="ingr">cacao y café</span></div>
    <div class="maprow"><span>Piel seca</span><span class="arrow">→</span><span class="ingr">miel y leche</span></div>
    <div class="maprow"><span>Piel sensible</span><span class="arrow">→</span><span class="ingr">avena y leche</span></div>
  </div>
  <div class="note">(y la de los más chiquis de la casa, también avena)</div>
</div>`) });
// 06 — Receta 1 valor (cacao)
slides.push({ inner: frame('06', 'Receta 01 · Cacao y café', `<div class="content center">
  <div class="ball" style="background-image:url('../img/cacao.jpg')"></div>
  <div class="rsub">para piel apagada</div>
  <div class="rtitle">Cacao y café</div>
  <div class="body">El cacao aporta antioxidantes y grasitas que cuidan la piel mientras limpia suavecito. El café le suma ese toque de renovación.</div>
</div>`) });
// 07 — Receta 1 error
slides.push({ inner: frame('07', 'El detalle', `<div class="content">
  <div class="pre">El detalle que casi nadie te dice:</div>
  <div class="display s-68">el cacao hay que <span class="hl-gold">hidratarlo antes</span> de integrarlo.</div>
  <div class="body">Si no, te salen “peloticas” dentro del jabón y se ve feo — no vende.</div>
</div>`) });
// 08 — Receta 2 valor (miel)
slides.push({ inner: frame('08', 'Receta 02 · Miel y leche', `<div class="content center">
  <div class="ball" style="background-image:url('../img/miel.jpg')"></div>
  <div class="rsub">para piel seca</div>
  <div class="rtitle">Miel y leche</div>
  <div class="body">La leche aporta proteínas que nutren y la miel da humectación profunda. Es la bomba de hidratación para esas pieles que viven tirantes.</div>
</div>`) });
// 09 — Receta 2 truco
slides.push({ inner: frame('09', 'El truco', `<div class="content">
  <div class="pre">Ojo con la miel: tiende a ablandar tu barra.</div>
  <div class="display s-60">El truco no es usar menos miel. Es devolverle firmeza con <span class="hl-gold">lactato</span> desde la leche.</div>
  <div class="display s-54" style="color:var(--sage-deep)"><em>Eso es formular, no copiar.</em></div>
</div>`) });
// 10 — Receta 3 valor (avena)
slides.push({ inner: frame('10', 'Receta 03 · Avena y leche', `<div class="content center">
  <div class="ball" style="background-image:url('../img/avena.jpg')"></div>
  <div class="rsub">para piel sensible y los más chiquis</div>
  <div class="rtitle">Avena y leche</div>
  <div class="body">La avena calma y exfolia suavecito al mismo tiempo. Por eso es la consentida para pieles delicadas y para los niños de la casa.</div>
</div>`) });
// 11 — Receta 3 giro
slides.push({ inner: frame('11', 'El giro', `<div class="content">
  <div class="pre">Y aquí el giro:</div>
  <div class="display s-60">la avena <span class="hl-gold">no se hidrata.</span> Tiene mucílagos que con agua se vuelven un gel babosito imposible de integrar.</div>
  <div class="body"><em>¿Ves? Cada ingrediente pide algo distinto.</em></div>
</div>`) });
// 12 — Dos reglas
slides.push({ inner: frame('12', 'Dos reglas', `<div class="content">
  <div class="display s-54">Dos cosas que salvan las 3 recetas:</div>
  <div class="rule"><div class="num-badge">1</div><div class="body">Funde entre <em>60 y 65 °C</em>. Nunca pases de 70-75 °C o tu base pierde estructura.</div></div>
  <div class="rule"><div class="num-badge">2</div><div class="body"><em>Agua destilada</em>, sí o sí. La del grifo trae minerales que dañan el lote.</div></div>
</div>`) });
// 13 — Vender con confianza
slides.push({ inner: frame('13', 'El vendible', `<div class="content">
  <div class="display s-76">¿Los vas a vender? <span class="hl-sage">Protégelos.</span></div>
  <div class="body">El jabón de glicerina absorbe humedad y empieza a “sudar” si lo dejas al aire. Envuélvelo bien y llega impecable a tu clienta.</div>
</div>`) });
// 14 — Puente al negocio
slides.push({ inner: frame('14', 'El puente', `<div class="content">
  <div class="pre">¿Viste lo que pasó?</div>
  <div class="display s-60">Con 3 recetas base personalizas para <span class="hl-gold">muchísimas clientas.</span></div>
  <div class="body">Sin llenar la estantería de insumos que se vencen y terminas botando.</div>
</div>`) });
// 15 — Identidad (sage)
slides.push({ variant: 'sage', inner: frame('15', 'Identidad', `<div class="content center">
  <div class="ornament">✦ · ✦ · ✦</div>
  <div class="display s-84">Aquí no copiamos recetas.<br><em>Aprendemos a formular.</em></div>
  <div class="body" style="color:var(--ink)">Esa es la diferencia entre hacer jabones bonitos y tener un negocio propio desde casa.</div>
</div>`) });
// 16 — Evento gratis (Lina real)
slides.push({ inner: frame('16', 'Evento gratis · En vivo', `<div class="content center">
  <div class="ball lg" style="background-image:url('../img/lina_ad1.png');background-position:50% 40%"></div>
  <div class="pill">✦ Martes 23 de junio</div>
  <div class="display s-60">Evento gratis: <em>“Mi primer jabón vendible”</em></div>
  <div class="body sm">Te enseño la receta completa paso a paso y cómo venderla desde casa, sin gastar de más en insumos.</div>
</div>`) });
// 17 — CTA (sage)
slides.push({ variant: 'sage', inner: frame('17', 'Último paso', `<div class="content center">
  <div class="ornament">✦ · ✦ · ✦</div>
  <div class="display s-54" style="color:var(--ink)">Comenta</div>
  <div class="kw">Mi primer jabón</div>
  <div class="display s-54" style="color:var(--ink)">y te mando el link de registro al privado.</div>
  <div class="body" style="color:var(--ink)">Cupo gratis. En vivo. Conmigo. <span class="heart">💚</span></div>
</div>`) });

// escribir archivos individuales + preview combinado
let preview = head.replace('<body>', '<body style="background:#2a2823;display:flex;flex-direction:column;align-items:center;gap:28px;padding:40px 0">');
slides.forEach((s, i) => {
  const n = String(i + 1).padStart(2, '0');
  const doc = `${head}<div class="slide ${s.variant || ''}">${s.inner}</div>${tail}`;
  fs.writeFileSync(path.join(OUT, `slide_${n}.html`), doc);
  preview += `<div class="slide ${s.variant || ''}" style="box-shadow:0 20px 60px rgba(0,0,0,.4)">${s.inner}</div>`;
});
preview += tail;
fs.writeFileSync(path.join(OUT, 'index.html'), preview);
console.log(`OK — ${slides.length} slides + index.html escritos en ${OUT}`);
