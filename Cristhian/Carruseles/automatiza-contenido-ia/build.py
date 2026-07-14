#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de carruseles premium para la marca de Cristhian.
Nicho: IA para negocio (automatización de contenido). Modo CLARO.
3 modos visuales (A Editorial · B Blueprint/Spec · C UI/Product) sobre el mismo copy.
Emite render/<modo>-<n>.html (1080x1350, fuentes @import) para render 2x con Chrome headless.
"""
import os, pathlib

HERE = pathlib.Path(__file__).parent
REN = HERE / "render"; REN.mkdir(exist_ok=True)
ASSET = "../assets/cristhian.jpg"

# ─────────────────────────────────────────────────────────────────────────────
# TOKENS DE MARCA (compartidos)
# ─────────────────────────────────────────────────────────────────────────────
INK   = "#211B14"   # tinta cálida (nunca #000)
PAPER = "#F1EBDE"   # crema papel
PAPER2= "#F4F0E8"   # crema más claro (modo UI)
ACC   = "#E1522A"   # acento coral/naranja ÚNICO (guiño a sus gafas)
ACC_D = "#B23C18"   # sombra del acento
LINE  = "#CEC5B3"   # keylines/grid
MUTE  = "#8B8168"   # texto secundario / mono tenue

FONTS = ("https://fonts.googleapis.com/css2?"
  "family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;0,9..144,700;1,9..144,500;1,9..144,600&"
  "family=Archivo:wght@400;500;600;700;800;900&"
  "family=Anton&family=Oswald:wght@500;600;700&"
  "family=Inter:wght@400;500;600;700;800&"
  "family=JetBrains+Mono:wght@400;500;700&display=swap")

def doc(css, body):
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'>"
            f"<style>@import url('{FONTS}');{BASE}{css}</style></head>"
            f"<body>{body}</body></html>")

BASE = f"""
*{{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased;text-rendering:geometricPrecision;}}
:root{{--ink:{INK};--paper:{PAPER};--paper2:{PAPER2};--acc:{ACC};--accd:{ACC_D};--line:{LINE};--mute:{MUTE};
--serif:'Fraunces','Georgia',serif;--grot:'Archivo','Helvetica Neue',sans-serif;
--mono:'JetBrains Mono','Menlo',monospace;--cond:'Anton',sans-serif;--osw:'Oswald',sans-serif;--inter:'Inter',sans-serif;}}
.slide{{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--paper);color:var(--ink);}}
.grain{{position:absolute;inset:0;z-index:8;pointer-events:none;mix-blend-mode:multiply;opacity:.05;
 background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");background-size:250px;}}
"""

# ═════════════════════════════════════════════════════════════════════════════
# MODO A — EDITORIAL CLARO  (Fraunces serif × Archivo × mono · grilla suave)
# ═════════════════════════════════════════════════════════════════════════════
A_CSS = """
.a{font-family:var(--grot);}
.a .grid{position:absolute;inset:0;z-index:0;opacity:.45;
 background-image:repeating-linear-gradient(0deg,transparent 0 53px,var(--line) 53px 54px),repeating-linear-gradient(90deg,transparent 0 53px,var(--line) 53px 54px);}
.a .wrap{position:relative;z-index:3;height:100%;padding:96px;display:flex;flex-direction:column;}
.a .mh{display:flex;justify-content:space-between;align-items:center;font:700 20px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--ink);}
.a .mh .dot{width:12px;height:12px;background:var(--acc);border-radius:2px;display:inline-block;margin-right:12px;vertical-align:-1px;}
.a .eye{font:500 22px/1 var(--mono);letter-spacing:.22em;text-transform:uppercase;color:var(--acc);}
.a .h1{font:600 128px/0.92 var(--serif);letter-spacing:-.02em;}
.a .h1 .it{font-style:italic;font-weight:500;color:var(--acc);}
.a .sub{font:500 40px/1.3 var(--grot);color:var(--ink);}
.a .sub b{font-weight:800;}
.a .foot{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font:600 22px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--mute);}
.a .foot .sw{color:var(--ink);}
.a .rule{height:3px;background:var(--ink);width:120px;opacity:.85;}
/* evidencia editorial */
.a .row{display:flex;align-items:center;gap:26px;}
.a .barlbl{font:700 26px/1.1 var(--grot);width:340px;}
.a .barlbl small{display:block;font:500 22px/1.2 var(--mono);color:#5A5342;text-transform:uppercase;letter-spacing:.08em;margin-top:8px;}
.a .track{flex:1;height:36px;background:#E4DDCC;border-radius:18px;position:relative;overflow:hidden;}
.a .bar{position:absolute;left:0;top:0;height:36px;border-radius:18px;}
.a .bar.weak{background:#B4AB96;}
.a .bar.strong{background:var(--acc);}
.a .track .cap{position:absolute;right:16px;top:50%;transform:translateY(-50%);font:700 20px/1 var(--mono);color:#fff;}
.a .fmt{flex:1;border:2px solid var(--ink);border-radius:16px;padding:26px 28px;font:800 33px/1 var(--grot);display:flex;align-items:center;gap:16px;}
.a .fmt .d{width:15px;height:15px;border-radius:50%;background:var(--acc);flex:none;}
.a .node{display:flex;flex-direction:column;align-items:flex-start;justify-content:center;background:var(--ink);color:var(--paper);
 padding:30px 36px;border-radius:16px;min-width:310px;}
.a .chip{background:#0000;border:2px solid var(--ink);color:var(--ink);font:700 30px/1 var(--grot);padding:20px 26px;border-radius:12px;text-align:center;}
.a .chip .n{font:500 18px/1 var(--mono);color:var(--acc);letter-spacing:.1em;display:block;margin-bottom:8px;text-transform:uppercase;}
/* CTA */
.a .pf{display:flex;align-items:center;gap:30px;}
.a .pf .ph{width:158px;height:158px;border-radius:50%;overflow:hidden;border:3px solid var(--ink);flex:none;}
.a .pf .ph img{width:100%;height:100%;object-fit:cover;object-position:44% 26%;transform:scale(1.34);}
.a .pf .nm{font:800 40px/1 var(--grot);}
.a .pf .nm small{display:block;font:500 24px/1.3 var(--mono);color:var(--mute);text-transform:uppercase;letter-spacing:.06em;margin-top:8px;}
.a .btns{display:flex;gap:20px;}
.a .btn{flex:1;text-align:center;font:800 30px/1 var(--grot);padding:30px;border-radius:16px;letter-spacing:.01em;}
.a .btn.ig{background:var(--acc);color:#fff;}
.a .btn.yt{background:#0000;border:2.5px solid var(--ink);color:var(--ink);}
"""

def a_slide(inner, mh_r="SISTEMAS DE CONTENIDO · IA"):
    return (f"<div class='slide a'><div class='grid'></div><div class='grain'></div>"
            f"<div class='wrap'><div class='mh'><span><span class='dot'></span>CRISTHIAN FONSECA</span>"
            f"<span>{mh_r}</span></div>{inner}</div></div>")

def a_foot(sw="Desliza →"):
    return f"<div class='foot'><span>@cristhianfonseca.jc</span><span class='sw'>{sw}</span></div>"

A = {}
A[1] = a_slide(
  "<div class='eye' style='margin-top:118px'>Automatización de contenido con IA</div>"
  "<div class='h1' style='margin-top:26px'>Un video.<br><span class='it'>Un mes</span> de contenido.</div>"
  "<div class='sub' style='margin-top:40px;max-width:82%'>Cómo convertimos <b>1 video</b> en semanas de reels, carruseles y posts — casi todo automatizado con IA.</div>"
  "<div style='flex:1'></div>"
  "<div style='display:flex;gap:18px'>"
    "<div class='fmt'><span class='d'></span>Reel</div>"
    "<div class='fmt'><span class='d'></span>Carrusel</div>"
    "<div class='fmt'><span class='d'></span>Post</div>"
  "</div>"
  "<div class='foot' style='margin-top:44px'><span>@cristhianfonseca.jc</span><span class='sw'>Desliza →</span></div>")

A[2] = a_slide(
  "<div class='eye' style='margin-top:110px'>La regla de las 7 horas</div>"
  "<div class='h1' style='margin-top:22px'>7 <span class='it'>horas</span>.</div>"
  "<div class='sub' style='margin-top:26px;max-width:86%'>Una persona necesita pasar ~<b>7 horas</b> contigo antes de confiar y comprarte.</div>"
  "<div style='margin-top:64px;display:flex;flex-direction:column;gap:44px'>"
    "<div class='row'><div class='barlbl'>Reels de 30s<small>tardas una eternidad</small></div>"
      "<div class='track'><div class='bar weak' style='width:15%'></div></div></div>"
    "<div class='row'><div class='barlbl'>YouTube 20–30 min<small>llegas antes a las 7h</small></div>"
      "<div class='track'><div class='bar strong' style='width:95%'></div><span class='cap'>7h ✓</span></div></div>"
  "</div>"
  "<div class='rule' style='margin:64px 0 22px'></div>"
  "<div class='sub' style='max-width:88%;font-weight:700'>No vendes más por publicar más. Vendes más por <span style='color:var(--acc)'>generar más confianza</span>.</div>"
  + a_foot())

A[3] = a_slide(
  "<div class='eye' style='margin-top:110px'>El motor del sistema</div>"
  "<div class='h1' style='margin-top:22px'>1 video, <span class='it'>5 piezas</span>.</div>"
  "<div class='sub' style='margin-top:26px;max-width:86%'>De la <b>transcripción</b> de un solo video salen cinco formatos. La IA investiga, guioniza y diseña.</div>"
  "<div style='margin-top:56px;display:flex;align-items:center;gap:24px'>"
    "<div class='node'><span style='font:800 48px/1 var(--grot)'>1 video</span><span style='font:500 24px/1 var(--mono);color:var(--acc);margin-top:12px'>+ transcripción</span></div>"
    "<div style='font:400 60px/1 var(--grot);color:var(--acc)'>→</div>"
    "<div style='flex:1;display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px'>"
      "<div class='chip'><span class='n'>01</span>Reels</div>"
      "<div class='chip'><span class='n'>02</span>Carruseles</div>"
      "<div class='chip'><span class='n'>03</span>Posts</div>"
      "<div class='chip'><span class='n'>04</span>Guiones</div>"
      "<div class='chip'><span class='n'>05</span>Emails</div>"
      "<div class='chip' style='border-style:dashed;color:var(--mute)'>+ más</div>"
    "</div>"
  "</div>"
  "<div class='rule' style='margin:60px 0 22px'></div>"
  "<div class='sub' style='max-width:88%;font-weight:700'>La IA hace el <span style='color:var(--acc)'>80%</span>. Tú solo grabas y le pones tu esencia.</div>"
  + a_foot())

A[4] = a_slide(
  "<div class='eye' style='margin-top:110px'>No te quedes fuera</div>"
  "<div class='h1' style='margin-top:22px'>Sígueme.</div>"
  "<div class='sub' style='margin-top:26px;max-width:88%'>«No sobrevive el más fuerte, sino el que mejor <span class='it' style='font-family:var(--serif);color:var(--acc)'>se adapta</span>». Si no te adaptas a la IA ahora, en menos de un año estás fuera.</div>"
  "<div class='rule' style='margin:72px 0 54px'></div>"
  "<div class='pf' style='margin-bottom:34px'><div class='ph'><img src='" + ASSET + "'></div>"
    "<div class='nm'>Cristhian Fonseca<small>Sistemas de contenido · IA</small></div></div>"
  "<div class='btns'><div class='btn ig'>Seguir en Instagram</div><div class='btn yt'>Suscribirte en YouTube</div></div>"
  "<div class='sub' style='margin-top:34px;font-weight:700;text-align:center'>Cada semana desgloso el <span style='color:var(--acc)'>sistema completo</span>, paso a paso.</div>",
  mh_r="EL SISTEMA COMPLETO")

# escribir HTML
for n,html in A.items():
    (REN/f"A-{n}.html").write_text(doc(A_CSS, html), encoding="utf-8")

print("OK: escritos", sorted(str(p.name) for p in REN.glob("A-*.html")))
