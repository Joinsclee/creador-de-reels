// Motor de carruseles SAVIAS — componentes + tipos de slide reutilizables
// Uso: const { build } = require('../_lib/savias'); build({ dir:__dirname, total, slides:[...] })
const fs = require('fs');
const path = require('path');
const pad = (n) => String(n).padStart(2, '0');

const CSS = `
:root{--cream:#F5EFE6;--cream-deep:#EDE4D3;--paper:#FAF7F2;--sage:#9CAF88;--sage-deep:#7B8F6A;--sage-light:#DCE2CB;--gold:#B8943E;--gold-deep:#9C7A2E;--ink:#1F1F1B;--ink-soft:#4A4A45;--ink-mute:#7A7A72;--line:#D4CBB8;--dark:#2A2823;--coco:#A98C6B;--f-display:'Cormorant Garamond',Georgia,serif;--f-sc:'Cormorant SC',Georgia,serif;--f-body:'Lora',Georgia,serif}
*{margin:0;padding:0;box-sizing:border-box}
body{background:#fff;font-family:var(--f-body);color:var(--ink);-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--cream)}
.slide.sage{background:var(--sage)}
.slide.dark{background:var(--dark)}
.content{position:absolute;inset:0;padding:188px 96px 150px;display:flex;flex-direction:column;justify-content:center;gap:28px;z-index:5}
.content.center{align-items:center;text-align:center}
.content.tight{gap:22px}
.ui-tag{position:absolute;top:92px;left:96px;z-index:30;font-family:var(--f-sc);font-weight:600;font-size:32px;letter-spacing:.13em;text-transform:uppercase;color:var(--sage-deep);display:flex;align-items:center;gap:16px;max-width:840px;line-height:1.1}
.ui-tag::before{content:'';width:34px;height:1.5px;background:var(--gold);flex-shrink:0}
.ui-tag.big{font-size:34px;letter-spacing:.12em;color:var(--gold-deep)}
.ui-num{position:absolute;top:94px;right:96px;z-index:30;font-family:var(--f-display);font-style:italic;font-size:24px;color:var(--ink-mute)}
.footer{position:absolute;bottom:64px;left:96px;right:96px;z-index:30;display:flex;justify-content:space-between;align-items:center}
.brand{font-family:var(--f-sc);font-weight:600;font-size:24px;letter-spacing:.18em;text-transform:uppercase;color:var(--sage-deep);display:flex;align-items:center;gap:12px}
.brand .star{color:var(--gold);font-size:20px;font-family:var(--f-body)}
.slide.dark .ui-tag,.slide.dark .brand{color:var(--cream)}
.slide.dark .ui-num{color:rgba(245,239,230,.72)}
.slide.sage .ui-tag,.slide.sage .brand{color:var(--ink)}
.slide.sage .ui-num{color:var(--ink-soft)}
.slide.sage .bitem .mk{color:var(--paper)}
.slide.sage .num-badge{border-color:var(--paper);color:var(--ink)}
.slide.sage .crow .ck{border-color:var(--paper);color:var(--ink)}
.slide.sage .ttable,.slide.sage .trow{border-color:rgba(31,31,27,.22)}
.slide.sage .trow .tv{color:var(--ink-soft);font-style:italic}
.slide.sage .rsub,.slide.sage .kv b,.slide.sage .kicker{color:var(--ink-soft)}
.slide.sage .ui-tag::before,.slide.sage .divider{background:var(--paper)}
.slide.sage .ornament,.slide.sage .qmark,.slide.sage .brand .star,.slide.sage .maprow .arrow,.slide.sage .maprow .ingr{color:var(--paper)}
.kicker{font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.18em;font-size:28px;color:var(--sage-deep);font-weight:600}
.display{font-family:var(--f-display);font-weight:400;font-size:64px;line-height:1.06;color:var(--ink);letter-spacing:.005em}
.s-96{font-size:96px}.s-92{font-size:92px}.s-88{font-size:88px}.s-84{font-size:84px}.s-80{font-size:80px}.s-76{font-size:76px}.s-72{font-size:72px}.s-68{font-size:68px}.s-64{font-size:64px}.s-60{font-size:60px}.s-58{font-size:58px}.s-54{font-size:54px}.s-52{font-size:52px}.s-46{font-size:46px}
.pre{font-family:var(--f-display);font-style:italic;font-size:42px;color:var(--ink-soft);line-height:1.18}
.body{font-family:var(--f-body);font-size:36px;line-height:1.5;color:var(--ink-soft)}
.body.sm{font-size:31px;line-height:1.48}
.note{font-family:var(--f-body);font-size:30px;line-height:1.45;color:var(--ink-mute)}
em{font-style:italic}
.slide.dark .display,.slide.dark .body,.slide.dark .pre{color:var(--cream)}
.slide.sage .body{color:var(--ink)}
.hl-gold,.hl-sage{position:relative;display:inline;z-index:1}
.hl-gold::before{content:'';position:absolute;left:-4px;right:-4px;bottom:5px;height:32%;background:rgba(184,148,62,.38);z-index:-1;transform:skew(-3deg)}
.hl-sage::before{content:'';position:absolute;left:-4px;right:-4px;bottom:6px;height:32%;background:rgba(156,175,136,.58);z-index:-1;transform:skew(-3deg)}
.ul{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 10' preserveAspectRatio='none'%3E%3Cpath d='M2 6 Q 30 1 60 5 T 118 5' fill='none' stroke='%23B8943E' stroke-width='3.4'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:left bottom;background-size:100% .34em;padding-bottom:.14em}
.ul-sage{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 10' preserveAspectRatio='none'%3E%3Cpath d='M2 6 Q 30 1 60 5 T 118 5' fill='none' stroke='%237B8F6A' stroke-width='3.4'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:left bottom;background-size:100% .34em;padding-bottom:.14em}
.slide.sage .ul{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 120 10' preserveAspectRatio='none'%3E%3Cpath d='M2 6 Q 30 1 60 5 T 118 5' fill='none' stroke='%23FAF7F2' stroke-width='3.4'/%3E%3C/svg%3E")}
.slide.sage .hl-gold::before{background:rgba(250,247,242,.5)}
.ornament{font-family:var(--f-body);color:var(--gold);letter-spacing:.4em;font-size:30px}
.divider{width:84px;height:2px;background:var(--gold);margin:2px 0}
.num-badge{display:inline-flex;align-items:center;justify-content:center;width:72px;height:72px;border:1.5px solid var(--gold);border-radius:50%;font-family:var(--f-display);font-weight:500;font-style:italic;font-size:42px;color:var(--gold-deep);background:var(--paper);flex-shrink:0}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.grad{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(22,20,16,.58) 0%,rgba(22,20,16,.14) 15%,rgba(22,20,16,0) 30%),linear-gradient(to top,rgba(22,20,16,.97) 0%,rgba(22,20,16,.93) 30%,rgba(22,20,16,.76) 48%,rgba(22,20,16,.42) 63%,rgba(22,20,16,.12) 82%,rgba(22,20,16,0) 100%)}
.hero-copy{position:absolute;left:96px;right:96px;bottom:152px;z-index:6;display:flex;flex-direction:column;gap:26px}
.swipe{font-family:var(--f-display);font-style:italic;font-size:36px;color:var(--sage-light)}
.hero-copy .display,.hero-copy .swipe,.hero-copy .ornament{text-shadow:0 2px 22px rgba(0,0,0,.62),0 1px 4px rgba(0,0,0,.5)}
.ball{width:440px;height:440px;border-radius:50%;overflow:hidden;border:8px solid var(--paper);box-shadow:0 18px 44px rgba(0,0,0,.22);background-size:cover;background-position:center;flex-shrink:0}
.ball.lg{width:486px;height:486px}
.rectimg{width:100%;height:560px;border-radius:8px;overflow:hidden;border:7px solid var(--paper);box-shadow:0 16px 44px rgba(0,0,0,.18);background-size:cover;background-position:center}
.rsub{font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.18em;font-size:28px;color:var(--sage-deep);font-weight:600}
.rtitle{font-family:var(--f-display);font-size:62px;color:var(--ink);line-height:1.02}
.blist{display:flex;flex-direction:column;gap:24px;margin-top:4px}
.bitem{display:flex;gap:20px;align-items:baseline}
.bitem .mk{color:var(--gold);font-size:34px;flex-shrink:0;line-height:1.2}
.nlist{display:flex;flex-direction:column;gap:30px}
.nrow{display:flex;gap:28px;align-items:flex-start}
.nrow .nbody{display:flex;flex-direction:column;gap:8px;padding-top:4px}
.nrow .nhead{font-family:var(--f-display);font-size:48px;color:var(--ink);line-height:1.04}
.kv{font-family:var(--f-body);font-size:32px;line-height:1.42;color:var(--ink-soft)}
.kv b{font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.12em;font-size:23px;color:var(--sage-deep);font-weight:600;margin-right:8px}
.ttable{display:flex;flex-direction:column;margin-top:6px;border-top:1.5px solid var(--line)}
.trow{display:flex;justify-content:space-between;align-items:baseline;gap:30px;padding:24px 4px;border-bottom:1.5px solid var(--line)}
.trow .tk{font-family:var(--f-display);font-size:42px;color:var(--ink)}
.trow .tv{font-family:var(--f-display);font-style:italic;font-size:42px;color:var(--gold-deep);text-align:right;flex-shrink:0}
.tnote{font-family:var(--f-body);font-size:28px;color:var(--ink-mute);margin-top:18px;line-height:1.45}
.check{display:flex;flex-direction:column;gap:26px;margin-top:4px}
.crow{display:flex;gap:22px;align-items:center;font-family:var(--f-display);font-size:48px;color:var(--ink)}
.crow .ck{display:inline-flex;align-items:center;justify-content:center;width:54px;height:54px;border:1.5px solid var(--gold);border-radius:50%;color:var(--gold-deep);font-size:30px;flex-shrink:0}
.qbig{font-family:var(--f-display);font-size:62px;line-height:1.12;color:var(--ink)}
.slide.sage .qbig{color:var(--ink)}
.qmark{font-family:var(--f-display);font-size:120px;color:var(--gold);line-height:.6;height:60px}
.pill{display:inline-flex;align-items:center;gap:12px;border:1.5px solid var(--gold);color:var(--gold-deep);font-family:var(--f-sc);text-transform:uppercase;letter-spacing:.18em;font-weight:600;font-size:24px;padding:13px 26px;border-radius:44px;background:var(--paper)}
.kw{display:inline-block;font-family:var(--f-display);font-style:italic;font-weight:500;font-size:78px;color:var(--ink);border:2px solid var(--ink);background:var(--paper);padding:14px 44px;box-shadow:7px 7px 0 var(--gold-deep)}
.heart{font-style:normal}
`;

const HEAD = `<!DOCTYPE html><html lang="es"><head><meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Cormorant+SC:wght@500;600&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap" rel="stylesheet">
<style>${CSS}</style></head><body>`;
const TAIL = `</body></html>`;
const foot = () => `<div class="footer"><div class="brand"><span class="star">✦</span> SAVIAS</div></div>`;
const tags = (n, total, tag, big) => `<div class="ui-tag${big ? ' big' : ''}">${tag || ''}</div><div class="ui-num">${pad(n)} / ${total}</div>`;

function inner(s, n, total) {
  const t = s.type;
  if (t === 'hero') {
    return `<div class="bg" style="background-image:url('../img/${s.img}')"></div><div class="grad"></div>
<div class="ui-tag">${s.tag || ''}</div><div class="ui-num">${pad(n)} / ${total}</div>
<div class="hero-copy"><div class="ornament">✦ · ✦ · ✦</div><div class="display ${s.size || 's-80'}">${s.hook}</div>${s.swipe !== false ? '<div class="swipe">Desliza →</div>' : ''}</div>${foot()}`;
  }
  let c = '';
  if (t === 'cover') {
    c = `<div class="content ${s.center ? 'center' : ''}">${s.kicker ? `<div class="kicker">${s.kicker}</div>` : ''}<div class="display ${s.size || 's-80'}">${s.title}</div>${s.sub ? `<div class="body">${s.sub}</div>` : ''}</div>`;
  } else if (t === 'statement') {
    c = `<div class="content ${s.center ? 'center' : ''}">${s.kicker ? `<div class="kicker">${s.kicker}</div>` : ''}${s.pre ? `<div class="pre">${s.pre}</div>` : ''}<div class="display ${s.size || 's-72'}">${s.title}</div>${s.body ? `<div class="body">${s.body}</div>` : ''}${s.close ? `<div class="display s-52" style="color:var(--sage-deep)"><em>${s.close}</em></div>` : ''}</div>`;
  } else if (t === 'photo') {
    const shape = s.shape === 'rect' ? `<div class="rectimg" style="background-image:url('../img/${s.img}')${s.imgH ? `;height:${s.imgH}px` : ''}"></div>` : `<div class="ball ${s.big ? 'lg' : ''}" style="background-image:url('../img/${s.img}')"></div>`;
    const lines = s.lines ? s.lines.map(l => `<div class="kv" style="text-align:center">${l.k ? `<b>${l.k}</b>` : ''}${l.v}</div>`).join('') : '';
    c = `<div class="content center tight">${shape}${s.rsub ? `<div class="rsub">${s.rsub}</div>` : ''}${s.rtitle ? `<div class="rtitle">${s.rtitle}</div>` : ''}${s.body ? `<div class="body">${s.body}</div>` : ''}${lines}</div>`;
  } else if (t === 'list') {
    const items = s.items.map(it => `<div class="bitem"><span class="mk">${s.mark || '—'}</span><div class="body">${it}</div></div>`).join('');
    c = `<div class="content">${s.kicker ? `<div class="kicker">${s.kicker}</div>` : ''}<div class="display ${s.size || 's-58'}">${s.title}</div><div class="blist">${items}</div></div>`;
  } else if (t === 'numbered') {
    const items = s.items.map((it, i) => `<div class="nrow"><div class="num-badge">${it.n || (i + 1)}</div><div class="nbody">${it.head ? `<div class="nhead">${it.head}</div>` : ''}${(it.lines || []).map(l => `<div class="kv">${l.k ? `<b>${l.k}</b>` : ''}${l.v}</div>`).join('')}${it.body ? `<div class="kv">${it.body}</div>` : ''}</div></div>`).join('');
    c = `<div class="content ${s.tightWrap ? 'tight' : ''}">${s.title ? `<div class="display ${s.size || 's-52'}">${s.title}</div>` : ''}<div class="nlist">${items}</div>${s.note ? `<div class="note" style="font-style:italic;margin-top:12px;font-size:33px">${s.note}</div>` : ''}</div>`;
  } else if (t === 'table') {
    const rows = s.rows.map(r => `<div class="trow"><div class="tk">${r.k}</div><div class="tv">${r.v}</div></div>`).join('');
    c = `<div class="content">${s.kicker ? `<div class="kicker">${s.kicker}</div>` : ''}<div class="display ${s.size || 's-58'}">${s.title}</div><div class="ttable">${rows}</div>${s.tnote ? `<div class="tnote">${s.tnote}</div>` : ''}</div>`;
  } else if (t === 'check') {
    const items = s.items.map(it => `<div class="crow"><span class="ck">✓</span><div>${it}</div></div>`).join('');
    c = `<div class="content">${s.kicker ? `<div class="kicker">${s.kicker}</div>` : ''}<div class="display ${s.size || 's-58'}">${s.title}</div><div class="check">${items}</div></div>`;
  } else if (t === 'quote') {
    c = `<div class="content center"><div class="qmark">“</div><div class="qbig">${s.quote}</div>${s.sub ? `<div class="body">${s.sub}</div>` : ''}</div>`;
  } else if (t === 'cta') {
    c = `<div class="content center tight">${s.img ? `<div class="ball lg" style="background-image:url('../img/${s.img}');background-position:${s.pos || '52% 22%'}"></div>` : ''}${s.body ? `<div class="body">${s.body}</div>` : ''}<div class="display s-46" style="color:var(--ink)">Comenta</div><div class="kw">${s.keyword || 'EVENTO'}</div><div class="display s-46" style="color:var(--ink)">${s.post || 'y te paso los detalles al DM.'} <span class="heart">💚</span></div></div>`;
  }
  return `${tags(n, total, s.tag, s.bigTag)}${c}${foot()}`;
}

function build(cfg) {
  const OUT = path.join(cfg.dir, 'html');
  fs.mkdirSync(OUT, { recursive: true });
  const total = cfg.slides.length;
  let preview = HEAD.replace('<body>', '<body style="background:#2a2823;display:flex;flex-direction:column;align-items:center;gap:28px;padding:40px 0">');
  cfg.slides.forEach((s, i) => {
    const n = i + 1;
    const variant = s.variant || (s.type === 'hero' ? 'dark' : '');
    const body = `<div class="slide ${variant}">${inner(s, n, total)}</div>`;
    fs.writeFileSync(path.join(OUT, `slide_${pad(n)}.html`), `${HEAD}${body}${TAIL}`);
    preview += body;
  });
  fs.writeFileSync(path.join(OUT, 'index.html'), preview + TAIL);
  console.log(`${path.basename(cfg.dir)}: ${total} slides escritos`);
}

module.exports = { build, CSS };
