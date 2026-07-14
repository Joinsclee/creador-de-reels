#!/usr/bin/env python3
"""BLOQUE — neo-brutalismo coral. Hot take: el modelo correcto, no el más caro.
Tokens de marca Camilo. Uso: python3 build.py <carpeta_salida>"""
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
  --ink:#151312;--crema:#F2EDE3;--acc:#E9683C;--dim:#B3402E}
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
.ck{display:flex;justify-content:space-between;align-items:baseline;gap:28px;
  padding:24px 0;border-bottom:2px solid var(--ink);font-family:'JetBrains Mono'}
.ck:last-child{border-bottom:none}
.ck .k{font-weight:700;font-size:27px;letter-spacing:.05em;text-transform:uppercase;white-space:nowrap}
.ck .v{font-weight:500;font-size:29px;text-align:right}
.ck .v b{color:var(--dim)}
.footer{display:flex;justify-content:space-between;align-items:baseline;margin-top:auto}
"""


def footer(last=False):
    go = '' if last else '<span class="mono" style="font-weight:700">DESLIZA →</span>'
    return f'<div class="footer"><span class="mono">@CAMILO</span>{go}</div>'


def s01():
    return f"""
<div class="slide coral">
 <span class="outline-num">01</span>
 <div><span class="sticker">HOT TAKE</span></div>
 <h1 class="monu" style="font-size:132px;margin-top:76px">EL MODELO<br>MÁS CARO<br>YA NO ES<br>EL MEJOR.</h1>
 <p class="daga" style="margin-top:48px;max-width:820px">El de $1 le ganó al de $2,50.
   Te lo pruebo en 6 slides.</p>
 {footer()}
</div>"""


def s02():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">02</span>
 <h2 class="monu" style="font-size:98px;margin-top:120px">PAGAR MÁS<br>NO ES PAGAR<br>MEJOR.</h2>
 <div class="card" style="margin-top:56px">
  <span class="tag" style="color:var(--dim)">EL MENÚ DE JULIO 2026</span>
  <p>Ya hay <b>13 modelos</b> públicos, desde <b>$0,44</b> hasta <b>$50</b> por millón de tokens.</p>
 </div>
 <p class="daga" style="margin-top:40px;max-width:820px">El precio se volvió un menú.
   Y casi nadie sabe pedir.</p>
 {footer()}
</div>"""


def s03():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">03</span>
 <h2 class="monu" style="font-size:92px;margin-top:120px">EL BARATO<br>LE GANÓ AL<br>DEL DOBLE.</h2>
 <div class="card" style="margin-top:52px">
  <span class="tag" style="color:var(--dim)">TERRA · $2,50 / 1M</span>
  <p>Gama media de OpenAI. Terminal-Bench 2.1: <b>82,5%</b>.</p>
 </div>
 <div class="card" style="margin-top:34px;background:var(--acc)">
  <span class="tag">LUNA · $1 / 1M</span>
  <p>La opción barata. Terminal-Bench 2.1: <b>84,3%</b>.</p>
 </div>
 <p class="daga" style="margin-top:38px">Mitad de precio. Mejor nota.</p>
 {footer()}
</div>"""


def s04():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">04</span>
 <h2 class="monu" style="font-size:96px;margin-top:110px">QUÉ USAR<br>PARA&nbsp;QUÉ.</h2>
 <div class="card" style="margin-top:50px;padding:24px 46px">
  <div class="ck"><span class="k">Volumen / barato</span><span class="v">Luna <b>$1</b> · Sonnet 5 <b>$2</b></span></div>
  <div class="ck"><span class="k">Día a día</span><span class="v">Sonnet 5 · Terra <b>$2,50</b></span></div>
  <div class="ck"><span class="k">Lo más difícil</span><span class="v">Sol <b>$5</b> · Sol Ultra</span></div>
  <div class="ck"><span class="k">Tiempo real</span><span class="v">Luna en Cerebras</span></div>
 </div>
 <p class="daga" style="margin-top:34px">Guárdalo: es tu tabla de decisión.</p>
 {footer()}
</div>"""


def s05():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">05</span>
 <h2 class="monu" style="font-size:100px;margin-top:120px">DEJA DE<br>PAGAR<br>DE MÁS.</h2>
 <div class="card" style="margin-top:52px">
  <span class="tag" style="color:var(--dim)">✕ ANTES</span>
  <p>Elegías “el más potente” y lo usabas para todo. Pagabas de más en cada llamada.</p>
 </div>
 <div class="card" style="margin-top:34px;background:var(--acc)">
  <span class="tag">✓ AHORA</span>
  <p>Enrutas cada tarea al modelo justo. <b>Mismo resultado, una fracción del costo.</b></p>
 </div>
 {footer()}
</div>"""


def s06():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">06</span>
 <h2 class="monu" style="font-size:104px;margin-top:120px">PAGAS 5×<br>MÁS POR 4,5<br>PUNTOS.</h2>
 <div class="card" style="margin-top:54px">
  <span class="tag" style="color:var(--dim)">SOL vs LUNA · TERMINAL-BENCH 2.1</span>
  <p>Sol cuesta <b>5×</b> más que Luna por salida ($30 vs $6 / 1M). ¿La diferencia en el
   benchmark? Solo <b>4,5 puntos</b> (88,8% vs 84,3%).</p>
 </div>
 <p class="daga" style="margin-top:38px;max-width:820px">¿Vale 5× de precio?
   Depende de tu tarea. Casi nunca.</p>
 {footer()}
</div>"""


def s07():
    return f"""
<div class="slide crema-bg">
 <span class="outline-num" style="opacity:.5">07</span>
 <div style="flex:1;display:flex;flex-direction:column;justify-content:center">
  <p class="daga" style="font-size:78px;line-height:1.16;max-width:880px">No necesitas
   el <span style="color:var(--acc)">mejor</span> modelo.<br>Necesitas el
   <span style="color:var(--acc)">correcto</span> para cada tarea.</p>
  <p class="mono" style="margin-top:44px">LA REGLA DE 2026 · ENRUTAR &gt; ESCALAR</p>
 </div>
 {footer()}
</div>"""


def s08():
    return f"""
<div class="slide coral">
 <span class="outline-num">08</span>
 <div><span class="sticker">TU TURNO</span></div>
 <h2 class="monu" style="font-size:120px;margin-top:72px">EL MAPA<br>COMPLETO,<br>GRATIS.</h2>
 <p class="daga" style="margin-top:44px;max-width:840px">Comenta <b>MODELOS</b> y te mando la
   tabla completa: qué modelo usar para cada tarea en 2026, con precios y para qué brilla cada uno.</p>
 <div style="margin-top:44px"><span class="sticker" style="transform:rotate(0deg);font-size:46px;padding:20px 46px">COMENTA: MODELOS</span></div>
 {footer(last=True)}
</div>"""


SLIDES = [s01, s02, s03, s04, s05, s06, s07, s08]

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
