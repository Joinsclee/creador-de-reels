#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PLANTILLA DE MOTOR — carrusel-premium (estilo EDITORIAL, image-led).
Copia este archivo a la carpeta del carrusel, reemplaza los tokens del :root por los
de la MARCA (brand kit) y rellena los slides. Genera un HTML por slide + preview.
Render: ver references/06-produccion-y-render.md (Chrome headless retina 2x).

Uso:
  python3 build.py            # escribe render/slide-N.html + carrusel-preview.html
  python3 build.py --render   # además renderiza a slides/slide-0N.png (Chrome, macOS)
"""
import pathlib, sys, subprocess, os
BASE = pathlib.Path(__file__).parent
(BASE / "render").mkdir(exist_ok=True)
(BASE / "slides").mkdir(exist_ok=True)

# ───────────────────────────────────────────────────────────────────────
# CSS — reemplaza los tokens /* MARCA */ por los del brand kit del cliente.
# Fuentes: usa las de la marca. Para producción, embebe base64 (ver KB_06).
# ───────────────────────────────────────────────────────────────────────
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Cormorant+SC:wght@500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap');
:root{
  /* ——— MARCA (reemplazar) ——— */
  --accent:#B8943E;      /* acento ÚNICO (paleta.secundario del brand kit) */
  --ink:#1F1F1B;         /* tinta / texto oscuro (nunca #000) */
  --ink-soft:#4A4A45;
  --paper:#F5EFE6;       /* fondo claro (cream/hueso) */
  --paper-deep:#EDE4D3;
  --dark:#2A2823;        /* fondo oscuro (dark hero) */
  --accent-2:#9CAF88;    /* neutro/botánico sutil (NO segundo acento vivo) */
  /* ——— tipografía de MARCA ——— */
  --serif:'Cormorant Garamond',Georgia,serif;   /* display de carácter */
  --sc:'Cormorant SC',Georgia,serif;            /* small caps para furniture */
  --body:'Lora',Georgia,serif;                  /* cuerpo legible */
  --pad:96px;
}
*{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased}
html,body{background:#111}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--dark);color:var(--paper);font-family:var(--body)}
.slide--paper{background:var(--paper);color:var(--ink)}

/* hero (z-index: foto SIEMPRE por encima del fallback) */
.hero{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;filter:saturate(.94) contrast(1.03)}
.hero-fallback{position:absolute;inset:0;z-index:0;background:radial-gradient(120% 90% at 60% 30%,#3a372e 0%,var(--dark) 72%)}
/* scrims DIRECCIONALES: elige según dónde dejó el aire negativo la imagen */
.scrim-b{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(0deg,rgba(20,19,16,.90),rgba(20,19,16,.30) 46%,transparent 70%)}
.scrim-t{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(20,19,16,.86),rgba(20,19,16,.30) 44%,transparent 66%)}
.scrim-l{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(90deg,rgba(20,19,16,.90),rgba(20,19,16,.45) 46%,transparent 72%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none;mix-blend-mode:multiply;opacity:.32;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")}
.content{position:relative;z-index:4;height:100%;padding:0 var(--pad);display:flex;flex-direction:column}

.masthead{position:absolute;top:64px;left:var(--pad);right:var(--pad);z-index:5;display:flex;justify-content:space-between;align-items:center;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:var(--paper)}
.masthead.ink{color:var(--ink)} .masthead .c{position:absolute;left:50%;transform:translateX(-50%)}
.eyebrow{display:flex;align-items:center;gap:26px;font-family:var(--sc);font-weight:600;font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:var(--accent-2)}
.eyebrow.ink{color:var(--ink-soft)} .eyebrow::after{content:"";flex:1;height:1.5px;background:var(--accent);opacity:.75}
.serif-xl{font-family:var(--serif);font-weight:500;font-size:188px;line-height:.9;letter-spacing:-.01em}
.serif-lg{font-family:var(--serif);font-weight:500;font-size:130px;line-height:.95}
.serif-i{font-style:italic} .accent{color:var(--accent)}
.kicker{font-family:var(--serif);font-weight:500;font-size:58px;line-height:1.1;margin-top:22px}
.body{font-family:var(--body);font-weight:400;font-size:36px;line-height:1.44;max-width:82%}
.body b{font-weight:600}
.hand{position:relative;display:inline-block}
.hand::after{content:"";position:absolute;left:-1%;right:-3%;bottom:.02em;height:.10em;background:var(--accent);opacity:.9;-webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='18'><path d='M2 11 Q80 3 150 8 T298 6' stroke='black' stroke-width='7' fill='none' stroke-linecap='round'/></svg>") center/100% 100% no-repeat}
.pagenum{position:absolute;bottom:60px;left:var(--pad);z-index:5;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.2em;color:var(--paper)}
.pagenum.ink{color:var(--ink-soft)}
"""

def doc(inner):
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'

def mast(cls=""):
    return f'<header class="masthead {cls}"><span>MARCA</span><span class="c">HANDLE</span><span>ROL</span></header>'

# ───────────────────────────────────────────────────────────────────────
# SLIDES — 50-70% image-led (foto a sangre) + 1 breather. Regla de oro:
# coloca el texto DONDE la imagen dejó aire negativo, con el scrim de esa dirección:
#   aire arriba  -> scrim-t + justify-content:flex-start
#   aire abajo   -> scrim-b + justify-content:flex-end
#   aire izq.    -> scrim-l + justify-content:center (texto a la izquierda)
# ───────────────────────────────────────────────────────────────────────
slides = []

# PORTADA (image-led, aire abajo)
slides.append(f"""
<section class="slide">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-01.png">
  <div class="scrim-b"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:flex-end;padding-bottom:150px">
    <div class="eyebrow" style="margin-bottom:34px;max-width:66%">EYEBROW</div>
    <div class="serif-lg">Palabra</div>
    <div class="serif-xl"><span class="serif-i accent">clave.</span></div>
    <p class="kicker">Subhook en una frase.</p>
  </div>
  <div class="pagenum">01 — 05</div>
</section>""")

# INTERIOR image-led (aire arriba)
slides.append(f"""
<section class="slide">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-02.png">
  <div class="scrim-t"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:flex-start;padding-top:210px">
    <div class="eyebrow" style="max-width:60%;margin-bottom:30px">SECCIÓN</div>
    <div class="serif-lg">Titular<br><span class="serif-i">memorable.</span></div>
    <p class="body" style="margin-top:30px">Cuerpo corto con <b>énfasis por peso</b>, no por color.</p>
  </div>
  <div class="pagenum">02 — 05</div>
</section>""")

# INTERIOR image-led (aire izquierda)
slides.append(f"""
<section class="slide">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-03.png">
  <div class="scrim-l"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:center">
    <div class="eyebrow" style="max-width:58%">SECCIÓN</div>
    <div class="serif-lg" style="margin-top:36px">Uno.<br>Dos.<br><span class="accent">Tres.</span></div>
    <p class="body" style="margin-top:34px;max-width:62%">Cuerpo a la izquierda sobre el scrim.</p>
  </div>
  <div class="pagenum">03 — 05</div>
</section>""")

# BREATHER (papel, tipográfico — da ritmo)
slides.append(f"""
<section class="slide slide--paper">
  <div class="grain"></div>
  {mast("ink")}
  <div class="content" style="justify-content:center;padding-bottom:120px">
    <div class="serif-lg" style="color:var(--ink)">Frase corta</div>
    <div class="serif-xl serif-i accent" style="margin-top:6px">citable.</div>
    <div style="height:24%"></div>
  </div>
  <div class="pagenum ink">04 — 05</div>
</section>""")

# CTA (image-led atmosférico)
slides.append(f"""
<section class="slide">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-05.png">
  <div class="scrim-l"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:center">
    <p class="kicker" style="max-width:70%">¿Quieres el <span class="serif-i accent">recurso</span>?</p>
    <div style="font-family:var(--sc);letter-spacing:.24em;text-transform:uppercase;font-size:30px;margin-top:40px;opacity:.85">comenta</div>
    <div class="serif-xl accent" style="font-size:200px;line-height:.9;margin-top:6px">PALABRA</div>
    <p class="body" style="margin-top:18px">y te lo envío al DM.</p>
  </div>
  <div class="pagenum">05 — 05</div>
</section>""")

for i, s in enumerate(slides, 1):
    (BASE / "render" / f"slide-{i}.html").write_text(doc(s), encoding="utf-8")
(BASE / "carrusel-preview.html").write_text(
    doc("".join(f'<div style="margin:0 auto 24px;width:1080px">{s}</div>' for s in slides)), encoding="utf-8")
print(f"OK — {len(slides)} slides en render/ + carrusel-preview.html")

# Render opcional (Chrome headless, macOS). Ver KB_06 para otros SO.
if "--render" in sys.argv:
    chrome = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    for i in range(1, len(slides) + 1):
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
                        "--allow-file-access-from-files", "--force-device-scale-factor=2",
                        "--window-size=1080,1350", "--virtual-time-budget=16000",
                        f"--screenshot={BASE}/slides/slide-{i:02d}.png",
                        f"file://{BASE}/render/slide-{i}.html"], check=False)
    print("Render 2x -> slides/")
