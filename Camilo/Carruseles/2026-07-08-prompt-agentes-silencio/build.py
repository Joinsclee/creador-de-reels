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
 <span class="pagenum">01 / 03</span>
 <div class="divider"></div>
 <p class="kicker" style="margin-top:34px">AGENTES · 2026</p>
 <h1 class="monu" style="font-size:116px;margin-top:104px">LANZA 50<br>AGENTES EN<br><span class="ital">paralelo.</span></h1>
 <p class="body" style="margin-top:66px;max-width:780px;color:#5C564C">
   El gobierno de Alberta auditó 466M de líneas de código en 20 horas con ~50 agentes en paralelo. Lo que antes tomaba 6,5 años.</p>
 <div class="handle">@CAMILO · DESLIZA →</div>
</div>"""


def slide_interior():
    return """
<div class="slide">
 <span class="pagenum">02 / 03</span>
 <div class="divider"></div>
 <p class="kicker" style="margin-top:34px">PROMPT COPIABLE</p>
 <h2 class="monu" style="font-size:80px;margin-top:60px">Un escuadrón de<br>agentes, con tu<br>visto bueno.</h2>
 <div class="term" style="margin-top:64px">
  <div class="term-bar">
   <i style="background:#E9683C"></i><i style="background:#D9B96A"></i>
   <i style="background:#7BC98A"></i>
  </div>
  <div class="term-body">Divide <span class="var">[TU PROYECTO]</span> en tareas
  independientes y lanza <span class="var">[N]</span> agentes en paralelo, uno
  por tarea. Cada agente propone su parche pero NO lo aplica: junta todos los
  cambios y espera mi OK antes de ejecutar <span class="var">[CADA UNO]</span>.</div>
 </div>
 <div style="margin-top:44px"><span class="pill">COPIA ESTE PROMPT ↑</span></div>
 <div class="handle">@CAMILO · DESLIZA →</div>
</div>"""


def slide_cta():
    return """
<div class="slide">
 <span class="pagenum">03 / 03</span>
 <div class="divider"></div>
 <p class="kicker" style="margin-top:34px">TU TURNO</p>
 <h2 class="monu" style="font-size:98px;margin-top:96px">ORQUESTA<br>MUCHOS.<br>APRUEBA TÚ<br>CADA PASO.</h2>
 <p class="body" style="margin-top:60px;max-width:780px;color:#5C564C">
   El superpoder no es un agente perfecto: es lanzar muchos a la vez y quedarte con la última palabra.</p>
 <div style="margin-top:52px"><span class="pill">COMENTA “PARALELO” ↓</span></div>
 <div class="handle">@CAMILO</div>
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
