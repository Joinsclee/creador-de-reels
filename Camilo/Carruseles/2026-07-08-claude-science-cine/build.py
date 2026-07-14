#!/usr/bin/env python3
"""Variante V2 — CINE: image-led, heroes cinematográficos a sangre + scrim direccional.
Tokens de marca Camilo (skill carrusel-camilo). Uso: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent
import os
ASSETS = Path(os.environ.get("CAMILO_ASSETS", HERE / ".." / "brand")).resolve()

FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&family=Caveat:wght@600&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;
  font-family:'Archivo',sans-serif;background:#151312;color:#F4EFE7;
  --ink:#F4EFE7;--dim:#B5ACA0;--acc:#E9683C;--glow:rgba(233,104,60,.45);
  --line:rgba(244,239,231,.16)}
.hero-fallback{position:absolute;inset:0;z-index:0;
  background:radial-gradient(ellipse at 50% 30%,#2A2320 0%,#151312 70%)}
.hero{position:absolute;inset:0;z-index:1;width:100%;height:100%;object-fit:cover}
.scrim{position:absolute;inset:0;z-index:2;background:
  linear-gradient(to top,rgba(15,13,12,.96) 0%,rgba(15,13,12,.82) 22%,
  rgba(15,13,12,.25) 48%,rgba(15,13,12,.12) 62%,rgba(15,13,12,.38) 100%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none}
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
  border:1.5px solid var(--acc);padding:12px 26px;border-radius:6px;
  background:rgba(21,19,18,.55);backdrop-filter:blur(4px)}
.monu{font-family:'Archivo Black';line-height:.98;letter-spacing:-.015em;
  text-transform:uppercase;color:var(--ink);text-shadow:0 4px 40px rgba(0,0,0,.55)}
.monu .ital{font-family:'Fraunces',serif;font-style:italic;font-weight:600;
  text-transform:none;color:var(--acc)}
.body{font-size:34px;line-height:1.42;color:var(--dim)}
.body b{color:var(--ink);font-weight:700}
.microlabel{font-family:'JetBrains Mono';font-weight:500;font-size:23px;
  letter-spacing:.18em;text-transform:uppercase;color:var(--dim)}
.bignum{font-family:'Archivo Black';color:var(--acc);line-height:.9;
  letter-spacing:-.02em;text-shadow:0 0 110px var(--glow)}
"""

GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n">
<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2"/>
<feColorMatrix type="saturate" values="0"/></filter>
<rect width="100%" height="100%" filter="url(#n)" opacity="0.06"/></svg>"""


def masthead(page, total):
    return (f'<div class="masthead"><span>CAMILO — IA &amp; AGENTES</span><span>JUL 2026</span>'
            f'<span>{page:02d}/{total:02d}</span></div>')


def footer(swipe=True, auto=True):
    right = '<span class="go">DESLIZA →</span>' if swipe else ""
    mt = "" if auto else 'style="margin-top:64px"'
    return f'<div class="footer" {mt}><span>@camilo</span>{right}</div>'


def slide_portada():
    return f"""
<div class="slide">
 <div class="hero-fallback"></div>
 <img class="hero" src="{ASSETS}/hero-ciencia.png">
 <div class="scrim"></div>{GRAIN}
 <div class="content">
  {masthead(1, 3)}
  <div style="margin-top:34px"><span class="chip">[ LANZAMIENTO ]</span></div>
  <div style="margin-top:auto">
   <h1 class="monu" style="font-size:112px">CLAUDE<br>AHORA HACE<br><span class="ital">ciencia.</span></h1>
   <p class="body" style="margin-top:30px;max-width:840px">
     Anthropic presentó Claude Science: un <b>workbench de IA</b> que analiza
     literatura, corre investigación multi-paso y entrega <b>artefactos auditables</b>.</p>
  </div>
  {footer(auto=False)}
 </div>
</div>"""


def slide_dato():
    return f"""
<div class="slide">
 <div class="hero-fallback"></div>
 <img class="hero" src="{ASSETS}/hero-molecula.png">
 <div class="scrim" style="background:linear-gradient(to top,rgba(15,13,12,.95) 0%,
   rgba(15,13,12,.7) 30%,rgba(15,13,12,.18) 55%,rgba(15,13,12,.4) 100%)"></div>{GRAIN}
 <div class="content">
  {masthead(2, 3)}
  <div style="margin-top:auto">
   <div class="bignum" style="font-size:300px">60+</div>
   <p class="body" style="font-size:40px;margin-top:22px;max-width:820px;color:var(--ink)">
     skills científicas listas: genómica, single-cell, proteómica,
     biología estructural y <b>quimioinformática</b>.</p>
   <p class="microlabel" style="margin-top:26px">CLAUDE SCIENCE · BETA · MACOS + LINUX</p>
  </div>
  {footer(auto=False)}
 </div>
</div>"""


def slide_cta():
    return f"""
<div class="slide">
 <div class="hero-fallback"></div>
 <img class="hero" src="{ASSETS}/hero-ciencia.png">
 <div class="scrim"></div>{GRAIN}
 <div class="content">
  {masthead(3, 3)}
  <div style="margin-top:auto">
   <h2 class="monu" style="font-size:104px">LA CIENCIA YA<br>TIENE <span class="ital">copiloto.</span></h2>
   <p class="body" style="margin-top:30px;max-width:820px">
     Beta en macOS y Linux para Pro, Max, Team y Enterprise.
     ¿Lo quieres ver en acción?</p>
   <div style="margin-top:34px"><span class="chip">COMENTA "CIENCIA"</span></div>
  </div>
  {footer(swipe=False, auto=False)}
 </div>
</div>"""


SLIDES = [slide_portada, slide_dato, slide_cta]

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
