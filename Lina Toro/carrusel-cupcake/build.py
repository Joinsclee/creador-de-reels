#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# CARRUSEL · SAVIAS — "Esto no es un cupcake" (palabra: CUPCAKE) · estilo editorial cálido
# Copy: savias-distribucion-jabon-cupcake-2026-07-07 (sección 4). Imágenes: imagegen/Codex.
import sys, pathlib, subprocess, os
BASE = pathlib.Path(__file__).parent
for d in ("render","slides"): (BASE/d).mkdir(exist_ok=True)

CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500;1,600&family=Cormorant+SC:wght@500;600;700&family=Lora:ital,wght@0,400;0,500;0,600;1,400;1,500&display=swap');
:root{
  --gold:#B8943E; --ink:#1F1F1B; --ink-soft:#4A4A45; --paper:#F5EFE6; --paper-deep:#EDE4D3;
  --dark:#2A2823; --sage:#9CAF88; --sage-deep:#7B8F6A; --line:#D4CBB8;
  --serif:'Cormorant Garamond',Georgia,serif; --sc:'Cormorant SC',Georgia,serif; --body:'Lora',Georgia,serif; --pad:96px;
}
*{margin:0;box-sizing:border-box;-webkit-font-smoothing:antialiased}
html,body{background:#111}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:var(--paper);color:var(--ink);font-family:var(--body)}
.slide--deep{background:var(--paper-deep)}
.slide--photo{background:var(--dark);color:var(--paper)}
.hero{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:1;filter:saturate(1.02) contrast(1.02)}
.hero-fallback{position:absolute;inset:0;z-index:0;background:radial-gradient(120% 90% at 60% 30%,#3a352e 0%,var(--dark) 72%)}
.scrim-b{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(0deg,rgba(24,20,16,.95),rgba(24,20,16,.62) 40%,rgba(24,20,16,.20) 62%,transparent 80%)}
.scrim-t{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(180deg,rgba(24,20,16,.95),rgba(24,20,16,.74) 42%,rgba(24,20,16,.36) 60%,transparent 82%)}
.scrim-l{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(90deg,rgba(24,20,16,.96),rgba(24,20,16,.68) 44%,rgba(24,20,16,.22) 66%,transparent 84%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none;mix-blend-mode:multiply;opacity:.30;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")}
.content{position:relative;z-index:4;height:100%;padding:0 var(--pad);display:flex;flex-direction:column}
.masthead{position:absolute;top:64px;left:var(--pad);right:var(--pad);z-index:5;display:flex;justify-content:space-between;align-items:center;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:var(--sage-deep)}
.slide--photo .masthead{color:var(--paper)} .masthead .c{position:absolute;left:50%;transform:translateX(-50%)}
.eyebrow{display:flex;align-items:center;gap:26px;font-family:var(--sc);font-weight:600;font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:var(--sage-deep)}
.slide--photo .eyebrow{color:#d8c9a0} .eyebrow::after{content:"";flex:1;height:1.5px;background:var(--gold);opacity:.75}
.s-xl{font-family:var(--serif);font-weight:500;font-size:180px;line-height:.92;letter-spacing:-.01em}
.s-lg{font-family:var(--serif);font-weight:500;font-size:124px;line-height:.98}
.s-md{font-family:var(--serif);font-weight:500;font-size:92px;line-height:1.02}
.serif-i{font-style:italic} .gold{color:var(--gold)}
.body{font-family:var(--body);font-weight:400;font-size:37px;line-height:1.44;max-width:82%;color:var(--ink-soft);margin-top:24px}
.slide--photo .body{color:#efe6d4;max-width:80%} .body b{font-weight:600;color:var(--ink)} .slide--photo .body b{color:#fff}
/* legibilidad sobre foto: sombra + dorado luminoso */
.slide--photo .s-xl,.slide--photo .s-lg,.slide--photo .s-md,.slide--photo .body,.slide--photo .eyebrow{text-shadow:0 2px 28px rgba(16,12,8,.72),0 1px 3px rgba(16,12,8,.5)}
.slide--photo .gold{color:#F1DA9C}
.content.right{align-items:flex-end;text-align:right} .content.right .eyebrow{flex-direction:row-reverse}
.content.right .eyebrow::after{background:linear-gradient(to left,var(--gold),transparent)} .content.right .body{max-width:68%;margin-left:auto}
.leaf{display:inline-block;width:120px;height:2px;background:var(--gold);position:relative;margin:28px 0}
.leaf::after{content:"\2767";position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);color:var(--sage-deep);background:var(--paper);padding:0 14px;font-size:34px}
.slide--deep .leaf::after{background:var(--paper-deep)}
.hand{position:relative;display:inline-block}
.hand::after{content:"";position:absolute;left:-1%;right:-3%;bottom:.03em;height:.10em;background:var(--gold);opacity:.85;-webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='18'><path d='M2 11 Q80 3 150 8 T298 6' stroke='black' stroke-width='7' fill='none' stroke-linecap='round'/></svg>") center/100% 100% no-repeat}
.quote{font-family:var(--serif);font-style:italic;font-weight:500;font-size:78px;line-height:1.12;color:var(--ink)}
.attr{font-family:var(--sc);font-weight:600;font-size:28px;letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-top:30px}
.pagenum{position:absolute;bottom:60px;left:var(--pad);z-index:5;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.2em;color:var(--ink-soft)}
.slide--photo .pagenum{color:var(--paper)}
.c-over{font-family:var(--sc);font-weight:600;font-size:30px;letter-spacing:.24em;text-transform:uppercase;color:var(--sage-deep);margin-top:8px}
.c-word{font-family:var(--serif);font-weight:600;font-size:186px;line-height:.9;letter-spacing:-.01em;color:var(--gold);margin-top:2px}
.commentbox{display:inline-flex;align-items:center;gap:16px;background:#fff;border:1.5px solid var(--line);border-radius:60px;padding:20px 32px;margin-top:26px}
.commentbox .dot{width:44px;height:44px;border-radius:50%;background:var(--sage)} .commentbox .txt{font-family:var(--body);font-size:30px;color:var(--ink-soft)}
.commentbox .cur{width:3px;height:32px;background:var(--gold)}
"""
def doc(inner): return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'
def mast(c="LINA TORO", r="JABONERÍA"): return f'<header class="masthead"><span>SAVIAS</span><span class="c">{c}</span><span>{r}</span></header>'
def hero(img, scrim): return f'<div class="hero-fallback"></div><img class="hero" src="../assets/{img}"><div class="{scrim}"></div><div class="grain"></div>'
N=9
S=[]

# S1 · HOOK (foto real — placeholder IA por ahora)
S.append(('photo', hero("hero-01.png","scrim-b") + mast() +
  '<div class="content" style="justify-content:flex-end;padding-bottom:150px">'
  '<div class="s-lg">Esto no es</div><div class="s-xl serif-i gold">un cupcake.</div></div>'))

# S2 · SEGUNDO HOOK (crema)
S.append(('deep', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:60px">'
  '<div class="eyebrow" style="max-width:52%;margin-bottom:34px">EN CÁMARA</div>'
  '<div class="s-lg">Y casi me lo llevo</div>'
  '<div class="s-xl" style="margin-top:4px">a la <span class="hand">boca.</span></div>'
  '<p class="body" style="margin-top:30px">Grabando el video, por un segundo olvidé que no era comida.</p></div>'))

# S3 · REVELACIÓN (foto glicerina)
S.append(('photo', hero("hero-03.png","scrim-t") + mast() +
  '<div class="content" style="justify-content:flex-start;padding-top:210px">'
  '<div class="eyebrow" style="max-width:48%;margin-bottom:30px">LA VERDAD</div>'
  '<div class="s-lg">Es jabón.</div>'
  '<div class="s-lg serif-i gold" style="margin-top:2px">100% glicerina.</div></div>'))

# S4 · MICRO-TENSIÓN (crema, pregunta)
S.append(('paper', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:80px">'
  '<div class="leaf"></div>'
  '<div class="s-lg">¿Cómo se logra</div>'
  '<div class="s-lg">que parezca</div>'
  '<div class="s-xl serif-i gold" style="margin-top:4px">de pastelería?</div>'
  '<div style="height:16%"></div></div>'))

# S5 · VALOR (foto mica/frutas)
S.append(('photo', hero("hero-05.png","scrim-l") + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="eyebrow" style="max-width:46%">EL SECRETO</div>'
  '<div class="s-md" style="margin-top:26px">Mica bien dispersada para las frutas.</div>'
  '<p class="body" style="max-width:64%">Y <b>cacao</b> para ese color de pastelito en la base.</p></div>'))

# S6 · BENEFICIO (foto cacao+avena)
S.append(('photo', hero("hero-06.png","scrim-l") + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="eyebrow" style="max-width:46%">NO SOLO BONITO</div>'
  '<div class="s-md" style="margin-top:26px;max-width:58%">El cacao no es<br><span class="serif-i gold">solo color.</span></div>'
  '<p class="body" style="max-width:58%">Nutre la piel. Y la avena calma la irritación.</p></div>'))

# S7 · NEGOCIO (foto mesa de eventos)
S.append(('photo', hero("hero-07.png","scrim-t") + mast() +
  '<div class="content" style="justify-content:flex-start;padding-top:210px">'
  '<div class="eyebrow" style="max-width:48%;margin-bottom:30px">MÁS QUE UN JABÓN</div>'
  '<div class="s-md">Esto no se queda en bonito.</div>'
  '<p class="body">Se <span style="color:var(--gold);font-weight:600">vende solo</span> en una mesa de recordatorios de evento.</p></div>'))

# S8 · AUTORIDAD (crema, cita)
S.append(('deep', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:70px">'
  '<div class="eyebrow" style="max-width:46%;margin-bottom:36px">COMUNIDAD SAVIAS</div>'
  '<div class="quote">No solo te enseño el paso bonito.<br>Te enseño la <span class="gold">lógica</span> detrás.</div>'
  '<div class="attr">— Lina · años enseñándolo</div></div>'))

# S9 · CTA comenta CUPCAKE (crema)
S.append(('paper', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="eyebrow" style="max-width:56%">EL VIDEO COMPLETO</div>'
  '<div class="s-md" style="margin-top:22px">¿Quieres las <span class="serif-i gold">cantidades exactas?</span></div>'
  '<div class="c-over">Comenta la palabra</div><div class="c-word">CUPCAKE</div>'
  '<div class="commentbox"><span class="dot"></span><span class="txt">CUPCAKE</span><span class="cur"></span></div>'
  '<p class="body" style="max-width:82%;margin-top:26px">y te mando el video completo, paso a paso, con todo lo que necesitas.</p></div>'))

for i,(kind,inner) in enumerate(S,1):
    cls = "slide" + ({"photo":" slide--photo","deep":" slide--deep","paper":""}[kind])
    pg = f'<div class="pagenum">{i:02d} — {N:02d}</div>'
    (BASE/"render"/f"slide-{i}.html").write_text(doc(f'<section class="{cls}">{inner}{pg}</section>'),encoding="utf-8")
(BASE/"carrusel-preview.html").write_text(doc("".join(
    f'<div style="margin:0 auto 24px;width:1080px"><section class="slide{ {"photo":" slide--photo","deep":" slide--deep","paper":""}[k] }">{v}</section></div>' for k,v in S)),encoding="utf-8")
print(f"OK — {len(S)} slides")
if "--render" in sys.argv:
    chrome=os.environ.get("CHROME","/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    for i in range(1,len(S)+1):
        subprocess.run([chrome,"--headless=new","--disable-gpu","--hide-scrollbars","--no-sandbox","--allow-file-access-from-files",
            "--force-device-scale-factor=2","--window-size=1080,1350","--virtual-time-budget=16000",
            f"--screenshot={BASE}/slides/slide-{i:02d}.png",f"file://{BASE}/render/slide-{i}.html"],check=False)
    print("render 2x -> slides/")
