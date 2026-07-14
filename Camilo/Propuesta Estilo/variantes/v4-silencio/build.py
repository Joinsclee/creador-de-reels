#!/usr/bin/env python3
"""Variante V4 — SILENCIO: minimalismo utilitario crema. Cero decoración, grilla estricta,
screenshot-friendly. Tokens de marca Camilo. Uso: python3 build.py"""
from pathlib import Path

HERE = Path(__file__).parent

FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;
  font-family:'Archivo',sans-serif;background:#F2EDE3;color:#211D19;
  --ink:#211D19;--dim:#8A857C;--acc:#C6552B;padding:110px;
  display:flex;flex-direction:column}
.divider{width:80px;border-top:3px solid var(--ink)}
.kicker{font-family:'JetBrains Mono';font-weight:500;font-size:28px;
  letter-spacing:.12em;text-transform:uppercase;color:var(--ink)}
.pagenum{position:absolute;top:110px;right:110px;font-family:'JetBrains Mono';
  font-weight:500;font-size:28px;letter-spacing:.08em;color:var(--dim)}
.monu{font-family:'Archivo Black';line-height:1.02;letter-spacing:-.03em;color:var(--ink)}
.monu .ital{font-family:'Fraunces',serif;font-style:italic;font-weight:600;color:var(--acc)}
.body{font-size:42px;line-height:1.35;font-weight:400;color:var(--ink)}
.body b{font-weight:700}
.handle{position:absolute;bottom:64px;left:0;width:100%;text-align:center;
  font-family:'JetBrains Mono';font-weight:500;font-size:26px;letter-spacing:.14em;
  color:var(--dim);text-transform:uppercase}
.term{background:#151312;border-radius:16px;overflow:hidden}
.term-bar{display:flex;align-items:center;gap:10px;padding:20px 26px;
  border-bottom:1px solid rgba(242,237,227,.12)}
.term-bar i{width:15px;height:15px;border-radius:50%;display:block}
.term-body{padding:36px 42px;font-family:'JetBrains Mono';font-weight:500;font-size:29px;
  line-height:1.75;color:#F2EDE3}
.term-body .var{color:#E9683C}
.pill{display:inline-block;font-family:'JetBrains Mono';font-weight:700;font-size:26px;
  letter-spacing:.14em;text-transform:uppercase;color:#F2EDE3;background:var(--acc);
  padding:14px 30px;border-radius:100px}
"""


def slide_portada():
    return """
<div class="slide">
 <span class="pagenum">01 / 08</span>
 <div class="divider"></div>
 <p class="kicker" style="margin-top:34px">AGENTES · 2026</p>
 <h1 class="monu" style="font-size:116px;margin-top:110px">CLAUDE<br>APRENDIÓ<br>A TRABAJAR<br><span class="ital">solo.</span></h1>
 <p class="body" style="margin-top:66px;max-width:760px;color:#5C564C">
   Los nuevos agentes ejecutan proyectos completos sin que estés ahí.</p>
 <div class="handle">@CAMILO</div>
</div>"""


def slide_interior():
    return """
<div class="slide">
 <span class="pagenum">02 / 08</span>
 <div class="divider"></div>
 <p class="kicker" style="margin-top:34px">PROMPT COPIABLE</p>
 <h2 class="monu" style="font-size:88px;margin-top:66px">Tu agente de<br>noticias, en<br>una línea.</h2>
 <div class="term" style="margin-top:70px">
  <div class="term-bar">
   <i style="background:#E9683C"></i><i style="background:#D9B96A"></i>
   <i style="background:#7BC98A"></i>
  </div>
  <div class="term-body">Investiga lo último sobre <span class="var">[TU TEMA]</span>
  cada mañana, elige las 2 noticias con más impacto para
  <span class="var">[TU AUDIENCIA]</span> y escríbeme un resumen accionable.</div>
 </div>
 <div style="margin-top:46px"><span class="pill">COPIA ESTE PROMPT ↑</span></div>
 <div class="handle">@CAMILO</div>
</div>"""


SLIDES = [slide_portada, slide_interior]

if __name__ == "__main__":
    render = HERE / "render"
    render.mkdir(exist_ok=True)
    css = CSS.replace("__FONTS__", FONTS)
    page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            '<body style="background:#000">{body}</body></html>')
    for i, fn in enumerate(SLIDES, 1):
        (render / f"slide-{i}.html").write_text(page.format(css=css, body=fn()))
    print(f"OK — {len(SLIDES)} slides en {render}")
