#!/usr/bin/env python3
"""Variante V3 — MASCOTA: personaje 3D coleccionable integrado en los slides.
Tokens de marca Camilo (skill carrusel-camilo). Uso: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
import os
ASSETS = Path(os.environ.get("CAMILO_ASSETS", HERE / "assets")).resolve()

FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&family=Caveat:wght@600&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;
  font-family:'Archivo',sans-serif;background:#151312;color:#F4EFE7;
  --raise:#1F1B18;--ink:#F4EFE7;--dim:#A79D90;--acc:#E9683C;
  --glow:rgba(233,104,60,.45);--line:rgba(244,239,231,.14)}
.grid-tech{position:absolute;inset:0;z-index:0;background-image:
  linear-gradient(rgba(244,239,231,.045) 1px,transparent 1px),
  linear-gradient(90deg,rgba(244,239,231,.045) 1px,transparent 1px);background-size:90px 90px}
.vignette{position:absolute;inset:0;z-index:2;
  background:radial-gradient(ellipse at center,transparent 52%,rgba(0,0,0,.38) 100%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none}
.cross{position:absolute;z-index:5;font-family:'JetBrains Mono';font-size:26px;
  color:var(--line);line-height:1}
.content{position:absolute;inset:0;z-index:4;padding:84px;display:flex;flex-direction:column}
.masthead{display:flex;justify-content:space-between;align-items:baseline;
  font-family:'JetBrains Mono';font-weight:500;font-size:20px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--dim)}
.footer{display:flex;justify-content:space-between;align-items:baseline;margin-top:auto;
  font-family:'JetBrains Mono';font-weight:500;font-size:20px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--dim)}
.footer .go{color:var(--acc);font-weight:700}
.chip{display:inline-block;font-family:'JetBrains Mono';font-weight:700;font-size:22px;
  letter-spacing:.2em;text-transform:uppercase;color:var(--acc);
  border:1.5px solid var(--acc);padding:12px 26px;border-radius:6px}
.monu{font-family:'Archivo Black';line-height:.98;letter-spacing:-.015em;
  text-transform:uppercase;color:var(--ink)}
.monu .ital{font-family:'Fraunces',serif;font-style:italic;font-weight:600;
  text-transform:none;color:var(--acc)}
.body{font-size:34px;line-height:1.42;color:var(--dim)}
.body b{color:var(--ink);font-weight:700}
.microlabel{font-family:'JetBrains Mono';font-weight:500;font-size:23px;
  letter-spacing:.18em;text-transform:uppercase;color:var(--dim)}
.hand{font-family:'Caveat';font-weight:600;font-size:46px;color:var(--acc)}
.term{background:#1F1B18;border:1px solid rgba(244,239,231,.14);border-radius:18px;
  box-shadow:0 34px 90px rgba(0,0,0,.45);overflow:hidden}
.term-bar{display:flex;align-items:center;gap:10px;padding:20px 26px;
  border-bottom:1px solid rgba(244,239,231,.1)}
.term-bar i{width:16px;height:16px;border-radius:50%;display:block}
.term-title{margin-left:14px;font-family:'JetBrains Mono';font-size:20px;color:#A79D90}
.term-body{padding:34px 40px;font-family:'JetBrains Mono';font-weight:500;font-size:26px;
  line-height:1.8;color:#E8E2D6}
.term-body .p{color:#7BC98A}
.term-body .c{color:#7A7164}
.term-hl{display:inline-block;border:2px solid #E9683C;border-radius:10px;
  padding:2px 16px;color:#E9683C;font-weight:700}
.mascota{position:absolute;z-index:5;filter:drop-shadow(0 30px 40px rgba(0,0,0,.5))}
.suelo{position:absolute;z-index:4;border-radius:50%;
  background:radial-gradient(ellipse,var(--glow) 0%,transparent 68%)}
"""

GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n">
<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2"/>
<feColorMatrix type="saturate" values="0"/></filter>
<rect width="100%" height="100%" filter="url(#n)" opacity="0.06"/></svg>"""


def crosses():
    pos = [("64px", "64px"), ("64px", None), (None, "64px"), (None, None)]
    out = []
    for top, left in pos:
        style = (f"top:{top};" if top else "bottom:64px;") + (f"left:{left}" if left else "right:64px")
        out.append(f'<span class="cross" style="{style}">+</span>')
    return "".join(out)


def masthead(page, total):
    return (f'<div class="masthead"><span>CAMILO — IA &amp; AGENTES</span><span>JUL 2026</span>'
            f'<span>{page:02d}/{total:02d}</span></div>')


def footer(swipe=True):
    right = '<span class="go">DESLIZA →</span>' if swipe else ""
    return f'<div class="footer"><span>@camilo</span>{right}</div>'


def slide_portada():
    return f"""
<div class="slide">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN}{crosses()}
 <div class="suelo" style="width:560px;height:150px;right:30px;bottom:100px;opacity:.8"></div>
 <img class="mascota" src="{ASSETS}/mascota-saludo.png"
      style="width:520px;right:44px;bottom:150px">
 <div class="content">
  {masthead(1, 3)}
  <div style="margin-top:56px"><span class="chip">[ LANZAMIENTO ]</span></div>
  <h1 class="monu" style="font-size:104px;margin-top:38px;max-width:900px">
    SONNET 5<br>YA ES EL<br>MODELO POR<br><span class="ital">defecto.</span></h1>
  <p class="body" style="margin-top:34px;max-width:470px">
    Anthropic lanzó Sonnet 5, <b>el Sonnet más agéntico hasta ahora</b>, y desde
    hoy es el modelo por defecto en los planes Free y Pro.</p>
  {footer()}
 </div>
</div>"""


def slide_terminal():
    lines = [
        '<span class="p">camilo@ia ~ %</span> claude --model sonnet-5',
        '<span class="c">▸ tarifa promocional activa…</span>',
        '✓ entrada&nbsp;&nbsp;&nbsp;$2 / millón de tokens',
        '✓ salida&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;$10 / millón de tokens',
        '<span class="term-hl">→ válido hasta 31 AGO 2026</span>',
    ]
    body = "<br>".join(lines)
    return f"""
<div class="slide">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN}{crosses()}
 <div class="content">
  {masthead(2, 3)}
  <div style="margin-top:80px;display:flex;gap:28px;align-items:baseline">
    <span style="font-family:'Archivo Black';font-size:64px;color:var(--acc)">02/</span>
    <h2 class="monu" style="font-size:76px">PRECIO PROMO<br>HASTA EL 31/AGO</h2>
  </div>
  <div style="margin-top:70px;position:relative;width:880px">
    <div class="term"><div class="term-bar">
      <i style="background:#E9683C"></i><i style="background:#D9B96A"></i>
      <i style="background:#7BC98A"></i><span class="term-title">camilo@ia — sonnet 5 · precio</span></div>
      <div class="term-body">{body}</div></div>
  </div>
  <p class="microlabel" style="margin-top:56px;max-width:640px">DESPUÉS SUBE A
    $3 / $15 POR MILLÓN DE TOKENS</p>
  {footer()}
 </div>
 <img class="mascota" src="{ASSETS}/mascota-laptop.png"
      style="width:400px;right:36px;bottom:120px">
 <div class="suelo" style="width:430px;height:110px;right:24px;bottom:86px;opacity:.7"></div>
</div>"""


def slide_cta():
    return f"""
<div class="slide">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN}{crosses()}
 <div class="suelo" style="width:520px;height:140px;right:34px;bottom:96px;opacity:.8"></div>
 <img class="mascota" src="{ASSETS}/mascota-senala.png"
      style="width:470px;right:30px;bottom:150px">
 <div class="content">
  {masthead(3, 3)}
  <div style="margin-top:68px"><span class="microlabel">↓ ÚLTIMO PASO</span></div>
  <h2 class="monu" style="font-size:98px;margin-top:28px;max-width:820px">
    COMENTA<br><span style="color:var(--acc)">SONNET</span><br>Y PRUÉBALO YA</h2>
  <p class="body" style="margin-top:34px;max-width:470px">
    Te escribo por DM cómo <b>activar Sonnet 5 gratis</b> y sacarle todo a su
    modo agéntico desde hoy.</p>
  {footer(swipe=False)}
 </div>
</div>"""


SLIDES = [slide_portada, slide_terminal, slide_cta]

if __name__ == "__main__":
    import sys
    OUT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
    render = OUT / "render"
    render.mkdir(parents=True, exist_ok=True)
    css = CSS.replace("__FONTS__", FONTS)
    page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            '<body style="background:#000">{body}</body></html>')
    for i, fn in enumerate(SLIDES, 1):
        (render / f"slide-{i}.html").write_text(page.format(css=css, body=fn()))
    print(f"OK — {len(SLIDES)} slides en {render}")
