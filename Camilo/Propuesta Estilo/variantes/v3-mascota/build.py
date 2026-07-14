#!/usr/bin/env python3
"""Variante V3 — MASCOTA: personaje 3D coleccionable integrado en los slides.
Tokens de marca Camilo (skill carrusel-camilo). Uso: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
ASSETS = (HERE / ".." / ".." / "assets").resolve()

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
  {masthead(1, 8)}
  <div style="margin-top:56px"><span class="chip">[ NOTICIA ]</span></div>
  <h1 class="monu" style="font-size:108px;margin-top:38px;max-width:900px">
    CLAUDE<br>APRENDIÓ A<br>TRABAJAR <span class="ital">solo.</span></h1>
  <p class="body" style="margin-top:36px;max-width:500px">
    Los nuevos agentes ejecutan proyectos completos: <b>investigan, deciden y
    entregan</b> sin que estés ahí.</p>
  {footer()}
 </div>
</div>"""


def slide_terminal():
    lines = [
        '<span class="p">camilo@ia ~ %</span> agente-noticias --hoy',
        '<span class="c">▸ escaneando 14 fuentes de IA…</span>',
        '✓ 2 historias con impacto real',
        '✓ guion + diseño + render listos',
        '<span class="term-hl">→ carrusel publicado · 07:12 AM</span>',
    ]
    body = "<br>".join(lines)
    return f"""
<div class="slide">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN}{crosses()}
 <div class="content">
  {masthead(2, 8)}
  <div style="margin-top:80px;display:flex;gap:28px;align-items:baseline">
    <span style="font-family:'Archivo Black';font-size:64px;color:var(--acc)">02/</span>
    <h2 class="monu" style="font-size:76px">ESTO CORRE SOLO<br>CADA MAÑANA</h2>
  </div>
  <div style="margin-top:70px;position:relative;width:880px">
    <div class="term"><div class="term-bar">
      <i style="background:#E9683C"></i><i style="background:#D9B96A"></i>
      <i style="background:#7BC98A"></i><span class="term-title">camilo@ia — pipeline diario</span></div>
      <div class="term-body">{body}</div></div>
  </div>
  <p class="microlabel" style="margin-top:56px;max-width:600px">PIPELINE REAL —
    AUTOMATIZADO CON CLAUDE</p>
  {footer()}
 </div>
 <img class="mascota" src="{ASSETS}/mascota-laptop.png"
      style="width:400px;right:36px;bottom:120px">
 <div class="suelo" style="width:430px;height:110px;right:24px;bottom:86px;opacity:.7"></div>
</div>"""


SLIDES = [slide_portada, slide_terminal]

if __name__ == "__main__":
    render = HERE / "render"
    render.mkdir(exist_ok=True)
    css = CSS.replace("__FONTS__", FONTS)
    page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            '<body style="background:#000">{body}</body></html>')
    for i, fn in enumerate(SLIDES, 1):
        (render / f"slide-{i}.html").write_text(page.format(css=css, body=fn()))
    print(f"OK — {len(SLIDES)} slides en {render}")
