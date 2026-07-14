#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# CARRUSEL · SAVIAS — "Acondicionador sólido" (palabra: ACONDICIONADOR) · estilo editorial cálido
# Copy: savias-distribucion-acondicionador-solido-2026-07-14 (sección 4). Imágenes: imagegen/Codex.
# Sistema: pipeline/templates/carrusel-sistema.md (doble hook image-led + contrato de zona de texto).
import sys, json, pathlib, subprocess, os, shutil

BASE = pathlib.Path(__file__).parent
FONTS = pathlib.Path("/Users/cristhian/Editar Videos/pipeline/tools/carousel_assets/fonts-embedded.css")
for d in ("render", "slides"):
    (BASE / d).mkdir(exist_ok=True)

# Fuentes embebidas (cero red). Fallback a Google Fonts si el archivo no está.
FONT_CSS = FONTS.read_text(encoding="utf-8") if FONTS.exists() else (
    "@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;"
    "1,400;1,500;1,600&family=Cormorant+SC:wght@500;600;700&family=Lora:ital,wght@0,400;0,500;0,600&display=swap');"
)

CSS = FONT_CSS + r"""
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
.scrim-r{position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(270deg,rgba(24,20,16,.96),rgba(24,20,16,.68) 44%,rgba(24,20,16,.22) 66%,transparent 84%)}
.grain{position:absolute;inset:0;z-index:3;pointer-events:none;mix-blend-mode:multiply;opacity:.30;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>")}
.content{position:relative;z-index:4;height:100%;padding:0 var(--pad);display:flex;flex-direction:column}
.masthead{position:absolute;top:64px;left:var(--pad);right:var(--pad);z-index:5;display:flex;justify-content:space-between;align-items:center;font-family:var(--sc);font-weight:600;font-size:22px;letter-spacing:.22em;text-transform:uppercase;color:var(--sage-deep)}
.slide--photo .masthead{color:var(--paper)} .masthead .c{position:absolute;left:50%;transform:translateX(-50%)}
.eyebrow{display:flex;align-items:center;gap:26px;font-family:var(--sc);font-weight:600;font-size:26px;letter-spacing:.3em;text-transform:uppercase;color:var(--sage-deep)}
.slide--photo .eyebrow{color:#d8c9a0} .eyebrow::after{content:"";flex:1;height:1.5px;background:var(--gold);opacity:.75}
.s-xl{font-family:var(--serif);font-weight:500;font-size:180px;line-height:.92;letter-spacing:-.01em}
.s-lg{font-family:var(--serif);font-weight:500;font-size:124px;line-height:.98}
.s-md{font-family:var(--serif);font-weight:500;font-size:92px;line-height:1.02}
.s-sm{font-family:var(--serif);font-weight:500;font-size:74px;line-height:1.08}
.serif-i{font-style:italic} .gold{color:var(--gold)}
.body{font-family:var(--body);font-weight:400;font-size:37px;line-height:1.44;max-width:82%;color:var(--ink-soft);margin-top:24px}
.slide--photo .body{color:#efe6d4;max-width:80%} .body b{font-weight:600;color:var(--ink)} .slide--photo .body b{color:#fff}
/* legibilidad sobre foto: sombra + dorado luminoso */
.slide--photo .s-xl,.slide--photo .s-lg,.slide--photo .s-md,.slide--photo .s-sm,.slide--photo .body,.slide--photo .eyebrow{text-shadow:0 2px 28px rgba(16,12,8,.72),0 1px 3px rgba(16,12,8,.5)}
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
.c-over{font-family:var(--sc);font-weight:600;font-size:30px;letter-spacing:.24em;text-transform:uppercase;color:var(--sage-deep);margin-top:38px}
/* palabra clave: 14 caracteres deben caber en 888px de ancho útil → nunca partir ni desbordar */
.c-word{font-family:var(--serif);font-weight:600;font-size:94px;line-height:.98;letter-spacing:-.012em;color:var(--gold);margin-top:6px;white-space:nowrap}
.commentbox{display:inline-flex;align-items:center;gap:16px;background:#fff;border:1.5px solid var(--line);border-radius:60px;padding:20px 32px;margin-top:26px}
.commentbox .dot{width:44px;height:44px;border-radius:50%;background:var(--sage)} .commentbox .txt{font-family:var(--body);font-size:30px;color:var(--ink-soft)}
.commentbox .cur{width:3px;height:32px;background:var(--gold)}
/* numeral de ingrediente (serie S4-S6) */
.num{font-family:var(--serif);font-weight:500;font-style:italic;font-size:56px;color:var(--gold);opacity:.9;margin-bottom:10px}
/* breather técnico (S7): cinta sage + palabra dominante (regla KB: nada de fondo saturado) */
.ribbon{position:absolute;left:0;top:0;bottom:0;width:12px;background:var(--sage);z-index:5}
"""


def doc(inner):
    return f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{inner}</body></html>'


def mast(c="LINA TORO", r="JABONERÍA"):
    return f'<header class="masthead"><span>SAVIAS</span><span class="c">{c}</span><span>{r}</span></header>'


def hero(img, scrim):
    return (f'<div class="hero-fallback"></div><img class="hero" src="../assets/{img}">'
            f'<div class="{scrim}"></div><div class="grain"></div>')


N = 10
S = []   # (kind, inner)
Z = {}   # zones.json — contrato de zona por hero, para el QC

# S1 · HOOK — foto (texto abajo)
# padding-bottom 215px: Instagram recorta ~180px abajo en el grid del feed; el hook debe sobrevivir ese corte.
S.append(('photo', hero("hero-01.png", "scrim-b") + mast() +
  # 112px (no 124): a 124px la línea 1 llega al filo del recorte lateral del grid (x≈960 de 1080).
  '<div class="content" style="justify-content:flex-end;padding-bottom:215px">'
  '<div class="s-lg" style="font-size:112px">Dejé de comprarle</div>'
  '<div class="s-lg" style="font-size:112px">acondicionador a</div>'
  '<div class="s-lg serif-i gold" style="font-size:112px;margin-top:6px">las marcas grandes.</div></div>'))
Z["hero-01.png"] = {"side": "bottom", "frac": 0.45}

# S2 · SEGUNDO HOOK (dato) — foto (texto arriba). Doble hook image-led.
S.append(('photo', hero("hero-02.png", "scrim-t") + mast() +
  '<div class="content" style="justify-content:flex-start;padding-top:210px">'
  '<div class="eyebrow" style="max-width:52%;margin-bottom:30px">EL RENDIMIENTO</div>'
  '<div class="s-md">Una sola barra<br>rinde como</div>'
  '<div class="s-lg serif-i gold" style="margin-top:8px">dos botellas.</div>'
  '<p class="body" style="max-width:74%">De acondicionador líquido. Sin una gota de agua.</p></div>'))
Z["hero-02.png"] = {"side": "top", "frac": 0.45}

# S3 · CONTEXTO — crema (respiro)
S.append(('paper', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:60px">'
  '<div class="leaf"></div>'
  '<div class="s-md">Y no es solo por rendimiento:</div>'
  '<div class="s-lg" style="margin-top:12px">cada botella que</div>'
  '<div class="s-lg">dejas de comprar</div>'
  '<div class="s-lg serif-i gold" style="margin-top:6px">es una menos<br>en la basura.</div></div>'))

# S4 · INGREDIENTE 01 — coco (texto izquierda)
S.append(('photo', hero("hero-04.png", "scrim-l") + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="num">01</div>'
  '<div class="eyebrow" style="max-width:46%">EL TRÍO DE ACEITES</div>'
  '<div class="s-md" style="margin-top:26px;max-width:56%">Aceite de <span class="serif-i gold">coco.</span></div>'
  '<p class="body" style="max-width:56%">Penetra la fibra capilar y la nutre desde adentro.</p></div>'))
Z["hero-04.png"] = {"side": "left", "frac": 0.55}

# S5 · INGREDIENTE 02 — cacao (texto derecha)
S.append(('photo', hero("hero-05.png", "scrim-r") + mast() +
  '<div class="content right" style="justify-content:center">'
  '<div class="num">02</div>'
  '<div class="eyebrow" style="max-width:46%">EL TRÍO DE ACEITES</div>'
  '<div class="s-md" style="margin-top:26px;max-width:60%">Manteca de <span class="serif-i gold">cacao.</span></div>'
  '<p class="body" style="max-width:62%">Le da flexibilidad al cabello y ayuda a que la barra se conserve sola, sin conservantes.</p></div>'))
Z["hero-05.png"] = {"side": "right", "frac": 0.55}

# S6 · INGREDIENTE 03 — ricino (texto izquierda)
S.append(('photo', hero("hero-06.png", "scrim-l") + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="num">03</div>'
  '<div class="eyebrow" style="max-width:46%">EL TRÍO DE ACEITES</div>'
  '<div class="s-md" style="margin-top:26px;max-width:58%">Aceite de <span class="serif-i gold">ricino.</span></div>'
  '<p class="body" style="max-width:58%">El que le da ese brillo final y cierra las puntas abiertas.</p></div>'))
Z["hero-06.png"] = {"side": "left", "frac": 0.55}

# S7 · LA PIEZA TÉCNICA (breather / idea central) — crema + cinta sage + palabra dominante
S.append(('deep', '<div class="ribbon"></div><div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:40px">'
  '<div class="eyebrow" style="max-width:50%;margin-bottom:30px">LA PIEZA QUE NADIE MENCIONA</div>'
  '<div class="s-sm">Nada de esto funciona sin el<br>emulsionante correcto:</div>'
  '<div class="s-lg serif-i gold" style="margin-top:22px">una cera catiónica.</div>'
  '<p class="body" style="max-width:84%">La única que <b>desenreda y protege</b> la fibra de verdad.</p></div>'))

# S8 · CURIOSIDAD HONESTA — crema (tensión)
S.append(('paper', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center;padding-bottom:70px">'
  '<div class="quote">Lo que no te puedo dejar aquí<br>son las <span class="gold">cantidades exactas</span><br>de cada ingrediente.</div>'
  '<div class="attr">— Lina · 11 años formulando</div></div>'))

# S9 · ÁNGULO NEGOCIO — foto (texto arriba)
S.append(('photo', hero("hero-09.png", "scrim-t") + mast() +
  '<div class="content" style="justify-content:flex-start;padding-top:210px">'
  '<div class="eyebrow" style="max-width:48%;margin-bottom:30px">MÁS QUE TU DUCHA</div>'
  '<div class="s-md">Esto no se queda en tu ducha.</div>'
  '<p class="body">Puede ser ese <span style="color:#F1DA9C;font-weight:600">producto diferenciador</span> que metas a tu catálogo desde hoy.</p></div>'))
Z["hero-09.png"] = {"side": "top", "frac": 0.45}

# S10 · CTA — comenta ACONDICIONADOR
S.append(('paper', '<div class="grain"></div>' + mast() +
  '<div class="content" style="justify-content:center">'
  '<div class="eyebrow" style="max-width:56%">EL VIDEO COMPLETO</div>'
  '<div class="s-md" style="margin-top:22px">¿Quieres la <span class="serif-i gold">fórmula exacta?</span></div>'
  '<div class="c-over">Comenta la palabra</div><div class="c-word">ACONDICIONADOR</div>'
  '<div class="commentbox"><span class="dot"></span><span class="txt">ACONDICIONADOR</span><span class="cur"></span></div>'
  '<p class="body" style="max-width:82%;margin-top:26px">y te mando el video completo, con la fórmula exacta y el paso a paso.</p></div>'))

KIND = {"photo": " slide--photo", "deep": " slide--deep", "paper": ""}

for i, (kind, inner) in enumerate(S, 1):
    pg = f'<div class="pagenum">{i:02d} — {N:02d}</div>'
    (BASE / "render" / f"slide-{i}.html").write_text(
        doc(f'<section class="slide{KIND[kind]}">{inner}{pg}</section>'), encoding="utf-8")

(BASE / "carrusel-preview.html").write_text(doc("".join(
    f'<div style="margin:0 auto 24px;width:1080px"><section class="slide{KIND[k]}">{v}'
    f'<div class="pagenum">{i:02d} — {N:02d}</div></section></div>'
    for i, (k, v) in enumerate(S, 1))), encoding="utf-8")

(BASE / "zones.json").write_text(json.dumps(Z, indent=2), encoding="utf-8")
print(f"OK — {len(S)} slides · {len(Z)} heroes con contrato de zona")

if "--render" in sys.argv:
    chrome = os.environ.get("CHROME") or shutil.which("google-chrome") or \
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    for i in range(1, len(S) + 1):
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
                        "--allow-file-access-from-files", "--force-device-scale-factor=2",
                        "--window-size=1080,1350", "--virtual-time-budget=16000",
                        f"--screenshot={BASE}/slides/slide-{i:02d}.png",
                        f"file://{BASE}/render/slide-{i}.html"], check=False)
    print("render 2x -> slides/")
