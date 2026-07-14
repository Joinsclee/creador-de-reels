#!/usr/bin/env python3
"""Generador de slides Camilo (IA · Agentes · Claude · Automatizaciones).

Uso: python3 build-camilo.py [carpeta_salida]
Escribe render/slide-N.html (uno por slide) + carrusel-preview.html.
Render a PNG: loop de Chrome headless (ver carrusel-premium/references/06-produccion-y-render.md).

Para un carrusel nuevo: copiar este script a la carpeta del carrusel y reemplazar SLIDES
usando las recetas de references/02-recetas-slides.md. Los tokens NO se tocan: son la marca.
"""
import sys
from pathlib import Path

# ---------------------------------------------------------------- tokens + CSS base
FONTS = ("https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;700"
         "&family=Fraunces:ital,opsz,wght@1,9..144,600&family=JetBrains+Mono:wght@500;700"
         "&family=Caveat:wght@600&display=swap")

CSS = """
@import url('__FONTS__');
*{margin:0;padding:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Archivo',sans-serif}

/* ---------- MODO SEÑAL (dark) ---------- */
.senal{background:#151312;color:#F4EFE7;
  --bg:#151312;--raise:#1F1B18;--ink:#F4EFE7;--dim:#A79D90;--acc:#E9683C;
  --glow:rgba(233,104,60,.45);--line:rgba(244,239,231,.14)}
.senal .grid-tech{position:absolute;inset:0;z-index:0;background-image:
  linear-gradient(rgba(244,239,231,.045) 1px,transparent 1px),
  linear-gradient(90deg,rgba(244,239,231,.045) 1px,transparent 1px);background-size:90px 90px}
.senal .vignette{position:absolute;inset:0;z-index:2;
  background:radial-gradient(ellipse at center,transparent 52%,rgba(0,0,0,.38) 100%)}
.cross{position:absolute;z-index:5;font-family:'JetBrains Mono';font-size:26px;
  color:var(--line);line-height:1}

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
.ring-wrap{position:relative;display:flex;flex-direction:column;align-items:center;gap:26px}
.ring-num{position:absolute;top:0;left:0;width:100%;text-align:center;
  font-family:'Archivo Black';color:var(--ink)}
.bignum{font-family:'Archivo Black';color:var(--acc);line-height:.9;letter-spacing:-.02em;
  text-shadow:0 0 110px var(--glow)}
.tape{position:absolute;width:170px;height:46px;background:rgba(216,205,184,.82);
  box-shadow:0 2px 8px rgba(0,0,0,.10);z-index:6}
"""

GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n">
<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2"/>
<feColorMatrix type="saturate" values="0"/></filter>
<rect width="100%" height="100%" filter="url(#n)" opacity="{op}"/></svg>"""


def crosses():
    pos = [("64px", "64px"), ("64px", None), (None, "64px"), (None, None)]
    out = []
    for top, left in pos:
        style = (f"top:{top};" if top else "bottom:64px;") + (f"left:{left}" if left else "right:64px")
        out.append(f'<span class="cross" style="{style}">+</span>')
    return "".join(out)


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


def ring(value, label, size=320, num=88):
    r, sw = size // 2 - 25, 13
    circ = 2 * 3.14159 * r
    dash = circ * 0.72
    return f"""
<div class="ring-wrap">
 <div style="position:relative;width:{size}px;height:{size}px">
  <svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" style="transform:rotate(-90deg)">
   <circle cx="{size//2}" cy="{size//2}" r="{r}" fill="none" stroke="var(--line)" stroke-width="{sw}"/>
   <circle cx="{size//2}" cy="{size//2}" r="{r}" fill="none" stroke="var(--acc)" stroke-width="{sw}"
     stroke-linecap="round" stroke-dasharray="{dash:.0f} {circ:.0f}"
     style="filter:drop-shadow(0 0 26px var(--glow))"/>
  </svg>
  <div class="ring-num" style="font-size:{num}px;top:50%;transform:translateY(-54%)">{value}</div>
 </div>
 <div class="microlabel" style="color:var(--ink)">{label}</div>
</div>"""


def hand_arrow(flip=False):
    sx = "scale(-1,1) translate(-120,0)" if flip else ""
    return (f'<svg width="120" height="90" viewBox="0 0 120 90"><g transform="{sx}">'
            f'<path d="M8 10 C 30 60, 70 78, 106 66" fill="none" stroke="var(--acc)" '
            f'stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M92 76 L 108 65 L 90 56" fill="none" stroke="var(--acc)" '
            f'stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')


# ---------------------------------------------------------------- slides de ejemplo
def slide_senal_portada():
    return f"""
<div class="slide senal">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN.format(op=".05")}{crosses()}
 <div class="content">
  {masthead(1, 8)}
  <div style="margin-top:52px"><span class="chip">[ NOTICIA ]</span></div>
  <h1 class="monu" style="font-size:110px;margin-top:36px">
    CLAUDE<br>APRENDIÓ A<br>TRABAJAR <span class="ital">solo.</span></h1>
  <p class="body" style="margin-top:34px;max-width:820px;font-size:34px">
    Los nuevos agentes ejecutan proyectos completos: <b>investigan, deciden y entregan</b>
    sin que estés ahí.</p>
  <div style="margin-top:46px;align-self:center">{ring("24/7", "TU AGENTE NO DUERME")}</div>
  {footer()}
 </div>
</div>"""


def slide_senal_terminal():
    lines = [
        '<span class="p">camilo@ia ~ %</span> agente-noticias --hoy',
        '<span class="c">▸ escaneando 14 fuentes de IA…</span>',
        '✓ 2 historias con impacto real',
        '✓ guion + diseño + render listos',
        '<span class="term-hl">→ carrusel publicado · 07:12 AM</span>',
    ]
    return f"""
<div class="slide senal">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN.format(op=".05")}{crosses()}
 <div class="content">
  {masthead(2, 8)}
  <div style="margin-top:84px;display:flex;gap:28px;align-items:baseline">
    <span style="font-family:'Archivo Black';font-size:64px;color:var(--acc)">02/</span>
    <h2 class="monu" style="font-size:76px">ESTO CORRE SOLO<br>CADA MAÑANA</h2>
  </div>
  <div style="margin-top:64px;position:relative">
    {term_window("camilo@ia — pipeline diario", lines)}
    <div style="position:absolute;right:30px;bottom:-104px;display:flex;align-items:center;gap:6px">
      {hand_arrow(flip=True)}
      <span class="hand">sin tocar una tecla</span>
    </div>
  </div>
  <p class="microlabel" style="margin-top:140px">PIPELINE REAL — AUTOMATIZADO CON CLAUDE</p>
  {footer()}
 </div>
</div>"""


def slide_papel_portada():
    lines = [
        '<span class="p">$</span> claude',
        '<span class="c">&gt; explícame este proyecto y qué mejorar</span>',
        '✓ Claude Code leyó tu código y respondió',
        '<span class="term-hl">→ tu agente ya trabaja en tu terminal</span>',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {masthead(1, 3)}
  <div class="rule" style="margin:22px 0 0"></div><div class="rule thin" style="margin:6px 0 0"></div>
  <div style="margin-top:60px"><span class="stamp">TUTORIAL</span></div>
  <h1 class="monu" style="font-size:100px;margin-top:34px;text-transform:none">
    Empieza con<br>Claude Code<br><span class="ital" style="font-size:118px">hoy</span></h1>
  <p class="body" style="margin-top:32px;max-width:800px;font-size:33px">
    Claude Code es el agente de programación en terminal de Anthropic. Pasó de
    <b>herramienta interna a producto insignia</b>. Arráncalo en 3 pasos.</p>
  <div style="margin-top:46px;position:relative">
    <div class="tape" style="top:-20px;left:-34px;transform:rotate(-42deg)"></div>
    <div class="tape" style="top:-20px;right:-34px;transform:rotate(42deg)"></div>
    {term_window("terminal — claude code", lines)}
  </div>
  <div style="display:flex;justify-content:flex-end;align-items:center;gap:10px;margin-top:10px">
    <span style="transform:rotate(-160deg) scaleX(-1);display:inline-block">{hand_arrow()}</span>
    <span class="hand">esto lo harás tú hoy</span>
  </div>
  <div style="margin-top:auto">
    <div class="rule" style="margin:0 0 14px"></div>
    {footer()}
  </div>
 </div>
</div>"""


def slide_papel_pasos():
    lines = [
        '<span class="c"># 1 · instala (una sola vez)</span>',
        '<span class="p">$</span> npm install -g @anthropic-ai/claude-code',
        '<span class="c"># 2 · abre en tu proyecto</span>',
        '<span class="p">$</span> cd mi-proyecto &amp;&amp; claude',
        '<span class="c"># 3 · tu primer prompt</span>',
        '<span class="term-hl">&gt; explícame este código y mejóralo</span>',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {masthead(2, 3)}
  <div class="rule" style="margin:22px 0 0"></div><div class="rule thin" style="margin:6px 0 0"></div>
  <div style="margin-top:58px;display:flex;gap:26px;align-items:baseline">
    <span style="font-family:'Archivo Black';font-size:58px;color:var(--ink)">02/</span>
    <h2 class="monu" style="font-size:72px;text-transform:none">Instala, Abre,<br>Primer <span class="ital" style="font-size:80px">prompt</span></h2>
  </div>
  <div style="margin-top:50px;position:relative">
    <div class="tape" style="top:-20px;left:-34px;transform:rotate(-42deg)"></div>
    <div class="tape" style="top:-20px;right:-34px;transform:rotate(42deg)"></div>
    {term_window("claude code — primeros pasos", lines)}
  </div>
  <p class="microlabel" style="margin-top:44px">TRES COMANDOS · Y YA ESTÁS DENTRO</p>
  <div style="margin-top:auto">
    <div class="rule" style="margin:0 0 14px"></div>
    {footer()}
  </div>
 </div>
</div>"""


def slide_papel_cta():
    lines = [
        '<span class="c"># escribe esto abajo:</span>',
        '<span class="term-hl">CODE</span>',
        '<span class="p">→</span> recibes la guía en tu DM',
    ]
    return f"""
<div class="slide papel">
 {GRAIN.format(op=".08")}
 <div class="content" style="padding-top:64px">
  {masthead(3, 3)}
  <div class="rule" style="margin:22px 0 0"></div><div class="rule thin" style="margin:6px 0 0"></div>
  <div style="margin-top:64px"><span class="stamp">TU TURNO</span></div>
  <p class="microlabel" style="margin-top:38px">PARA EMPEZAR HOY, COMENTA:</p>
  <h1 class="monu" style="font-size:220px;margin-top:4px;color:var(--acc);line-height:.9">CODE</h1>
  <p class="body" style="margin-top:24px;max-width:820px;font-size:33px">
    Escribe <b>CODE</b> en los comentarios y te envío la guía paso a paso para instalar
    Claude Code y lanzar tu primer agente en la terminal.</p>
  <div style="margin-top:38px;position:relative">
    <div class="tape" style="top:-20px;left:-34px;transform:rotate(-42deg)"></div>
    <div class="tape" style="top:-20px;right:-34px;transform:rotate(42deg)"></div>
    {term_window("manychat · auto-dm", lines)}
  </div>
  <div style="margin-top:auto">
    <div class="rule" style="margin:0 0 14px"></div>
    {footer(swipe=False)}
  </div>
 </div>
</div>"""


def slide_senal_dato():
    return f"""
<div class="slide senal">
 <div class="grid-tech"></div><div class="vignette"></div>{GRAIN.format(op=".05")}{crosses()}
 <div class="content">
  {masthead(3, 8)}
  <div style="flex:1;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center">
    <div class="bignum" style="font-size:330px">10h</div>
    <p class="body" style="font-size:44px;margin-top:36px;max-width:760px;color:var(--ink)">
      recuperas a la semana automatizando <b>solo 3 tareas</b> con agentes.</p>
    <p class="microlabel" style="margin-top:44px">CREADORES QUE YA USAN IA · 2026</p>
  </div>
  {footer()}
 </div>
</div>"""


# PAPEL only — carrusel tutorial "Empieza con Claude Code hoy" (3 slides)
SLIDES = [slide_papel_portada, slide_papel_pasos, slide_papel_cta]

# ---------------------------------------------------------------- build
def main():
    out = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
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
