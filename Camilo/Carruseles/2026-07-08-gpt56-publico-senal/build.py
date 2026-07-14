#!/usr/bin/env python3
"""Builder SEÑAL data-driven: renderiza slides desde SLIDES (lista de dicts).
Reutilizable por el agente diario. Uso: python3 build.py <carpeta_salida>"""
import sys, json
from pathlib import Path

HERE = Path(__file__).parent
TOTAL = None  # se fija desde SLIDES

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
.cross{position:absolute;z-index:5;font-family:'JetBrains Mono';font-size:26px;color:var(--line)}
.content{position:absolute;inset:0;z-index:4;padding:84px;display:flex;flex-direction:column}
.masthead{display:flex;justify-content:space-between;align-items:baseline;
  font-family:'JetBrains Mono';font-weight:500;font-size:20px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--dim)}
.footer{display:flex;justify-content:space-between;align-items:baseline;margin-top:auto;
  font-family:'JetBrains Mono';font-weight:500;font-size:20px;letter-spacing:.14em;
  text-transform:uppercase;color:var(--dim)}
.footer .go{color:var(--acc);font-weight:700}
.chip{display:inline-block;font-family:'JetBrains Mono';font-weight:700;font-size:22px;
  letter-spacing:.2em;text-transform:uppercase;color:var(--acc);border:1.5px solid var(--acc);
  padding:12px 26px;border-radius:6px}
.monu{font-family:'Archivo Black';line-height:.98;letter-spacing:-.015em;
  text-transform:uppercase;color:var(--ink)}
.monu .ital{font-family:'Fraunces',serif;font-style:italic;font-weight:600;
  text-transform:none;color:var(--acc)}
.body{font-size:34px;line-height:1.42;color:var(--dim)}
.body b{color:var(--ink);font-weight:700}
.microlabel{font-family:'JetBrains Mono';font-weight:500;font-size:23px;
  letter-spacing:.18em;text-transform:uppercase;color:var(--dim)}
.bignum{font-family:'Archivo Black';color:var(--acc);line-height:.9;letter-spacing:-.02em;
  text-shadow:0 0 110px var(--glow)}
.term{background:#1F1B18;border:1px solid rgba(244,239,231,.14);border-radius:18px;
  box-shadow:0 34px 90px rgba(0,0,0,.45);overflow:hidden}
.term-bar{display:flex;align-items:center;gap:10px;padding:20px 26px;
  border-bottom:1px solid rgba(244,239,231,.1)}
.term-bar i{width:16px;height:16px;border-radius:50%;display:block}
.term-title{margin-left:14px;font-family:'JetBrains Mono';font-size:20px;color:#A79D90}
.term-body{padding:34px 40px;font-family:'JetBrains Mono';font-weight:500;font-size:26px;
  line-height:1.8;color:#E8E2D6}
.term-body .p{color:#7BC98A}.term-body .c{color:#7A7164}
.term-hl{display:inline-block;border:2px solid #E9683C;border-radius:10px;padding:2px 16px;
  color:#E9683C;font-weight:700}
.card{background:var(--raise);border:1px solid var(--line);border-radius:16px;padding:34px 38px}
.card .tag{font-family:'JetBrains Mono';font-weight:700;font-size:24px;letter-spacing:.14em;
  text-transform:uppercase}
.card p{font-size:32px;line-height:1.35;margin-top:12px;color:var(--ink)}
.item{display:flex;gap:20px;align-items:baseline;padding:22px 0;border-bottom:1px dashed var(--line)}
.item .k{font-family:'JetBrains Mono';font-weight:700;font-size:26px;color:var(--acc);
  white-space:nowrap;text-transform:uppercase;letter-spacing:.06em}
.item .t{font-size:32px;line-height:1.35;color:var(--ink)}
"""

GRAIN = """<svg class="grain" width="100%" height="100%"><filter id="n">
<feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2"/>
<feColorMatrix type="saturate" values="0"/></filter>
<rect width="100%" height="100%" filter="url(#n)" opacity="0.05"/></svg>"""


def crosses():
    out = []
    for top, left in [("64px","64px"),("64px",None),(None,"64px"),(None,None)]:
        s = (f"top:{top};" if top else "bottom:64px;") + (f"left:{left}" if left else "right:64px")
        out.append(f'<span class="cross" style="{s}">+</span>')
    return "".join(out)


def head(i):
    return (f'<div class="masthead"><span>CAMILO — IA &amp; AGENTES</span><span>JUL 2026</span>'
            f'<span>{i:02d}/{TOTAL:02d}</span></div>')


def foot(last=False):
    go = '' if last else '<span class="go">DESLIZA →</span>'
    return f'<div class="footer"><span>@camilo</span>{go}</div>'


def titular(lineas, ital):
    html = "<br>".join(lineas)
    if ital:
        html = html.replace(ital.upper(), f'<span class="ital">{ital.lower()}</span>')
    return html


def ring(val, label):
    size, r, sw = 300, 125, 13
    circ = 2*3.14159*r; dash = circ*0.72
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:22px">'
            f'<div style="position:relative;width:{size}px;height:{size}px">'
            f'<svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" style="transform:rotate(-90deg)">'
            f'<circle cx="{size//2}" cy="{size//2}" r="{r}" fill="none" stroke="var(--line)" stroke-width="{sw}"/>'
            f'<circle cx="{size//2}" cy="{size//2}" r="{r}" fill="none" stroke="var(--acc)" stroke-width="{sw}"'
            f' stroke-linecap="round" stroke-dasharray="{dash:.0f} {circ:.0f}"'
            f' style="filter:drop-shadow(0 0 26px var(--glow))"/></svg>'
            f'<div style="position:absolute;top:50%;left:0;width:100%;text-align:center;'
            f'transform:translateY(-54%);font-family:\'Archivo Black\';font-size:74px;color:var(--ink)">{val}</div></div>'
            f'<div class="microlabel" style="color:var(--ink)">{label}</div></div>')


def term(titulo, lineas):
    body = "<br>".join(f'<span class="term-hl">{l[2:].strip()}</span>' if l.startswith(">>") else l
                       for l in lineas)
    return (f'<div class="term"><div class="term-bar"><i style="background:#E9683C"></i>'
            f'<i style="background:#D9B96A"></i><i style="background:#7BC98A"></i>'
            f'<span class="term-title">{titulo}</span></div><div class="term-body">{body}</div></div>')


def wrap(inner):
    return (f'<div class="slide"><div class="grid-tech"></div><div class="vignette"></div>'
            f'{GRAIN}{crosses()}<div class="content">{inner}</div></div>')


def render(s, i):
    k = s["kind"]
    if k == "portada":
        r = ring(s.get("ring_valor",""), s.get("ring_label","")) if s.get("ring_valor") else ""
        return wrap(f'{head(i)}<div style="margin-top:46px"><span class="chip">{s.get("chip","[ NOTICIA ]")}</span></div>'
                    f'<h1 class="monu" style="font-size:104px;margin-top:34px">{titular(s["titular_lineas"], s.get("palabra_italic"))}</h1>'
                    f'<p class="body" style="margin-top:30px;max-width:840px">{s.get("cuerpo","")}</p>'
                    f'<div style="margin-top:40px;align-self:center">{r}</div>{foot()}')
    if k == "dato":
        return wrap(f'{head(i)}<div style="flex:1;display:flex;flex-direction:column;justify-content:center;'
                    f'align-items:center;text-align:center"><div class="bignum" style="font-size:300px">{s["bignum"]}</div>'
                    f'<p class="body" style="font-size:42px;margin-top:30px;max-width:800px;color:var(--ink)">{s.get("cuerpo","")}</p>'
                    f'<p class="microlabel" style="margin-top:40px">{s.get("microlabel","")}</p></div>{foot()}')
    if k == "terminal":
        return wrap(f'{head(i)}<h2 class="monu" style="font-size:72px;margin-top:80px">{titular(s["titular_lineas"], s.get("palabra_italic"))}</h2>'
                    f'<div style="margin-top:56px">{term(s.get("terminal_titulo","camilo@ia"), s.get("terminal_lineas",[]))}</div>'
                    f'<p class="microlabel" style="margin-top:44px">{s.get("microlabel","")}</p>{foot()}')
    if k == "significado":
        items = "".join(f'<div class="item"><span class="k">{it.split(":",1)[0]}</span>'
                        f'<span class="t">{it.split(":",1)[1].strip() if ":" in it else it}</span></div>'
                        for it in s.get("items",[]))
        return wrap(f'{head(i)}<h2 class="monu" style="font-size:72px;margin-top:80px">{titular(s["titular_lineas"], s.get("palabra_italic"))}</h2>'
                    f'<div style="margin-top:44px">{items}</div>{foot()}')
    if k == "comparacion":
        return wrap(f'{head(i)}<h2 class="monu" style="font-size:66px;margin-top:80px">{titular(s["titular_lineas"], s.get("palabra_italic"))}</h2>'
                    f'<div class="card" style="margin-top:52px"><span class="tag" style="color:var(--dim)">✕ ANTES</span><p>{s.get("antes","")}</p></div>'
                    f'<div class="card" style="margin-top:26px;border-color:var(--acc)"><span class="tag" style="color:var(--acc)">✓ AHORA</span><p>{s.get("ahora","")}</p></div>{foot()}')
    if k == "cita":
        return wrap(f'{head(i)}<div style="flex:1;display:flex;align-items:center">'
                    f'<h2 class="monu" style="font-size:88px">{titular(s["titular_lineas"], s.get("palabra_italic")) if s.get("titular_lineas") else s.get("cita","")}</h2></div>{foot()}')
    if k == "cta":
        return wrap(f'{head(i)}<div style="flex:1;display:flex;flex-direction:column;justify-content:center">'
                    f'<h2 class="monu" style="font-size:84px">{titular(s["titular_lineas"], s.get("palabra_italic"))}</h2>'
                    f'<p class="body" style="margin-top:30px;font-size:38px;max-width:800px">{s.get("instruccion","")}</p>'
                    f'<div style="margin-top:34px"><span class="chip" style="font-size:40px;padding:18px 40px">{s.get("keyword","")}</span></div>'
                    f'<p class="body" style="margin-top:30px;color:var(--dim)">{s.get("beneficio","")}</p></div>{foot(last=True)}')
    return wrap(head(i))


SLIDES = json.loads((HERE / "slides.json").read_text()) if (HERE / "slides.json").exists() else []

if __name__ == "__main__":
    TOTAL = len(SLIDES)
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE
    render_dir = out / "render"; render_dir.mkdir(parents=True, exist_ok=True)
    css = CSS.replace("__FONTS__", FONTS)
    page = ('<!DOCTYPE html><html><head><meta charset="utf-8"><style>{css}</style></head>'
            '<body style="background:#000">{body}</body></html>')
    for i, s in enumerate(SLIDES, 1):
        (render_dir / f"slide-{i}.html").write_text(page.format(css=css, body=render(s, i)))
    print(f"OK — {TOTAL} slides en {render_dir}")
