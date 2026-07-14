#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PILOTO v2 — Carrusel Premium (estilo EDITORIAL, IMAGE-LED) con branding SAVIAS.
Demuestra el skill carrusel-premium con el énfasis en imágenes hero "wow":
la mayoría de slides liderados por foto a sangre + texto sobre scrim, con 1 breather.
"""
import pathlib
BASE = pathlib.Path(__file__).parent
(BASE / "render").mkdir(exist_ok=True)
(BASE / "slides").mkdir(exist_ok=True)

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Cormorant+SC:wght@500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap');
:root{
  --gold:#B8943E; --ink:#1F1F1B; --ink-soft:#4A4A45;
  --paper:#F5EFE6; --paper-deep:#EDE4D3; --dark:#2A2823;
  --sage:#9CAF88; --sage-deep:#7B8F6A; --line:#D4CBB8;
  --serif:'Cormorant Garamond',Georgia,serif; --sc:'Cormorant SC',Georgia,serif;
  --body:'Lora',Georgia,serif; --pad:96px;
}
*{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased}
html,body{background:#111}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--dark);color:var(--paper);font-family:var(--body)}
.slide--paper{background:var(--paper);color:var(--ink)}
.slide--deep{background:var(--paper-deep);color:var(--ink)}

.hero{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;filter:saturate(.94) contrast(1.03)}
.hero-fallback{position:absolute;inset:0;z-index:0;background:radial-gradient(120% 90% at 60% 30%,#3a372e 0%,var(--dark) 72%)}
/* scrims por dirección */
.scrim-b{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(0deg,rgba(20,19,16,.90),rgba(20,19,16,.30) 46%,rgba(20,19,16,.10) 70%,transparent)}
.scrim-t{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(20,19,16,.86),rgba(20,19,16,.30) 44%,transparent 66%)}
.scrim-l{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(90deg,rgba(20,19,16,.90),rgba(20,19,16,.45) 46%,transparent 72%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none;mix-blend-mode:multiply;opacity:.32;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")}
.content{position:relative;z-index:4;height:100%;padding:0 var(--pad);display:flex;flex-direction:column}

.masthead{position:absolute;top:64px;left:var(--pad);right:var(--pad);z-index:5;display:flex;justify-content:space-between;align-items:center;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:var(--paper)}
.masthead.ink{color:var(--ink)}
.masthead .c{position:absolute;left:50%;transform:translateX(-50%)}

.eyebrow{display:flex;align-items:center;gap:26px;font-family:var(--sc);font-weight:600;font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:var(--sage)}
.eyebrow.ink{color:var(--sage-deep)}
.eyebrow::after{content:"";flex:1;height:1.5px;background:var(--gold);opacity:.75}

.serif-xl{font-family:var(--serif);font-weight:500;font-size:188px;line-height:.9;letter-spacing:-.01em}
.serif-lg{font-family:var(--serif);font-weight:500;font-size:130px;line-height:.95;letter-spacing:-.005em}
.serif-i{font-style:italic}
.gold{color:var(--gold)}
.kicker{font-family:var(--serif);font-weight:500;font-size:58px;line-height:1.1;margin-top:22px}
.body{font-family:var(--body);font-weight:400;font-size:36px;line-height:1.44;max-width:82%}
.body.soft{color:var(--ink-soft)}
.body b{font-weight:600}
.on-photo .body b{color:var(--paper)}

.leaf{display:inline-block;width:120px;height:2px;background:var(--gold);position:relative;margin:30px 0}
.leaf::after{content:"\2767";position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:var(--sage-deep);background:var(--paper);padding:0 14px;font-size:34px}

.hand{position:relative;display:inline-block}
.hand::after{content:"";position:absolute;left:-1%;right:-3%;bottom:.02em;height:.10em;background:var(--gold);opacity:.9;-webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='18'><path d='M2 11 Q80 3 150 8 T298 6' stroke='black' stroke-width='7' fill='none' stroke-linecap='round'/></svg>") center/100% 100% no-repeat}

.pagenum{position:absolute;bottom:60px;left:var(--pad);z-index:5;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.2em;color:var(--paper)}
.pagenum.ink{color:var(--ink-soft)}

.commentbox{display:inline-flex;align-items:center;gap:16px;background:var(--paper);border:1.5px solid rgba(0,0,0,.08);border-radius:60px;padding:20px 30px;margin-top:34px}
.commentbox .dot{width:44px;height:44px;border-radius:50%;background:var(--sage)}
.commentbox .txt{font-family:var(--body);font-size:30px;color:var(--ink-soft)}
.lockup-cta{font-family:var(--sc);font-weight:600;font-size:30px;letter-spacing:.24em;text-transform:uppercase;color:var(--paper);opacity:.85}
"""

def doc(inner):
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'

def mast(cls=""):
    return f'<header class="masthead {cls}"><span>SAVIAS</span><span class="c">LINA&nbsp;TORO</span><span>JABONERÍA</span></header>'

slides = []

# 1 · PORTADA (image-led)
slides.append(f"""
<section class="slide on-photo">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-cover.png">
  <div class="scrim-b"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:flex-end;padding-bottom:150px">
    <div class="eyebrow" style="margin-bottom:34px;max-width:66%">MÉTODO EVA</div>
    <div class="serif-lg">Coleccionas</div>
    <div class="serif-xl"><span class="serif-i gold">recetas.</span></div>
    <p class="kicker">Pero tu jabón sigue sin salir.</p>
  </div>
  <div class="pagenum">01 — 05</div>
</section>""")

# 2 · SÍNTOMA (image-led, texto arriba — el aire negativo está arriba)
slides.append(f"""
<section class="slide on-photo">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-02.png">
  <div class="scrim-t"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:flex-start;padding-top:210px">
    <div class="eyebrow" style="max-width:60%;margin-bottom:30px">EL&nbsp;SÍNTOMA</div>
    <div class="serif-lg">La misma receta<br><span class="serif-i">te sale distinta.</span></div>
    <p class="body" style="margin-top:30px">Copiaste los <b>gramos</b>, pero no el <b>porqué</b>. Por eso el resultado nunca se repite.</p>
  </div>
  <div class="pagenum">02 — 05</div>
</section>""")

# 3 · MÉTODO EVA (image-led, texto a la izquierda)
slides.append(f"""
<section class="slide on-photo">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-03.png">
  <div class="scrim-l"></div><div class="grain"></div>
  {mast()}
  <div class="content" style="justify-content:center">
    <div class="eyebrow" style="max-width:58%">EL&nbsp;MÉTODO&nbsp;·&nbsp;EVA</div>
    <div class="serif-lg" style="margin-top:36px">Entiende.<br>Verifica.<br><span class="gold">Aplica.</span></div>
    <p class="body" style="margin-top:34px;max-width:62%">Primero el <b>criterio</b>, después la receta. Cuando entiendes el porqué, cualquier fórmula te obedece.</p>
  </div>
  <div class="pagenum">03 — 05</div>
</section>""")

# 4 · SÍNTESIS (breather papel — contraste de ritmo)
slides.append(f"""
<section class="slide slide--paper">
  <div class="grain"></div>
  {mast("ink")}
  <div class="content" style="justify-content:center;padding-bottom:120px">
    <div class="leaf"></div>
    <div class="serif-lg" style="color:var(--ink)">Una receta<br>se copia.</div>
    <div class="serif-xl" style="margin-top:12px;color:var(--ink)">El <span class="hand">criterio</span></div>
    <div class="serif-xl serif-i gold" style="margin-top:-4px">se construye.</div>
    <div style="height:24%"></div>
  </div>
  <div class="pagenum ink">04 — 05</div>
</section>""")

# 5 · CTA (image-led atmosférico)
slides.append(f"""
<section class="slide on-photo">
  <div class="hero-fallback"></div><img class="hero" src="../assets/hero-05.png">
  <div class="scrim-l"></div><div class="grain"></div>
  <header class="masthead"><span>SOY&nbsp;LINA</span><span></span><span class="serif-i" style="font-family:var(--serif);letter-spacing:0;text-transform:none;font-size:32px">Crea con criterio</span></header>
  <div class="content" style="justify-content:center">
    <p class="kicker" style="max-width:70%">¿Quieres la guía del método <span class="serif-i gold">EVA</span>?</p>
    <div class="lockup-cta" style="margin-top:40px">comenta</div>
    <div class="serif-xl gold" style="font-size:200px;line-height:.9;margin-top:6px">EVA</div>
    <p class="body" style="margin-top:18px">y te la envío al DM, paso a paso.</p>
    <div class="commentbox"><span class="dot"></span><span class="txt">EVA</span></div>
  </div>
  <div class="pagenum">05 — 05</div>
</section>""")

for i, s in enumerate(slides, 1):
    (BASE / "render" / f"slide-{i}.html").write_text(doc(s), encoding="utf-8")
(BASE / "carrusel-preview.html").write_text(
    doc("".join(f'<div style="margin:0 auto 24px;width:1080px">{s}</div>' for s in slides)), encoding="utf-8")
print(f"OK v2 — {len(slides)} slides (4 image-led + 1 breather)")
