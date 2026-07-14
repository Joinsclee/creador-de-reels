#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
MODO B — BLUEPRINT / SPEC CLARO  ·  9 SLIDES
Hoja de ingenieria / spec-sheet tecnica sobre papel crema.
Anton + Oswald + JetBrains Mono + Inter, grilla de ingenieria, keyline perimetral
con crosshairs, tabs y specs mono, data-viz y componentes bespoke.
Emite render/B-1.html .. render/B-9.html (1080x1350, @import de fuentes) para render 2x.
"""
import pathlib

HERE = pathlib.Path(__file__).parent
REN = HERE / "render"; REN.mkdir(exist_ok=True)
ASSET = "../assets/cristhian.jpg"

TOTAL = 9  # total de slides (paginacion n / 09)

# ── TOKENS DE MARCA (identicos a MODO A) ─────────────────────────────────────
INK   = "#211B14"
PAPER = "#F1EBDE"
PAPER2= "#F4F0E8"
ACC   = "#E1522A"
ACC_D = "#B23C18"
LINE  = "#CEC5B3"
MUTE  = "#8B8168"

FONTS = ("https://fonts.googleapis.com/css2?"
  "family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&"
  "family=Archivo:wght@400;500;600;700;800;900&"
  "family=Anton&family=Oswald:wght@500;600;700&"
  "family=Inter:wght@400;500;600;700;800&"
  "family=JetBrains+Mono:wght@400;500;700&display=swap")

BASE = f"""
*{{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}
:root{{--ink:{INK};--paper:{PAPER};--paper2:{PAPER2};--acc:{ACC};--accd:{ACC_D};--line:{LINE};--mute:{MUTE};
--serif:'Fraunces','Georgia',serif;--grot:'Archivo','Helvetica Neue',sans-serif;
--mono:'JetBrains Mono','Menlo',monospace;--cond:'Anton','Arial Narrow',sans-serif;--osw:'Oswald',sans-serif;--inter:'Inter',sans-serif;}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--paper);color:var(--ink);}}
.grain{{position:absolute;inset:0;z-index:9;pointer-events:none;mix-blend-mode:multiply;opacity:.055;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");background-size:250px;}}
"""

def doc(css, body):
    return ("<!doctype html><html lang='es'><head><meta charset='utf-8'>"
            f"<style>@import url('{FONTS}');{BASE}{css}</style></head>"
            f"<body>{body}</body></html>")

# ── PIEL MODO B ──────────────────────────────────────────────────────────────
B_CSS = """
.b{font-family:var(--inter);}
/* fondo: grilla de ingenieria */
.b .egrid{position:absolute;inset:0;z-index:0;opacity:.34;
 background-image:repeating-linear-gradient(0deg,transparent 0 47px,var(--line) 47px 48px),
                  repeating-linear-gradient(90deg,transparent 0 47px,var(--line) 47px 48px);}
/* marco tecnico perimetral + crosshairs */
.b .frame{position:absolute;inset:40px;z-index:1;pointer-events:none;
 border:1.5px solid var(--ink);opacity:.42;}
.b .xh{position:absolute;z-index:2;width:26px;height:26px;pointer-events:none;}
.b .xh::before,.b .xh::after{content:'';position:absolute;background:var(--ink);opacity:.6;}
.b .xh::before{left:50%;top:0;width:1.5px;height:100%;transform:translateX(-50%);}
.b .xh::after{top:50%;left:0;height:1.5px;width:100%;transform:translateY(-50%);}
.b .xh.tl{left:27px;top:27px;} .b .xh.tr{right:27px;top:27px;}
.b .xh.bl{left:27px;bottom:27px;} .b .xh.br{right:27px;bottom:27px;}

.b .wrap{position:relative;z-index:3;height:100%;padding:104px 96px 88px;display:flex;flex-direction:column;}
.b .wrap.mid{align-items:center;text-align:center;}
/* furniture full-bleed aunque el wrap centre el contenido */
.b .wrap.mid>.mh,.b .wrap.mid>.drule,.b .wrap.mid>.foot{width:100%;align-self:stretch;}

/* masthead */
.b .mh{display:flex;align-items:center;gap:18px;}
.b .tab{background:var(--acc);color:#fff;font:700 20px/1 var(--mono);letter-spacing:.14em;padding:10px 15px;}
.b .wm{font:700 27px/1 var(--osw);letter-spacing:.2em;text-transform:uppercase;color:var(--ink);}
.b .mh .rt{margin-left:auto;display:flex;align-items:center;gap:12px;font:500 19px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#6E6552;}
.b .mh .rt .ar{color:var(--acc);font-weight:700;}
.b .drule{margin-top:22px;border-top:2px dotted var(--mute);opacity:.7;}

/* kicker + monumento */
.b .kick{font:700 25px/1.1 var(--osw);letter-spacing:.22em;text-transform:uppercase;color:var(--acc);}
.b .mono-h{font-family:var(--cond);text-transform:uppercase;color:var(--ink);line-height:.9;letter-spacing:.006em;}
.b .c{color:var(--acc);}
.b .arule{width:184px;height:5px;background:var(--acc);}
.b .wrap.mid .arule{margin-left:auto;margin-right:auto;}

/* cuerpo */
.b .body{font:400 37px/1.36 var(--inter);color:var(--ink);letter-spacing:-.005em;}
.b .body b{font-weight:700;}
.b .lead{font:500 34px/1.4 var(--inter);color:#3a3226;}
.b .lead b{font-weight:700;color:var(--ink);}

/* spec block (cotas / dimension marks) */
.b .specrow{display:flex;border:1.5px solid var(--ink);background:rgba(255,255,255,.14);}
.b .cell{flex:1;padding:17px 22px;border-right:1.5px solid var(--line);}
.b .cell:last-child{border-right:0;}
.b .cell .k{font:500 16px/1 var(--mono);letter-spacing:.14em;color:#6E6552;text-transform:uppercase;}
.b .cell .v{font:700 27px/1 var(--mono);color:var(--ink);margin-top:9px;text-transform:uppercase;letter-spacing:.02em;}
.b .cell .v.c{color:var(--acc);}

/* footer */
.b .foot{margin-top:auto;display:flex;align-items:center;justify-content:space-between;
 font:600 20px/1 var(--mono);letter-spacing:.13em;text-transform:uppercase;color:var(--mute);}
.b .foot .lft{display:flex;align-items:center;gap:15px;}
.b .diana{position:relative;width:22px;height:22px;border:2px solid var(--acc);border-radius:50%;}
.b .diana::before,.b .diana::after{content:'';position:absolute;background:var(--acc);}
.b .diana::before{left:50%;top:-6px;width:2px;height:calc(100% + 12px);transform:translateX(-50%);}
.b .diana::after{top:50%;left:-6px;height:2px;width:calc(100% + 12px);transform:translateY(-50%);}
.b .foot .sw{color:var(--ink);}

/* registration target (cover) */
.b .target{position:relative;width:66px;height:66px;border:2.5px solid var(--acc);border-radius:50%;}
.b .target::before,.b .target::after{content:'';position:absolute;background:var(--acc);}
.b .target::before{left:50%;top:-16px;width:2.5px;height:calc(100% + 32px);transform:translateX(-50%);}
.b .target::after{top:50%;left:-16px;height:2.5px;width:calc(100% + 32px);transform:translateY(-50%);}
.b .target .dot{position:absolute;left:50%;top:50%;width:12px;height:12px;background:var(--acc);border-radius:50%;transform:translate(-50%,-50%);}

/* chart B-2 */
.b .legend{display:flex;gap:16px;margin-top:20px;}
.b .pill{display:inline-flex;align-items:center;gap:11px;font:700 19px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase;padding:11px 16px;}
.b .pill.yt{background:var(--acc);color:#fff;}
.b .pill.rl{background:#0000;border:2px dashed var(--ink);color:var(--ink);}
.b .pill .sq{width:13px;height:13px;}

/* diagrama B-3 */
.b .core{background:var(--ink);color:var(--paper);padding:30px 32px;position:relative;min-width:330px;}
.b .core .kk{font:500 20px/1 var(--mono);letter-spacing:.12em;color:var(--acc);text-transform:uppercase;}
.b .core .vv{font:400 46px/0.98 var(--cond);letter-spacing:.01em;text-transform:uppercase;margin-top:12px;}
.b .core .vv small{display:block;font:400 21px/1 var(--mono);color:var(--paper);opacity:.72;letter-spacing:.04em;text-transform:none;margin-top:11px;}
.b .core .cchip{position:absolute;top:-1px;right:-1px;width:20px;height:20px;
 background:var(--paper);border-left:1.5px solid var(--acc);border-bottom:1.5px solid var(--acc);}
.b .tickets{flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:15px;}
.b .tk{position:relative;border:1.5px solid var(--ink);padding:20px 20px 18px;background:rgba(255,255,255,.16);
 clip-path:polygon(0 0,calc(100% - 16px) 0,100% 16px,100% 100%,0 100%);}
.b .tk .n{font:700 17px/1 var(--mono);letter-spacing:.12em;color:var(--acc);}
.b .tk .l{font:400 33px/1 var(--cond);letter-spacing:.02em;text-transform:uppercase;color:var(--ink);margin-top:12px;}
.b .tk.more{border-style:dashed;background:#0000;}
.b .tk.more .l{color:var(--mute);}
.b .flow-arrow{font:400 58px/1 var(--osw);color:var(--acc);align-self:center;}

/* banner B-3 */
.b .banner{display:flex;align-items:stretch;border:1.5px solid var(--ink);}
.b .banner .seg1{background:var(--acc);color:#fff;font:700 30px/1 var(--osw);letter-spacing:.04em;text-transform:uppercase;
 padding:22px 26px;display:flex;align-items:center;white-space:nowrap;}
.b .banner .seg2{flex:1;padding:22px 26px;display:flex;align-items:center;font:500 27px/1.2 var(--inter);color:var(--ink);}

/* ── B-4 · dos paneles comparativos (80 / 20) ─────────────────────────────── */
.b .cols{display:grid;grid-template-columns:1.24fr 1fr;gap:22px;align-items:stretch;}
.b .panel{border:1.5px solid var(--ink);background:rgba(255,255,255,.16);display:flex;flex-direction:column;
 clip-path:polygon(0 0,calc(100% - 18px) 0,100% 18px,100% 100%,0 100%);}
.b .panel .ph{display:flex;align-items:center;justify-content:space-between;padding:16px 22px;}
.b .panel .ph .pt{font:400 32px/1 var(--cond);text-transform:uppercase;letter-spacing:.03em;}
.b .panel .ph .pct{font:700 20px/1 var(--mono);letter-spacing:.06em;}
.b .panel.ia .ph{background:var(--ink);color:var(--paper);}
.b .panel.ia .ph .pct{color:var(--acc);}
.b .panel.you .ph{background:var(--acc);color:#fff;}
.b .panel.you .ph .pct{color:#fff;}
.b .panel.ia .rows{padding:6px 22px 12px;}
.b .row{display:flex;align-items:center;gap:14px;padding:12px 0;border-bottom:1px solid var(--line);
 font:500 23px/1.18 var(--inter);color:var(--ink);}
.b .row:last-child{border-bottom:0;}
.b .row .ck{flex:none;width:24px;height:24px;border:1.5px solid var(--acc);color:var(--acc);
 font:700 16px/1 var(--mono);display:flex;align-items:center;justify-content:center;}
.b .panel.you .rows{flex:1;display:flex;flex-direction:column;padding:0;}
.b .panel.you .yr{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;
 padding:18px 22px;border-bottom:1.5px dotted var(--mute);}
.b .panel.you .yr:last-child{border-bottom:0;}
.b .panel.you .yr .yn{font:700 15px/1 var(--mono);letter-spacing:.16em;color:var(--acc);text-transform:uppercase;margin-bottom:12px;}
.b .panel.you .yr .yt{font:400 46px/0.98 var(--cond);text-transform:uppercase;letter-spacing:.02em;color:var(--ink);}
.b .panel.you .yr .ytt{font:400 34px/1.02 var(--cond);text-transform:uppercase;letter-spacing:.02em;color:var(--ink);}

/* ── B-5 · pipeline / flujo ───────────────────────────────────────────────── */
.b .flow{position:relative;display:flex;flex-direction:column;}
.b .flow::before{content:'';position:absolute;left:29px;top:44px;bottom:44px;width:0;
 border-left:2px dotted var(--mute);z-index:0;}
.b .step{position:relative;z-index:1;display:flex;align-items:center;gap:20px;padding:11px 0;}
.b .step .num{width:58px;height:58px;flex:none;border:1.5px solid var(--ink);background:var(--paper);
 display:flex;align-items:center;justify-content:center;font:700 26px/1 var(--mono);color:var(--ink);}
.b .step .mid{flex:1;display:flex;flex-direction:column;gap:4px;}
.b .step .nm{font:400 38px/0.98 var(--cond);text-transform:uppercase;letter-spacing:.02em;color:var(--ink);}
.b .step .sub{font:500 18px/1 var(--mono);letter-spacing:.06em;color:var(--mute);text-transform:uppercase;}
.b .step .tag{flex:none;font:700 17px/1 var(--mono);letter-spacing:.1em;padding:9px 13px;
 border:1.5px solid var(--line);color:var(--mute);text-transform:uppercase;background:rgba(255,255,255,.28);}
.b .step.you .num{background:var(--acc);border-color:var(--acc);color:#fff;}
.b .step.you .nm{color:var(--acc);}
.b .step.you .tag{background:var(--acc);border-color:var(--acc);color:#fff;}

/* ── B-6 · tickets P1–P5 ──────────────────────────────────────────────────── */
.b .plist{display:flex;flex-direction:column;gap:23px;}
.b .prow{display:flex;align-items:center;gap:22px;border:1.5px solid var(--ink);background:rgba(255,255,255,.16);
 padding:29px 26px;clip-path:polygon(0 0,calc(100% - 16px) 0,100% 16px,100% 100%,0 100%);}
.b .prow .pc{flex:none;width:66px;font:700 29px/1 var(--mono);letter-spacing:.02em;color:var(--acc);}
.b .prow .ptx{display:flex;align-items:baseline;gap:16px;flex:1;}
.b .prow .pt{font:400 46px/0.96 var(--cond);text-transform:uppercase;letter-spacing:.02em;color:var(--ink);}
.b .prow .pd{font:500 27px/1.15 var(--inter);color:#3a3226;}

/* ── B-7 · readout (evidencia UI/terminal) ────────────────────────────────── */
.b .readout{background:var(--ink);color:var(--paper);position:relative;padding:32px 34px 34px;font-family:var(--mono);}
.b .readout::after{content:'';position:absolute;top:0;right:0;width:22px;height:22px;background:var(--paper);
 border-left:1.5px solid var(--acc);border-bottom:1.5px solid var(--acc);}
.b .readout .rh{display:flex;align-items:center;justify-content:space-between;
 font:500 18px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:#B7AC93;
 padding-bottom:16px;border-bottom:1px solid #4a4234;}
.b .readout .rh .dot3{display:inline-flex;gap:7px;}
.b .readout .rh .dot3 i{width:11px;height:11px;border-radius:50%;background:#5a5140;}
.b .readout .rh .dot3 i.on{background:var(--acc);}
.b .readout .rl{display:flex;align-items:baseline;margin-top:23px;font:400 26px/1 var(--mono);color:var(--paper);}
.b .readout .rl .lb{white-space:nowrap;}
.b .readout .rl .dts{flex:1;border-bottom:2px dotted #5a5140;margin:0 16px;transform:translateY(-7px);}
.b .readout .rl .ok{white-space:nowrap;font-weight:700;color:var(--acc);letter-spacing:.04em;}
.b .readout .rf{margin-top:26px;font:500 20px/1 var(--mono);letter-spacing:.08em;color:#B7AC93;text-transform:uppercase;}
.b .readout .rf b{color:#fff;font-weight:700;}

/* ── B-8 · pull-quote (Darwin) ────────────────────────────────────────────── */
.b .pull{position:relative;padding:6px 0 0 4px;}
.b .pull .qm{font:600 138px/0.7 var(--serif);color:var(--acc);display:block;height:72px;}
.b .pull .qt{font:500 italic 51px/1.36 var(--serif);color:var(--ink);letter-spacing:-.01em;margin-top:10px;}
.b .pull .qt .c{font-style:italic;}
.b .pull .qa{margin-top:28px;font:600 20px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--mute);
 display:flex;align-items:center;gap:14px;}
.b .pull .qa::before{content:'';width:44px;height:2px;background:var(--acc);}

/* CTA B-9 */
.b .pf{display:flex;align-items:center;gap:30px;justify-content:center;}
.b .pfr{position:relative;width:152px;height:152px;flex:none;border:2px solid var(--ink);overflow:hidden;}
.b .pfr img{width:100%;height:100%;object-fit:cover;transform:scale(1.5);transform-origin:47% 32%;}
.b .tick{position:absolute;width:16px;height:16px;z-index:2;}
.b .tick::before,.b .tick::after{content:'';position:absolute;background:var(--acc);}
.b .tick::before{left:50%;top:0;width:2px;height:100%;transform:translateX(-50%);}
.b .tick::after{top:50%;left:0;height:2px;width:100%;transform:translateY(-50%);}
.b .tick.tl{left:-8px;top:-8px;} .b .tick.tr{right:-8px;top:-8px;}
.b .tick.bl{left:-8px;bottom:-8px;} .b .tick.br{right:-8px;bottom:-8px;}
.b .pfx{text-align:left;}
.b .pfx .nm{font:400 44px/1 var(--cond);letter-spacing:.02em;text-transform:uppercase;color:var(--ink);}
.b .pfx .rl{font:500 21px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);margin-top:12px;}
.b .btns{display:flex;gap:18px;width:100%;}
.b .btn{flex:1;text-align:center;font:700 29px/1 var(--osw);letter-spacing:.06em;text-transform:uppercase;padding:29px 20px;}
.b .btn.ig{background:var(--acc);color:#fff;}
.b .btn.yt{background:#0000;border:2.5px solid var(--ink);color:var(--ink);}
.b .sign{font:700 20px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--mute);}
.b .sign b{color:var(--acc);}
"""

# ── furniture helpers ────────────────────────────────────────────────────────
def frame():
    return ("<div class='egrid'></div>"
            "<div class='frame'></div>"
            "<div class='xh tl'></div><div class='xh tr'></div>"
            "<div class='xh bl'></div><div class='xh br'></div>"
            "<div class='grain'></div>")

def masthead(page):
    return (f"<div class='mh'><span class='tab'>{page} / 0{TOTAL}</span>"
            "<span class='wm'>CRISTHIAN FONSECA</span>"
            "<span class='rt'>@cristhianfonseca.jc<span class='ar'>&rarr;</span></span></div>"
            "<div class='drule'></div>")

def footer(right="DESLIZA &rarr;"):
    return ("<div class='foot'><span class='lft'><span class='diana'></span>"
            "SISTEMAS DE CONTENIDO &middot; IA</span>"
            f"<span class='sw'>{right}</span></div>")

def slide(page, inner, mid=False, right="DESLIZA &rarr;"):
    cls = "wrap mid" if mid else "wrap"
    return (f"<div class='slide b'>{frame()}"
            f"<div class='{cls}'>{masthead(page)}{inner}{footer(right)}</div></div>")

# ── B-2 chart (SVG bespoke) ──────────────────────────────────────────────────
CHART = """
<div style="margin-top:36px">
<svg viewBox="0 0 888 336" width="100%" style="display:block" font-family="'JetBrains Mono',monospace">
  <!-- gridlines verticales -->
  <g stroke="#CEC5B3" stroke-width="1">
    <line x1="272" y1="40" x2="272" y2="300"/>
    <line x1="466" y1="40" x2="466" y2="300"/>
    <line x1="660" y1="40" x2="660" y2="300"/>
    <line x1="854" y1="40" x2="854" y2="300"/>
  </g>
  <!-- ejes -->
  <g stroke="#211B14" stroke-width="2">
    <line x1="78" y1="34" x2="78" y2="300"/>
    <line x1="78" y1="300" x2="862" y2="300"/>
  </g>
  <path d="M78 34 l-6 12 h12 z" fill="#211B14"/>
  <path d="M862 300 l-12 -6 v12 z" fill="#211B14"/>
  <!-- umbral 7H -->
  <line x1="78" y1="74" x2="854" y2="74" stroke="#211B14" stroke-width="2" stroke-dasharray="3 7" opacity="0.85"/>
  <rect x="78" y="55" width="70" height="30" fill="#E1522A"/>
  <text x="113" y="75" fill="#ffffff" font-size="20" font-weight="700" text-anchor="middle">7H</text>
  <text x="850" y="40" fill="#6E6552" font-size="16" letter-spacing="1" text-anchor="end">UMBRAL DE CONFIANZA</text>
  <!-- area youtube -->
  <path d="M78 300 C 176 300 232 168 330 92 C 452 60 690 52 854 48 L 854 300 Z" fill="#E1522A" opacity="0.12"/>
  <!-- linea reels (debil, punteada) -->
  <path d="M78 300 C 300 292 560 258 854 168" fill="none" stroke="#211B14" stroke-width="3" stroke-dasharray="4 9" opacity="0.65"/>
  <!-- linea youtube (fuerte, coral) -->
  <path d="M78 300 C 176 300 232 168 330 92 C 452 60 690 52 854 48" fill="none" stroke="#E1522A" stroke-width="5.5" stroke-linecap="round"/>
  <!-- punto de cruce -->
  <circle cx="322" cy="80" r="8.5" fill="#E1522A" stroke="#F1EBDE" stroke-width="3"/>
  <text x="342" y="118" fill="#B23C18" font-size="17" font-weight="700" letter-spacing="1">CRUZA ANTES</text>
  <!-- puntos reels -->
  <g fill="#211B14" opacity="0.7">
    <rect x="270" y="286" width="7" height="7"/>
    <rect x="464" y="252" width="7" height="7"/>
    <rect x="658" y="214" width="7" height="7"/>
    <rect x="848" y="165" width="7" height="7"/>
  </g>
  <!-- etiquetas de eje -->
  <text x="470" y="326" fill="#5A5342" font-size="17" letter-spacing="2" text-anchor="middle">TIEMPO / SEMANAS &#8594;</text>
  <text transform="translate(50 168) rotate(-90)" fill="#5A5342" font-size="17" letter-spacing="2" text-anchor="middle">CONFIANZA &#8594;</text>
</svg>
<div class="legend">
  <span class="pill yt"><span class="sq" style="background:#fff"></span>YOUTUBE 20&ndash;30 MIN</span>
  <span class="pill rl"><span class="sq" style="border:2px dashed var(--ink)"></span>REELS 30s</span>
</div>
</div>
"""

# ── SLIDES ───────────────────────────────────────────────────────────────────
B = {}

# B-1 COVER (centrado)  —  sin cambios salvo contador /09
B[1] = slide(1,
  "<div style='flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center'>"
    "<div class='target' style='margin-bottom:44px'><span class='dot'></span></div>"
    "<div class='kick'>Automatizaci&oacute;n de contenido con IA</div>"
    "<div class='mono-h' style='font-size:137px;margin-top:30px'>UN VIDEO.<br><span class='c'>UN MES</span><br>DE CONTENIDO.</div>"
    "<div class='arule' style='margin:40px 0 40px'></div>"
    "<div class='lead' style='max-width:80%'>C&oacute;mo convertimos <b>1 video</b> en semanas de reels, carruseles y posts &mdash; casi todo automatizado con IA.</div>"
    "<div class='specrow' style='margin-top:48px;width:100%;text-align:left'>"
      "<div class='cell'><div class='k'>INPUT</div><div class='v'>1 VIDEO</div></div>"
      "<div class='cell'><div class='k'>OUTPUT</div><div class='v c'>30 D&Iacute;AS</div></div>"
      "<div class='cell'><div class='k'>MODO</div><div class='v'>AUTOMATIZADO</div></div>"
    "</div>"
  "</div>", mid=True)

# B-2  7 HORAS (data-viz)  —  sin cambios salvo contador
B[2] = slide(2,
  "<div class='kick' style='margin-top:52px'>La regla de las 7 horas</div>"
  "<div class='mono-h' style='font-size:158px;margin-top:16px'>7 <span class='c'>HORAS</span>.</div>"
  "<div class='arule' style='margin:26px 0 30px'></div>"
  "<div class='body' style='max-width:92%'>Una persona necesita pasar <b>~7 horas</b> contigo antes de confiar y comprarte.</div>"
  + CHART +
  "<div class='body' style='margin-top:34px;max-width:96%;font-weight:600'>No vendes m&aacute;s por publicar m&aacute;s. Vendes m&aacute;s por <span class='c'>generar m&aacute;s confianza</span>.</div>")

# B-3  1 VIDEO -> 5 PIEZAS (diagrama blueprint)  —  remate/banner nuevo
B[3] = slide(3,
  "<div class='kick' style='margin-top:52px'>El motor del sistema</div>"
  "<div class='mono-h' style='font-size:132px;margin-top:16px'>1 VIDEO, <span class='c'>5 PIEZAS</span>.</div>"
  "<div class='arule' style='margin:26px 0 28px'></div>"
  "<div class='body' style='max-width:94%'>De la <b>transcripci&oacute;n</b> de un solo video salen cinco formatos. La IA investiga, guioniza y dise&ntilde;a.</div>"
  "<div style='margin-top:48px;display:flex;align-items:stretch;gap:22px'>"
    "<div class='core'><div class='cchip'></div><div class='kk'>INPUT</div>"
      "<div class='vv'>1 VIDEO<small>+ transcripci&oacute;n</small></div></div>"
    "<div class='flow-arrow'>&rarr;</div>"
    "<div class='tickets'>"
      "<div class='tk'><div class='n'>01</div><div class='l'>reels</div></div>"
      "<div class='tk'><div class='n'>02</div><div class='l'>carruseles</div></div>"
      "<div class='tk'><div class='n'>03</div><div class='l'>posts</div></div>"
      "<div class='tk'><div class='n'>04</div><div class='l'>guiones</div></div>"
      "<div class='tk'><div class='n'>05</div><div class='l'>emails</div></div>"
      "<div class='tk more'><div class='n'>+</div><div class='l'>m&aacute;s</div></div>"
    "</div>"
  "</div>"
  "<div class='banner' style='margin-top:50px'>"
    "<div class='seg1'>EL COMBUSTIBLE</div>"
    "<div class='seg2'>La transcripci&oacute;n se la pasas a la IA y arma todo el sistema.</div>"
  "</div>")

# B-4  80 / 20 (dos paneles comparativos)  —  NUEVO
B[4] = slide(4,
  "<div class='kick' style='margin-top:44px'>Qui&eacute;n hace qu&eacute;</div>"
  "<div class='mono-h' style='font-size:114px;margin-top:14px'>LA IA HACE<br>EL <span class='c'>80%</span>.</div>"
  "<div class='arule' style='margin:24px 0 30px'></div>"
  "<div class='cols'>"
    "<div class='panel ia'>"
      "<div class='ph'><span class='pt'>La IA</span><span class='pct'>80%</span></div>"
      "<div class='rows'>"
        "<div class='row'><span class='ck'>&check;</span>Investiga los ganadores</div>"
        "<div class='row'><span class='ck'>&check;</span>Guion base</div>"
        "<div class='row'><span class='ck'>&check;</span>Miniaturas</div>"
        "<div class='row'><span class='ck'>&check;</span>Edici&oacute;n, animaciones, subt&iacute;tulos</div>"
        "<div class='row'><span class='ck'>&check;</span>Descripciones</div>"
        "<div class='row'><span class='ck'>&check;</span>Distribuci&oacute;n</div>"
        "<div class='row'><span class='ck'>&check;</span>Dise&ntilde;a los carruseles</div>"
      "</div>"
    "</div>"
    "<div class='panel you'>"
      "<div class='ph'><span class='pt'>Solo t&uacute;</span><span class='pct'>20%</span></div>"
      "<div class='rows'>"
        "<div class='yr'><div class='yn'>&mdash; 01 &mdash;</div><div class='yt'>Grabar</div></div>"
        "<div class='yr'><div class='yn'>&mdash; 02 &mdash;</div><div class='ytt'>Tu criterio<br>y tu esencia</div></div>"
      "</div>"
    "</div>"
  "</div>"
  "<div class='body' style='margin-top:30px;max-width:98%;font-weight:600'>Lo que genera confianza <span class='c'>no se automatiza</span>: tu cara y tu voz.</div>")

# B-5  EL FLUJO (pipeline 7 pasos)  —  NUEVO
def step(n, name, tag, sub="", you=False):
    cls = "step you" if you else "step"
    subhtml = f"<div class='sub'>{sub}</div>" if sub else ""
    return (f"<div class='{cls}'><div class='num'>{n}</div>"
            f"<div class='mid'><div class='nm'>{name}</div>{subhtml}</div>"
            f"<div class='tag'>{tag}</div></div>")

B[5] = slide(5,
  "<div class='kick' style='margin-top:40px'>De la idea a publicar</div>"
  "<div class='mono-h' style='font-size:88px;line-height:1.12;margin-top:14px'>EL FLUJO,<br>DE PUNTA A <span class='c'>PUNTA</span>.</div>"
  "<div class='arule' style='margin:22px 0 26px'></div>"
  "<div class='flow'>"
    + step("1", "Investigar ganadores", "IA")
    + step("2", "Guionizar", "IA", sub="intro + CTA")
    + step("3", "Grabar", "T&Uacute;", sub="&uacute;nico paso manual", you=True)
    + step("4", "Editar con IA", "IA")
    + step("5", "T&iacute;tulo + miniatura", "IA")
    + step("6", "Distribuir", "IA")
    + step("7", "Publicar", "IA")
  + "</div>"
  "<div class='body' style='margin-top:26px;max-width:98%;font-weight:600'><span class='c'>Un solo paso</span> es tuyo. El resto corre solo.</div>")

# B-6  LAS 5 P (tickets)  —  NUEVO
def prow(code, term, desc):
    return (f"<div class='prow'><span class='pc'>{code}</span>"
            f"<span class='ptx'><span class='pt'>{term}</span>"
            f"<span class='pd'>&mdash; {desc}</span></span></div>")

B[6] = slide(6,
  "<div class='kick' style='margin-top:46px'>El gancho que retiene</div>"
  "<div class='mono-h' style='font-size:118px;margin-top:14px'>LA INTRO: <span class='c'>5 P</span>.</div>"
  "<div class='arule' style='margin:24px 0 32px'></div>"
  "<div class='plist'>"
    + prow("P1", "Promesa", "qu&eacute; va a conseguir")
    + prow("P2", "Prueba", "por qu&eacute; creerte")
    + prow("P3", "Plan", "c&oacute;mo lo vas a lograr")
    + prow("P4", "Picture", "p&iacute;ntale el resultado")
    + prow("P5", "Pain", "el dolor real")
  + "</div>"
  "<div class='body' style='margin-top:48px;max-width:98%;font-weight:600'>Sin gancho no hay sistema: si no se quedan, no hay <span class='c'>7 horas</span>.</div>")

# B-7  EL RESULTADO (readout)  —  NUEVO
B[7] = slide(7,
  "<div class='kick' style='margin-top:44px'>El resultado</div>"
  "<div class='mono-h' style='font-size:108px;line-height:1.1;margin-top:14px'>TE LEVANTAS<br>Y <span class='c'>YA EST&Aacute; HECHO</span>.</div>"
  "<div class='arule' style='margin:24px 0 30px'></div>"
  "<div class='body' style='max-width:97%'>Por la ma&ntilde;ana ya tienes <b>2&ndash;3 carruseles</b> y los guiones listos. T&uacute; solo grabas, subes al Drive, y la IA edita, subtitula y publica.</div>"
  "<div class='readout' style='margin-top:48px'>"
    "<div class='rh'><span>OUTPUT &middot; 08:00 AM</span><span class='dot3'><i class='on'></i><i></i><i></i></span></div>"
    "<div class='rl'><span class='lb'>&gt; 2&ndash;3 carruseles</span><span class='dts'></span><span class='ok'>LISTOS &check;</span></div>"
    "<div class='rl'><span class='lb'>&gt; guiones</span><span class='dts'></span><span class='ok'>LISTOS &check;</span></div>"
    "<div class='rf'>STATUS: <b>la IA edita, subtitula y publica</b></div>"
  "</div>"
  "<div class='body' style='margin-top:50px;max-width:98%;font-weight:700'>M&aacute;s contenido. Mejor. En <span class='c'>menos tiempo</span>.</div>")

# B-8  POR QUÉ AHORA (Darwin, pull-quote)  —  NUEVO
B[8] = slide(8,
  "<div class='kick' style='margin-top:48px'>Por qu&eacute; ahora</div>"
  "<div class='mono-h' style='font-size:120px;margin-top:14px'>ADÁPTATE O<br><span class='c'>DESAPARECE</span>.</div>"
  "<div class='arule' style='margin:28px 0 44px'></div>"
  "<div class='pull'>"
    "<span class='qm'>&ldquo;</span>"
    "<div class='qt'>No sobrevive el m&aacute;s fuerte, sino el que mejor <span class='c'>se adapta</span>.</div>"
    "<div class='qa'>Charles Darwin &middot; adaptado</div>"
  "</div>"
  "<div class='body' style='margin-top:56px;max-width:98%'>Si no te adaptas a la IA ahora, en menos de un a&ntilde;o est&aacute;s fuera del mercado.</div>"
  "<div class='body' style='margin-top:44px;max-width:98%;font-weight:700'>El que aparece en todos lados, con calidad, gana.</div>")

# B-9 CTA (centrado)  —  reusa el S4 viejo, sin la cita Darwin
B[9] = slide(9,
  "<div style='flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;width:100%'>"
    "<div class='kick'>El sistema completo</div>"
    "<div class='mono-h' style='font-size:172px;margin-top:40px'>S&Iacute;GUEME.</div>"
    "<div class='arule' style='margin:36px 0 38px'></div>"
    "<div class='body' style='max-width:90%'>Cada semana desgloso el <span class='c'>sistema completo</span> &mdash; guiones, prompts, edici&oacute;n con IA y distribuci&oacute;n &mdash; paso a paso.</div>"
    "<div class='pf' style='margin-top:52px'>"
      "<div class='pfr'><img src='" + ASSET + "'>"
        "<span class='tick tl'></span><span class='tick tr'></span>"
        "<span class='tick bl'></span><span class='tick br'></span></div>"
      "<div class='pfx'><div class='nm'>Cristhian Fonseca</div><div class='rl'>Sistemas de contenido &middot; IA</div></div>"
    "</div>"
    "<div class='btns' style='margin-top:46px'>"
      "<div class='btn ig'>Seguir en Instagram</div>"
      "<div class='btn yt'>Suscribirte en YouTube</div>"
    "</div>"
    "<div class='sign' style='margin-top:42px'>No lo montes solo. <b>Te muestro c&oacute;mo.</b></div>"
  "</div>", mid=True, right=f"FIN &middot; 0{TOTAL}")

for n, html in B.items():
    (REN / f"B-{n}.html").write_text(doc(B_CSS, html), encoding="utf-8")

print("OK: escritos", sorted(str(p.name) for p in REN.glob("B-*.html")))
