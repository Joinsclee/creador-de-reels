#!/usr/bin/env python3
"""Carrusel Camilo — MODO PAPEL (tutorial/guía).

Historia: la ola open-weight de 2026 (GLM-5.2 MIT, Qwen 3 Apache 2.0) permite correr
IA de frontera GRATIS y privada en tu propia máquina con Ollama. Guía en 3 pasos.

Uso: python3 build.py [carpeta_salida]
Tokens y furniture = marca Camilo (NO se tocan). Copiados del builder PAPEL validado.
"""
import sys
from pathlib import Path

ASSETS_DIR = Path(".")

# ---------------------------------------------------------------- tokens + CSS base
FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&family=Caveat:wght@600&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Archivo',sans-serif}

/* ---------- MODO PAPEL (editorial) ---------- */
.papel{background:linear-gradient(125deg,#F5F1E8 0%,#F2EDE3 55%,#EBE3D2 100%);color:#211D19;
  --bg:#F2EDE3;--raise:#EAE2D3;--ink:#211D19;--dim:#7A7164;--acc:#C6552B;
  --glow:rgba(198,85,43,.22);--line:rgba(33,29,25,.18)}
.rule{position:relative;z-index:4;margin:0 84px;border-top:2.5px solid var(--ink)}
.rule.thin{border-top-width:1px;margin-top:5px}

/* ---------- furniture común ---------- */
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
  border:1.5px solid var(--acc);padding:12px 26px;border-radius:6px}
.stamp{display:inline-block;font-family:'JetBrains Mono';font-weight:700;font-size:24px;
  letter-spacing:.24em;text-transform:uppercase;background:var(--ink);color:#F2EDE3;
  padding:12px 28px;transform:rotate(-1.6deg)}

/* ---------- tipografía ---------- */
.monu{font-family:'Archivo Black';line-height:.98;letter-spacing:-.015em;
  text-transform:uppercase;color:var(--ink)}
.monu .acc{color:var(--acc)}
.monu .ital{font-family:'Fraunces',serif;font-style:italic;font-weight:600;
  text-transform:none;color:var(--acc);letter-spacing:0}
.body{font-size:36px;line-height:1.42;color:var(--dim);font-weight:400}
.body b{color:var(--ink);font-weight:700}
.microlabel{font-family:'JetBrains Mono';font-weight:500;font-size:23px;
  letter-spacing:.18em;text-transform:uppercase;color:var(--dim)}
.hand{font-family:'Caveat';font-weight:600;font-size:46px;color:var(--acc);
  transform:rotate(-2deg)}

/* ---------- recursos de evidencia ---------- */
.term{background:#1F1B18;border:1px solid rgba(244,239,231,.14);border-radius:18px;
  box-shadow:0 34px 90px rgba(0,0,0,.45);overflow:hidden}
.term-bar{display:flex;align-items:center;gap:10px;padding:20px 26px;
  border-bottom:1px solid rgba(244,239,231,.1)}
.term-bar i{width:16px;height:16px;border-radius:50%;display:block}
.term-title{margin-left:14px;font-family:'JetBrains Mono';font-size:20px;color:#A79D90}
.term-body{padding:34px 40px;font-family:'JetBrains Mono';font-weight:500;font-size:27px;
  line-height:1.85;color:#E8E2D6}
.term-body .p{color:#7BC98A}
.term-body .c{color:#7A7164}
.term-hl{display:inline-block;border:2px solid #E9683C;border-radius:10px;
  padding:2px 16px;color:#E9683C;font-weight:700}
.bignum{font-family:'Archivo Black';color:var(--acc);line-height:.9;letter-spacing:-.02em;
  text-shadow:0 0 110px var(--glow)}
.tape{position:absolute;width:170px;height:46px;background:rgba(216,205,184,.82);
  box-shadow:0 2px 8px rgba(0,0,0,.10);z-index:6}

/* ---------- tabla comparación (PAPEL) ---------- */
.vrow{display:grid;grid-template-columns:1fr auto;align-items:center;gap:20px;
  padding:26px 4px;border-top:2px solid var(--line)}
.vrow .maq{font-family:'JetBrains Mono';font-weight:700;font-size:24px;letter-spacing:.06em;
  text-transform:uppercase;color:var(--dim)}
.vrow .mod{font-family:'Archivo Black';font-size:40px;color:var(--ink);
  text-transform:none;line-height:1.05;margin-top:4px}
.vrow .vram{font-family:'JetBrains Mono';font-weight:700;font-size:34px;color:var(--acc);
  white-space:nowrap}
/* ---------- cards local vs nube ---------- */
.duo{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.dcard{background:var(--raise);border:2px solid var(--ink);border-radius:14px;padding:34px 32px}
.dcard h3{font-family:'Archivo Black';font-size:34px;color:var(--acc);text-transform:none;
  margin-bottom:14px;line-height:1}
.dcard p{font-size:29px;line-height:1.4;color:var(--ink)}
/* ---------- mini-firma mascota ---------- */
.milo{position:absolute;z-index:6;filter:drop-shadow(0 22px 30px rgba(33,29,25,.35))}
"""

GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n">
<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2"/>
<feColorMatrix type="saturate" values="0"/></filter>
<rect width="100%" height="100%" filter="url(#n)" opacity="{op}"/></svg>"""


def masthead(page, total, brand="CAMILO — IA &amp; AGENTES", date="JUL 2026"):
    return (f'<div class="masthead"><span>{brand}</span><span>{date}</span>'
            f'<span>{page:02d}/{total:02d}</span></div>')


def footer(handle="@camilo", swipe=True):
    right = '<span class="go">DESLIZA →</span>' if swipe else ""
    justify = "" if swipe else 'style="justify-content:center"'
    return f'<div class="footer" {justify}><span>{handle}</span>{right}</div>'


def term_window(title, lines):
    body = "<br>".join(lines)
    return (f'<div class="term"><div class="term-bar">'
            f'<i style="background:#E9683C"></i><i style="background:#D9B96A"></i>'
            f'<i style="background:#7BC98A"></i><span class="term-title">{title}</span></div>'
            f'<div class="term-body">{body}</div></div>')


def hand_arrow(flip=False):
    sx = "scale(-1,1) translate(-120,0)" if flip else ""
    return (f'<svg width="120" height="90" viewBox="0 0 120 90"><g transform="{sx}">'
            f'<path d="M8 10 C 30 60, 70 78, 106 66" fill="none" stroke="var(--acc)" '
            f'stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M92 76 L 108 65 L 90 56" fill="none" stroke="var(--acc)" '
            f'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')


def head(page, total):
    return (f'{masthead(page, total)}'
            '<div class="rule" style="margin:22px 0 0"></div>'
            '<div class="rule thin" style="margin:6px 0 0"></div>')


def foot(swipe=True):
    return ('<div style="margin-top:auto">'
            '<div class="rule" style="margin:0 0 14px"></div>'
            f'{footer(swipe=swipe)}</div>')


TAPES = ('<div class="tape" style="top:-20px;left:-34px;transform:rotate(-42deg)"></div>'
         '<div class="tape" style="top:-20px;right:-34px;transform:rotate(42deg)"></div>')

TOTAL = 9

# ---------------------------------------------------------------- slides
def s01_portada():
    lines = [
        '<span class="p">$</span> ollama run qwen3',
        '<span class="c">&gt; resume esta reunión en 5 puntos</span>',
        '✓ respondió en tu equipo · sin internet',
        '<span class="term-hl">→ 0 tokens de API · $0 al mes</span>',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(1, TOTAL)}
  <div style="margin-top:56px"><span class="stamp">GUÍA</span></div>
  <h1 class="monu" style="font-size:96px;margin-top:32px;text-transform:none">
    IA de frontera,<br>gratis, dentro<br>de <span class="ital" style="font-size:112px">tu compu</span></h1>
  <p class="body" style="margin-top:30px;max-width:820px;font-size:32px">
    Sin cuota mensual. Sin mandar tus datos a la nube. En 2026 <b>ya se puede</b> —
    y es más fácil de lo que crees.</p>
  <div style="margin-top:40px;position:relative">
    {TAPES}
    {term_window("terminal — tu máquina", lines)}
  </div>
  <div style="display:flex;justify-content:flex-end;align-items:center;gap:10px;margin-top:10px">
    <span style="transform:rotate(-160deg) scaleX(-1);display:inline-block">{hand_arrow()}</span>
    <span class="hand">corre en tu equipo</span>
  </div>
  {foot()}
 </div>
</div>"""


def s02_hook2():
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(2, TOTAL)}
  <div style="margin-top:70px;display:flex;gap:26px;align-items:baseline">
    <span style="font-family:'Archivo Black';font-size:58px;color:var(--acc)">02/</span>
    <h2 class="monu" style="font-size:78px;text-transform:none">Todos pagan IA<br>cada mes. Pocos<br>saben <span class="ital" style="font-size:86px">esto</span></h2>
  </div>
  <p class="body" style="margin-top:44px;max-width:860px;font-size:37px">
    Existe una nueva ola de IA que <b>descargas una sola vez</b> y usas gratis para
    siempre — dentro de tu computadora, sin suscripción y sin enviar nada afuera.</p>
  <p class="microlabel" style="margin-top:54px">Y no es un juguete. Mira el dato de la siguiente →</p>
  {foot()}
 </div>
</div>"""


def s03_dato():
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(3, TOTAL)}
  <div style="margin-top:52px"><span class="chip">[ EL DATO ]</span></div>
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;margin-top:-30px">
    <div class="bignum" style="font-size:300px">62.1</div>
    <p class="microlabel" style="margin-top:6px;color:var(--ink)">GLM-5.2 · SWE-BENCH PRO</p>
    <p class="body" style="font-size:35px;margin-top:34px;max-width:820px;color:var(--ink)">
      <b>GLM-5.2</b> — de pesos abiertos y licencia MIT — es el <b>modelo abierto #1</b>
      del índice de Artificial Analysis. Ventana de <b>1M de tokens</b>. Y lo descargas hoy.</p>
  </div>
  {foot()}
 </div>
</div>"""


def s04_paso1():
    lines = [
        '<span class="c"># 1 · instala el motor (una sola vez)</span>',
        '<span class="c"># descárgalo en →</span> ollama.com',
        '<span class="p">$</span> ollama --version',
        '<span class="term-hl">✓ ollama listo en tu equipo</span>',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(4, TOTAL)}
  <div style="margin-top:56px"><span class="stamp">PASO 1</span></div>
  <h2 class="monu" style="font-size:86px;margin-top:30px;text-transform:none">
    Instala <span class="ital" style="font-size:96px">Ollama</span></h2>
  <p class="body" style="margin-top:26px;max-width:820px;font-size:32px">
    Es el motor gratuito y open source que corre modelos de IA en tu máquina.
    <b>Mac, Windows o Linux.</b></p>
  <div style="margin-top:44px;position:relative">
    {TAPES}
    {term_window("instalación — una vez", lines)}
  </div>
  <p class="microlabel" style="margin-top:44px">DESCARGAS, INSTALAS, Y YA TIENES EL MOTOR</p>
  {foot()}
 </div>
</div>"""


def vrow(maq, mod, vram):
    return (f'<div class="vrow"><div><div class="maq">{maq}</div>'
            f'<div class="mod">{mod}</div></div><div class="vram">{vram}</div></div>')


def s05_paso2():
    rows = (
        vrow("Laptop · 8 GB", "Qwen 3 8B / Phi-4", "~5 GB") +
        vrow("GPU 16 GB · RTX 4090", "Gemma 3 27B", "~15 GB") +
        vrow("GPU 24 GB", "Qwen 3 32B", "~19 GB")
    )
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(5, TOTAL)}
  <div style="margin-top:52px"><span class="stamp">PASO 2</span></div>
  <h2 class="monu" style="font-size:80px;margin-top:28px;text-transform:none">
    Elige según tu <span class="ital" style="font-size:88px">máquina</span></h2>
  <div style="margin-top:40px">{rows}<div style="border-top:2px solid var(--line)"></div></div>
  <p class="microlabel" style="margin-top:40px">REGLA: EL MODELO PESA ≈ LO QUE OCUPA EN MEMORIA</p>
  {foot()}
 </div>
</div>"""


def s06_paso3():
    lines = [
        '<span class="c"># elige tu modelo y corre:</span>',
        '<span class="p">$</span> ollama run gemma3',
        '<span class="c">&gt; escríbeme 5 hooks para mi próximo reel</span>',
        '✓ respondió en segundos · offline',
        '<span class="term-hl">→ tus datos nunca salen de tu equipo</span>',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(6, TOTAL)}
  <div style="margin-top:54px"><span class="stamp">PASO 3</span></div>
  <h2 class="monu" style="font-size:80px;margin-top:28px;text-transform:none">
    Córrelo con <span class="ital" style="font-size:88px">un comando</span></h2>
  <div style="margin-top:44px;position:relative">
    {TAPES}
    {term_window("terminal — modelo local", lines)}
  </div>
  <div style="display:flex;justify-content:flex-start;align-items:center;gap:10px;margin-top:12px">
    {hand_arrow()}
    <span class="hand">copia este comando</span>
  </div>
  {foot()}
 </div>
</div>"""


def s07_licencias():
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(7, TOTAL)}
  <div style="margin-top:56px"><span class="stamp">LO IMPORTANTE</span></div>
  <h2 class="monu" style="font-size:80px;margin-top:30px;text-transform:none">
    Y sí: <span class="ital" style="font-size:88px">para tu negocio</span></h2>
  <div style="margin-top:40px;display:flex;gap:18px">
    <span class="chip">APACHE 2.0 · QWEN</span>
    <span class="chip">MIT · GLM / PHI / DEEPSEEK</span>
  </div>
  <p class="body" style="margin-top:44px;max-width:860px;font-size:37px">
    Son <b>licencias permisivas</b>. Traducción: úsalo comercialmente, ajústalo a tu
    marca y véndelo encima — <b>sin pedir permiso ni pagar regalías.</b></p>
  <p class="microlabel" style="margin-top:52px">EL MODELO ES TUYO, NO ALQUILADO</p>
  {foot()}
 </div>
</div>"""


def s08_honestidad():
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {head(8, TOTAL)}
  <div style="margin-top:52px"><span class="stamp">SÉ HONESTO</span></div>
  <h2 class="monu" style="font-size:80px;margin-top:28px;text-transform:none">
    ¿Local o <span class="ital" style="font-size:88px">nube</span>?</h2>
  <div class="duo" style="margin-top:44px">
    <div class="dcard"><h3>Local gana</h3><p>Privacidad total, <b>costo cero por uso</b>
      y funciona sin internet.</p></div>
    <div class="dcard"><h3>La nube gana</h3><p>El <b>tope</b> de razonamiento más pesado
      y la velocidad bruta.</p></div>
  </div>
  <p class="body" style="margin-top:40px;max-width:860px;font-size:34px">
    No es religión. <b>Elige por tarea:</b> lo diario y sensible, local; lo más exigente,
    a la nube.</p>
  {foot()}
 </div>
</div>"""


def s09_cta():
    lines = [
        '<span class="c"># escribe esto abajo:</span>',
        '<span class="term-hl">LOCAL</span>',
        '<span class="p">→</span> recibes la guía en tu DM',
    ]
    milo = ASSETS_DIR / "milo-senala.png"
    milo_img = (f'<img class="milo" src="file://{milo}" '
                f'style="width:200px;bottom:150px;right:64px;transform:scaleX(-1)">'
                if milo.exists() else "")
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 {milo_img}
 <div class="content" style="padding-top:64px">
  {head(9, TOTAL)}
  <div style="margin-top:56px"><span class="stamp">TU TURNO</span></div>
  <p class="microlabel" style="margin-top:34px">PARA MONTARLO HOY, COMENTA:</p>
  <h1 class="monu" style="font-size:220px;margin-top:2px;color:var(--acc);line-height:.9">LOCAL</h1>
  <p class="body" style="margin-top:20px;max-width:720px;font-size:32px">
    Escribe <b>LOCAL</b> en los comentarios y te envío la guía: instalar Ollama, qué
    modelo elegir según tu RAM/GPU y los comandos exactos, paso a paso.</p>
  <div style="margin-top:34px;position:relative;max-width:640px">
    {TAPES}
    {term_window("manychat · auto-dm", lines)}
  </div>
  {foot(swipe=False)}
 </div>
</div>"""


SLIDES = [s01_portada, s02_hook2, s03_dato, s04_paso1, s05_paso2,
          s06_paso3, s07_licencias, s08_honestidad, s09_cta]


# ---------------------------------------------------------------- build
def main():
    global ASSETS_DIR
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    ASSETS_DIR = out / "assets"
    render = out / "render"
    render.mkdir(parents=True, exist_ok=True)
    css = CSS.replace("__FONTS__", FONTS)
    page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            '<body style="background:#000">{body}</body></html>')
    all_html = []
    for i, fn in enumerate(SLIDES, 1):
        html = fn()
        all_html.append(html)
        (render / f"slide-{i}.html").write_text(page.format(css=css, body=html))
    joined = '<div style="display:flex;flex-wrap:wrap;gap:24px">' + "".join(all_html) + "</div>"
    (out / "carrusel-preview.html").write_text(page.format(css=css, body=joined))
    print(f"OK — {len(SLIDES)} slides en {render}")


if __name__ == "__main__":
    main()
