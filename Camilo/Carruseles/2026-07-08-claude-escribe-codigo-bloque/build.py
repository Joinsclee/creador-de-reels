#!/usr/bin/env python3
"""Variante V5 — BLOQUE: neo-brutalismo coral. Sombras sólidas sin blur, stickers,
hot takes legibles en thumbnail. Tokens de marca Camilo. Uso: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent

FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;
  font-family:'Archivo',sans-serif;padding:96px;display:flex;flex-direction:column;
  --ink:#151312;--crema:#F2EDE3;--acc:#E9683C}
.coral{background:var(--acc);color:var(--ink)}
.crema-bg{background:var(--crema);color:var(--ink)}
.monu{font-family:'Archivo Black';line-height:.95;letter-spacing:-.02em;
  text-transform:uppercase;color:var(--ink)}
.sticker{display:inline-block;font-family:'JetBrains Mono';font-weight:700;font-size:30px;
  letter-spacing:.18em;text-transform:uppercase;background:var(--crema);color:var(--ink);
  border:4px solid var(--ink);box-shadow:8px 8px 0 var(--ink);padding:16px 34px;
  transform:rotate(-3deg)}
.outline-num{position:absolute;top:60px;right:70px;font-family:'Archivo Black';
  font-size:200px;line-height:1;-webkit-text-stroke:3px var(--ink);color:transparent;opacity:.85}
.daga{font-family:'Fraunces',serif;font-style:italic;font-weight:600;font-size:40px;
  color:var(--ink)}
.mono{font-family:'JetBrains Mono';font-weight:500;font-size:26px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--ink)}
.card{background:var(--crema);border:4px solid var(--ink);border-radius:12px;
  box-shadow:8px 8px 0 var(--ink);padding:44px 48px}
.card .tag{font-family:'JetBrains Mono';font-weight:700;font-size:26px;
  letter-spacing:.16em;text-transform:uppercase}
.card p{font-size:36px;line-height:1.35;margin-top:16px}
.card p b{font-weight:700}
.footer{display:flex;justify-content:space-between;align-items:baseline;margin-top:auto}
"""


def slide_portada():
    return """
<div class="slide coral">
 <span class="outline-num">01</span>
 <div><span class="sticker">HOT TAKE</span></div>
 <h1 class="monu" style="font-size:132px;margin-top:80px">SIGUES<br>ESCRIBIENDO<br>CÓDIGO<br>A&nbsp;MANO.</h1>
 <p class="daga" style="margin-top:52px;max-width:840px">En Anthropic la mayoría del código —incluido
   Claude Code— ya lo escribe Claude.</p>
 <div class="footer">
  <span class="mono">@camilo</span><span class="mono">JUL·2026</span><span class="mono" style="font-weight:700">DESLIZA →</span>
 </div>
</div>"""


def slide_interior():
    return """
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">02</span>
 <h2 class="monu" style="font-size:100px;max-width:820px;margin-top:150px">DEJA DE<br>TECLEAR<br>CADA LÍNEA.</h2>
 <div class="card" style="margin-top:64px;background:#F2EDE3">
  <span class="tag" style="color:#B3402E">✕ ANTES</span>
  <p>Escribes cada línea a mano. Copias, pegas, depuras. <b>Tú eres el proceso.</b></p>
 </div>
 <div class="card" style="margin-top:36px;background:var(--acc)">
  <span class="tag">✓ AHORA</span>
  <p>Describes el objetivo y Claude escribe la mayoría del código. <b>Como en la propia Anthropic.</b></p>
 </div>
 <div class="footer">
  <span class="mono">@camilo</span><span class="mono">JUL·2026</span><span class="mono" style="font-weight:700">DESLIZA →</span>
 </div>
</div>"""


def slide_cta():
    return """
<div class="slide coral">
 <span class="outline-num">03</span>
 <div><span class="sticker">TU TURNO</span></div>
 <h1 class="monu" style="font-size:120px;margin-top:80px">EMPIEZA A<br>CONSTRUIR<br>CON CLAUDE.</h1>
 <p class="daga" style="margin-top:48px;max-width:840px">Comenta esta palabra y te envío mi setup
   para escribir con IA:</p>
 <div style="margin-top:40px">
  <span class="sticker" style="font-size:56px;background:var(--ink);color:var(--crema);letter-spacing:.14em;transform:rotate(-2deg);padding:22px 46px">CÓDIGO</span>
 </div>
 <div class="footer">
  <span class="mono">@camilo</span><span class="mono">JUL·2026</span><span class="mono" style="font-weight:700">COMENTA ↓</span>
 </div>
</div>"""


SLIDES = [slide_portada, slide_interior, slide_cta]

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
