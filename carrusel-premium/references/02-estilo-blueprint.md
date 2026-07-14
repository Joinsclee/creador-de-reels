<!-- ══════════════════════════════════════════════════════════════════
  ESTILO "BLUEPRINT / SPEC-SHEET" — sistema visual de referencia
  (inspirado en un creador top, NO para clonar). Es el LOOK y el CRAFT.
  Los HEX y las fuentes son el look de REFERENCIA: al producir para una
  marca real REEMPLAZA paleta y tipografía por las de la marca
  (ver 03-branding-propio.md) y CONSERVA el rigor técnico, la
  "furniture" de plano y la evidencia bespoke por afirmación.
══════════════════════════════════════════════════════════════════ -->

# Sistema Visual — "BLUEPRINT SPEC-SHEET" (estilo Artem)

> Guía de sistema reproducible para carruseles de Instagram (lienzo 1080×1350, export retina 2×). Fusión depurada de los dos carruseles analizados: se conserva **solo lo repetible** (paper crema + tinta cálida + un naranja quemado, cosplay de hoja de especificación de ingeniería, grotesca ultra-condensada + mono técnica, mascota 3D naranja, CTA de comentario). Se descartan los rasgos de un solo post (código "Slop" concreto, nombres de skill específicos, palette fake `#EEBA60`, azul del mockup de YouTube, etc.).

---

## 1. Resumen del sistema (qué lo hace premium)

Es un **cosplay riguroso de hoja de especificación de ingeniería / blueprint de imprenta** impreso en risograph: papel crema cálido con grano, tinta negra cálida (nunca `#000`) y **un único acento naranja quemado** como color de marca — cero segundo color saturado. Lo premium nace de cuatro disciplinas cruzadas: (1) **paleta tricolor absoluta** que hace que se lea como marca y no como post; (2) **contraste tipográfico extremo** — una grotesca negra ultra-condensada gigante contra una neo-grotesca fina y una mono técnica — que da jerarquía de revista sin esfuerzo; (3) un **sistema de "furniture" milimétrico** (crosshairs de registro, reglas punteadas, tabs, cotas, HUD, bloques de spec, viewfinder `SYNC.OK`) repetido con precisión en cada slide, señal inequívoca de estudio y no de plantilla; y (4) **cada afirmación viene con evidencia visual bespoke** (mockups hiperreales, data-viz real, render 3D de una mascota naranja consistente). El medio *es* el mensaje: un carrusel sobre precisión que se dibuja a sí mismo como un plano de precisión.

---

## 2. Tokens de color

```css
:root{
  /* ---- BASE TRICOLOR (la disciplina es el 50% del look) ---- */
  --paper:        #EDE6DA;  /* Fondo papel crema. Dominante ~62–70% */
  --paper-warm:   #F5EDE3;  /* Variante cálida para PORTADA */
  --paper-cool:   #F0EFEB;  /* Variante fría para slides densos/catálogo */
  --ink:          #1F1B18;  /* Tinta negra CÁLIDA (NO #000). Texto/cards ~15–20% */
  --accent:       #D9521E;  /* Naranja quemado / bermellón. Acento ÚNICO ~8–14% */
  --accent-deep:  #B8410F;  /* Sombra del naranja (cards, chaflanes) */
  --knockout:     #F4EEE4;  /* Blanco cálido calado sobre naranja/negro (pequeño) */

  /* ---- UI / TÉCNICO ---- */
  --line:         #C7C1B6;  /* Keylines, grid, dashes, cotas, mockups <5% */
  --line-soft:    #D8D2C7;  /* Grid tenue de fondo */
  --mute:         #8C857A;  /* Placeholders mono, texto secundario */

  /* ---- GLOW NEÓN (puntual: máx 1 por slide, solo en hero/objeto 3D) ---- */
  --glow-blue:    #2E9BE6;  /* p.ej. capa "frontend/AR" */
  --glow-green:   #37DD6E;  /* p.ej. capa "product/tablet" */
  --glow-orange:  #FF7A1A;  /* p.ej. capa "prompts/security" */
}
```

**Regla de oro cromática:** ni un segundo color saturado en todo el carrusel salvo el glow neón, y solo **como halo de un objeto 3D**, nunca en tipografía ni furniture. Los mockups (YouTube/Wikipedia/IG) pueden traer su propio color nativo *dentro del marco del mockup*, jamás fuera.

| Rol | Token | HEX | Uso / proporción |
|---|---|---|---|
| Fondo papel | `--paper` | `#EDE6DA` | Dominante, ~62–70%. Con grano. |
| Portada cálida | `--paper-warm` | `#F5EDE3` | Solo slide 1. |
| Slides catálogo | `--paper-cool` | `#F0EFEB` | Slides densos de lista. |
| Tinta | `--ink` | `#1F1B18` | Títulos, cuerpo, cards BEFORE ~15–20%. |
| Acento | `--accent` | `#D9521E` | Tabs, banners, flechas, subrayados, cotas ~8–14%. |
| Blanco calado | `--knockout` | `#F4EEE4` | Texto sobre naranja/negro. |
| Línea técnica | `--line` | `#C7C1B6` | Grid, dashes, keylines <5%. |
| Glow | `--glow-*` | var. | Halo 3D puntual <2%. |

---

## 3. Escala tipográfica

**Pairing exacto (4 familias, roles inconfundibles):**
`Anton` (display condensada) + `Oswald` (eyebrow/kicker condensado) + `Inter` (cuerpo neo-grotesco) + `JetBrains Mono` (specs/skills técnicos) — con `Roboto Slab` **opcional** para taglines de cierre.

```css
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;700&family=Roboto+Slab:wght@700&display=swap');
```

| Rol | Fuente 1ª · alt | Peso | Caja | Tracking | Tamaño px (1080×1350) | line-height |
|---|---|---|---|---|---|---|
| **Display gigante** (título/`/COMANDO`/keyword CTA) | **Anton** · Oswald 700 / Archivo Black / Saira Condensed 900 | 400 (es black) | MAYÚS | `-0.01em` (−1px) | 130–155 (1 palabra) · 100–115 (2 líneas) | **0.86** |
| **Prefijo slash `/`** | Anton italic (skew −8°) · Oswald Italic | 400 | — | 0 | = display | 0.86 |
| **Banner knockout** (título sobre caja naranja) | **Anton** · Bebas Neue | 400 | MAYÚS | `-0.01em` | 120–150 | 0.9 |
| **Kicker/eyebrow** (`LAYER N:`, `SKILL 0X`, `HOOK AUDIT`) | **Oswald** · Archivo Narrow / Saira Condensed | 600–700 | MAYÚS | `+0.05em` | 26–46 | 1.05 |
| **Tab SKILL** (texto en pastilla naranja) | Oswald | 700 | MAYÚS | `+0.06em` | 24–28 | 1 |
| **Cuerpo / párrafo** | **Inter** · Archivo / Helvetica Now | 400 (500 énfasis) | Sentence | 0 | 30–34 | **1.3** |
| **Sub-tagline / footer slab** | **Roboto Slab** · Zilla Slab / Rokkitt | 700 | Sentence | 0 | 44–52 | 1.15 |
| **Nombre skill / ticket (mono)** | **JetBrains Mono** · Space Mono / IBM Plex Mono | 700 | minúsc. (kebab) | 0 | 32–34 | 1.15 |
| **Descripción ticket (mono)** | JetBrains Mono | 400 | Sentence | 0 | 22–24 | 1.25 |
| **Badge número** (`01.`) | JetBrains Mono · Anton | 700 | — | 0 | 40 | 1 |
| **Specs / HUD / cotas** (`X:128.000`, `GRID.UNIT:4px`) | JetBrains Mono | 400 | MAYÚS | `+0.06em` | 18–20 | 1.4 |
| **Label de card** (`BEFORE`/`AFTER`/`SOURCE`) | Oswald | 700 | MAYÚS | `+0.08em` | 20–22 | 1 |
| **Caption / pie de card** | Inter | 400 | Sentence | 0 | 22–26 | 1.3 |
| **Manuscrito (SOLO dentro de mockups)** | Caveat · Kalam | 400 | — | 0 | 26–34 | 1.1 |

**Atajo reproducible:** con solo **Anton (display MAYÚS) + Inter (cuerpo)** se recrea el 90%. Añade **JetBrains Mono** para el aire "spec-sheet" y **Oswald** para los labels; ese cuarteto cubre el 100%.

---

## 4. Grid y safe zones (1080×1350)

```
┌─ lienzo 1080 × 1350 (bleed total) ───────────────────────┐
│  ⊕ crosshair                              crosshair ⊕     │  ← corners @ inset 40px
│   ┌───────────── keyline perimetral (inset 40px) ──────┐  │
│   │  ▓ padding de contenido: 72px (≈6.6% ancho)        │  │
│   │  [HEADER band]  tab · dashed rule · →              │  │  banda 1 (top)
│   │  [DISPLAY]      título tercio superior             │  │  banda 2
│   │  ▁▁▁ accent underline (180×5)                      │  │  banda 3
│   │  [BODY]  columna texto 55–60% · aire negativo      │  │  banda 4
│   │  [EVIDENCE]  cards / mockup / panel ~40% inferior  │  │  banda 5
│   │  [FOOTER band]  logo-diana · tagline slab (opc.)   │  │
│   └────────────────────────────────────────────────────┘  │
│  ⊕                                              ⊕          │
└──────────────────────────────────────────────────────────┘
```

- **Bleed:** 1080×1350 completo (los fondos y heroes sangran).
- **Keyline perimetral:** `inset: 40px`. Crosshairs `+` / `⊕` centrados en sus 4 esquinas.
- **Padding de contenido:** `72px` laterales (safe zone Instagram; margen ~6.6%).
- **Columnas — slides de desarrollo (2 cols):** izquierda **40%** (panel/hero/command panel), derecha **56%**, gutter **48px**. Alternativa "listicle": columna de texto **55–60%**, hero a la derecha/abajo.
- **Alineación:** **izquierda dominante** — eyebrow, título, cuerpo y accent-rule comparten el mismo margen izquierdo. **Portada y CTA rompen a centrado** para el impacto.
- **Ritmo vertical por bandas:** header (top) → display (tercio superior, casi a sangre) → accent-rule → cuerpo (2–3 micro-párrafos con aire) → zona de evidencia (~40% inferior) → footer opcional.

---

## 5. Catálogo de FURNITURE

Todo imita un **plano de arquitecto / hoja de spec de imprenta**. Reproducir como **componentes reutilizables**:

| Componente | Qué es | Especificación reproducible |
|---|---|---|
| **Frame** | Keyline perimetral + 4 crosshairs | `inset:40px`, `border:1.5px solid var(--ink)` @ `opacity .6`; crosshairs `+` (22×22px) o `⊕` (círculo 22px + cruz) en las 4 esquinas. |
| **Registration target** | Mira circular central | Solo PORTADA, arriba-centro: círculo 44px `border:2px` + cruz que sobresale 8px. |
| **SkillHeader / LayerHeader** | Banda superior de identificación | Izq: **tab naranja** `SKILL 0X` (o kicker 2 pisos `LAYER N: DOMINIO`). Centro: **dashed rule** con corner-brackets. Der: **flecha `→`** naranja (swipe cue). |
| **Tab / badge** | Pastilla de numeración | Rectángulo `--accent`, esquinas rectas, texto `--knockout` Oswald 700 +.06em, padding `8px 18px`. **Rectángulo, nunca círculo.** |
| **Badge numérico** | `01.`–`NN` | Mono 700 40px, alineado a la izquierda de cada ticket, crea columna dura. |
| **AccentRule** | Subrayado de acento | Barra `--accent` `180×5px`, `margin:18px 0`, bajo cada título display. |
| **Flechas** | Cues de flujo | `→` recta (swipe / before→after), `↓` (apilado), `↗` diagonal *a mano* (1 por carrusel máx, decorativa). |
| **Ruler ticks** | Marcas de regla / paginación | Dashes cortos escalonados en márgenes; micro-ticks verticales abajo-derecha como indicador de página. |
| **Dashed rule** | Cota de plano | Línea `1.5px dashed var(--line)` con corner-brackets en L en los extremos. |
| **HUD readout** | Coordenadas del panel | Mono `X:128.000  Y:256.000  Z:64.000`, `--mute`, sobre el command panel. |
| **Spec block** | Tabla clave:valor | Mono 18px MAYÚS +.06em: `SYSTEM.STATUS:ONLINE` (valor en `--accent`) · `PANEL.ID:CP-…-V1` · `RENDER.MODE:ORTHOGRAPHIC` · `GRID.UNIT:4px` · `COLOR.SPACE:OKLCH` · `PRECISION:8-BIT CLEAN` · `BUILD:2025.xx.xx`. |
| **Viewfinder** | Visor de cámara | 4 corner-brackets + diana central + sello `SYNC.OK` en `--accent`. |
| **Footer band** | Firma de marca | Cuadro con **logo-diana naranja** (cuadrado sólido + crosshair blanco) + **tagline slab** + terminaciones con hachurado diagonal (chevrones). |
| **Handle** | (ausente a propósito) | **NO hay @usuario ni logo-texto.** La identidad la sostiene el sistema. Única firma admisible: `BY: …` fake mono en portada. El único rostro real es el headshot del CTA. |

---

## 6. Textura y fondo

Cómo alejarlo del "vectorial plano de Canva" y darle aire risograph:

```css
/* --- 1. Papel crema base --- */
.canvas{ background: var(--paper); position:relative; overflow:hidden; }

/* --- 2. Grano de papel (SVG noise inline, sin assets externos) --- */
.canvas::before{
  content:""; position:absolute; inset:0; pointer-events:none; z-index:60;
  background-image:url("data:image/svg+xml;utf8,\
<svg xmlns='http://www.w3.org/2000/svg' width='140' height='140'>\
<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/>\
<feColorMatrix type='saturate' values='0'/></filter>\
<rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");
  background-size:280px 280px;
  opacity:.06; mix-blend-mode:multiply;
}

/* --- 3. Grilla de ingeniería tenue (blueprint) --- */
.canvas::after{
  content:""; position:absolute; inset:0; pointer-events:none; z-index:1;
  background-image:
    repeating-linear-gradient(0deg,  transparent 0 47px, var(--line-soft) 47px 48px),
    repeating-linear-gradient(90deg, transparent 0 47px, var(--line-soft) 47px 48px);
  opacity:.35;
  /* GRID.UNIT: 48px ≈ 4px * 12 escala */
}

/* --- 4. Vignette suave de esquinas --- */
.vignette{ position:absolute; inset:0; pointer-events:none; z-index:2;
  background:radial-gradient(120% 120% at 50% 45%, transparent 60%, rgba(31,27,24,.10) 100%); }

/* --- 5. Halftone (caras internas de cards negras) --- */
.halftone{
  background-image:radial-gradient(var(--knockout) 1.2px, transparent 1.3px);
  background-size:6px 6px; opacity:.10;
}

/* --- 6. Letterpress/distress en titulares (opcional) --- */
.display--press{
  -webkit-mask-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120'><filter id='d'><feTurbulence type='fractalNoise' baseFrequency='0.7' numOctaves='3'/></filter><rect width='100%25' height='100%25' filter='url(%23d)'/></svg>");
  -webkit-mask-size:200px; -webkit-mask-mode:luminance;
  /* leve, para que la tinta se vea "comida" */
}
```

- **Banner naranja con textura:** aplica `mix-blend-mode:multiply` sobre el pseudo de grano para que el naranja también respire papel (no plano digital).
- **Guías de blueprint:** líneas `dashed` semi-transparentes conectando cotas dentro de los paneles.
- Sin gradientes de fondo: la profundidad viene de **stacks de cards con doble sombra** y del **render 3D**.

---

## 7. Sistema de HERO / imaginería

**Tipo:** render 3D de una **mascota naranja cúbica / voxel** (derivada del logo de Claude) sobre estudio de papel crema, iluminación de producto suave, oclusión ambiental, DOF ligero, **un solo glow neón por prop**. La mascota es el **hilo conductor**: mismo personaje, **atrezzo distinto por slide** según el tema (gafas AR, cámara/claqueta, stylus+tablet, pergamino, escudo…). La **portada** sube la dramática (acción: rompiendo un teclado, CRT partido). Los slides de contenido usan **mockups hiperreales** (YouTube/Wikipedia/IG) o **diagramas** en lugar de foto-hero.

**Prompt plantilla A — PORTADA (hero de acción):**
> *3D cinematic product render, chunky blocky orange pixel-art/voxel mascot (matte clay `#D9521E`, two black slit eyes, little stubby legs) smashing up through a cracked white mechanical keyboard; chrome-silver 3D letters and punctuation exploding outward in a cloud of white foam debris; warm cream paper studio background `#F5EDE3`; soft key light, ambient occlusion, gentle contact shadow, shallow depth of field; matte orange + brushed metal materials; single subtle warm-orange rim glow; 8-bit precision, high detail. No text.*

**Prompt plantilla B — MASCOTA por slide (voxel + prop):**
> *Isometric orthographic voxel 3D render, blocky Minecraft-style orange creature (`#D9521E`, black square eyes, matte clay), holding {PROP: AR glasses / camera lens + clapperboard / green stylus over a wireframe tablet / rolled blueprint scroll / octagonal shield}; a single neon {COLOR: blue #2E9BE6 / green #37DD6E / orange #FF7A1A} glow accent on the prop; soft studio lighting, ambient occlusion, soft cast shadow on a blueprint floor; transparent / cream background; 8-bit clean, high-detail voxels. No text.*

**Prompt plantilla C — OBJETO / MOCKUP de evidencia:**
> *Hyperreal stylized product mockup on a cream paper background `#EDE6DA`, {YouTube player / Wikipedia browser window / Instagram comment box}, rendered in a restrained ink-black + burnt-orange `#D9521E` palette to match a risograph spec-sheet aesthetic; subtle paper grain, soft drop shadow, thin technical keylines and dimension marks around it; orthographic, clean, editorial. Keep native UI color only inside the frame.*

---

## 8. Librería de motivos y componentes (con CSS)

```css
/* ===== Crosshair de esquina (+) ===== */
.crosshair{position:absolute;width:22px;height:22px;opacity:.6;color:var(--ink)}
.crosshair::before,.crosshair::after{content:"";position:absolute;background:currentColor}
.crosshair::before{left:50%;top:0;width:1.5px;height:100%;transform:translateX(-50%)}
.crosshair::after {top:50%;left:0;height:1.5px;width:100%;transform:translateY(-50%)}
.crosshair.tl{top:40px;left:40px}.crosshair.tr{top:40px;right:40px}
.crosshair.bl{bottom:40px;left:40px}.crosshair.br{bottom:40px;right:40px}

/* ===== Registration target (⊕) — solo portada ===== */
.reg-target{width:44px;height:44px;border:2px solid var(--ink);border-radius:50%;position:relative;opacity:.7}
.reg-target::before,.reg-target::after{content:"";position:absolute;background:var(--ink)}
.reg-target::before{left:50%;top:-8px;bottom:-8px;width:1.5px;transform:translateX(-50%)}
.reg-target::after {top:50%;left:-8px;right:-8px;height:1.5px;transform:translateY(-50%)}

/* ===== Tab / badge naranja ===== */
.tab{display:inline-block;background:var(--accent);color:var(--knockout);
  font-family:'Oswald',sans-serif;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;font-size:26px;padding:8px 18px}

/* ===== Accent underline ===== */
.accent-rule{width:180px;height:5px;background:var(--accent);margin:18px 0}

/* ===== Highlight box (knockout sobre naranja) ===== */
.hl{background:var(--accent);color:var(--knockout);padding:.02em .14em;
  box-decoration-break:clone;-webkit-box-decoration-break:clone}

/* ===== Header de skill: tab + dashed rule + flecha ===== */
.skill-head{display:flex;align-items:center;gap:20px;
  border-top:1.5px dashed var(--line);padding-top:14px}
.skill-head .rule{flex:1;height:1.5px;
  background:repeating-linear-gradient(90deg,var(--line) 0 8px,transparent 8px 16px)}
.skill-head .arrow{color:var(--accent);font-size:34px;line-height:1}

/* ===== Prefijo /slash italic ===== */
.slash{color:var(--accent);font-style:italic;display:inline-block;transform:skewX(-8deg)}

/* ===== Stack shadow (papeles apilados) ===== */
.stack{box-shadow:14px 14px 0 rgba(31,27,24,.22), 28px 28px 0 rgba(31,27,24,.10)}

/* ===== Card BEFORE (negra) / AFTER (papel) ===== */
.card{padding:34px;position:relative}
.card--before{background:var(--ink);color:var(--knockout)}
.card--after {background:var(--paper);color:var(--ink);border:1.5px solid var(--ink)}
.card .lbl{color:var(--accent);font-family:'Oswald';font-weight:700;
  letter-spacing:.08em;font-size:20px;text-transform:uppercase;display:block;margin-bottom:12px}
/* halftone en la cara interna de la card negra */
.card--before::after{content:"";position:absolute;inset:0;pointer-events:none;
  background-image:radial-gradient(var(--knockout) 1.2px,transparent 1.3px);
  background-size:6px 6px;opacity:.08}

/* ===== Ticket de skill (lista de catálogo) ===== */
.ticket{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;
  border:1.5px solid var(--ink);padding:14px 20px;position:relative;
  clip-path:polygon(0 0,100% 0,100% 74%,95% 100%,0 100%)} /* esquina cortada */
.ticket::before{content:"";position:absolute;left:-1px;top:50%;transform:translateY(-50%);
  border:8px solid transparent;border-left-color:var(--ink)} /* muesca-flecha */
.ticket .num{font-family:'JetBrains Mono';font-weight:700;font-size:40px}
.ticket .name{font-family:'JetBrains Mono';font-weight:700;font-size:33px}
.ticket .desc{font-family:'JetBrains Mono';font-weight:400;font-size:23px;color:var(--mute)}

/* ===== Spec block ===== */
.spec{font-family:'JetBrains Mono';font-size:19px;letter-spacing:.06em;
  text-transform:uppercase;color:var(--ink);line-height:1.6}
.spec b{color:var(--accent);font-weight:700}

/* ===== Logo-diana (footer / viewfinder) ===== */
.logo-target{width:34px;height:34px;background:var(--accent);position:relative}
.logo-target::before,.logo-target::after{content:"";position:absolute;background:var(--knockout)}
.logo-target::before{left:50%;top:6px;bottom:6px;width:2px;transform:translateX(-50%)}
.logo-target::after {top:50%;left:6px;right:6px;height:2px;transform:translateY(-50%)}

/* ===== Data-viz: gráfico de retención ===== */
.chart{position:relative;height:320px;border-left:2px solid var(--ink);border-bottom:2px solid var(--ink);
  background-image:repeating-linear-gradient(0deg,transparent 0 39px,var(--line) 39px 40px),
                   repeating-linear-gradient(90deg,transparent 0 39px,var(--line) 39px 40px);
  background-size:40px 40px}
.chart .good{stroke:var(--accent);stroke-width:5;fill:none}   /* GOOD HOOK (alta) */
.chart .bad {stroke:var(--ink);  stroke-width:4;fill:none;stroke-dasharray:2 6} /* BAD HOOK (cae) */
.chart .pill{display:inline-block;padding:4px 12px;font-family:'Oswald';font-weight:700;
  font-size:18px;letter-spacing:.06em;text-transform:uppercase}
.chart .pill--good{background:var(--accent);color:var(--knockout)}
.chart .pill--bad {background:var(--ink);color:var(--knockout)}

/* ===== CTA: comillas gigantes + keyword ===== */
.cta-quotes{position:relative;display:inline-block}
.cta-quotes::before,.cta-quotes::after{position:absolute;top:-.1em;
  font-family:'Anton';font-size:1.1em;color:var(--accent);line-height:1}
.cta-quotes::before{content:"\201C";left:-.5em}
.cta-quotes::after {content:"\201D";right:-.5em}

/* ===== CTA: burbuja de comentario IG ===== */
.comment{display:flex;align-items:center;gap:14px;background:var(--knockout);
  border:1.5px solid var(--ink);border-radius:22px;padding:16px 22px;
  box-shadow:8px 8px 0 rgba(31,27,24,.18)}
.comment .avatar{width:44px;height:44px;border-radius:50%;background:var(--accent);flex:none}
.comment .field{font-family:'JetBrains Mono';font-size:24px;color:var(--mute)}
.comment .cursor{width:2px;height:26px;background:var(--ink);animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
```

---

## 9. Sistema de COPY

**Hook de portada — patrón "contrarian + fix numerado":**
> `{HERRAMIENTA} sucks at {DOMINIO}.` → `These {N} {skills/steps} fix it.`
> Afirmación negativa provocadora + promesa de solución numerada, en una respiración. Tensión → payoff. El número clave subrayado a mano en `--accent`.

**Estructura de slide — dos modos (elige uno por carrusel):**

- **Modo A · listicle desarrollado** (1 unidad = 1 slide, evidencia bespoke):
  1. **Eyebrow** `SKILL 0X` (tab).
  2. **Nombre-comando** `/NOMBRE` en display gigante (se lee como slash-command de una herramienta real → sensación de producto).
  3. **Cuerpo 2–3 frases muy cortas, primera persona** ("I built this…/I turned…/I fed…"): autoridad + prueba de trabajo.
  4. **Evidencia visual** que *demuestra* el claim (card before/after, gráfico, mockup, diagrama).

- **Modo B · catálogo denso por capas** (muchos ítems escaneables):
  1. **Kicker** `LAYER N: {DOMINIO}`.
  2. **Banner** `{N} {CATEGORÍA} SKILLS` (knockout sobre naranja).
  3. **Lista de tickets**: `nombre-en-kebab-case` (mono, minúsculas) + micro-descripción de 2–4 palabras técnicas.
  4. **Tagline imperativa** en el footer slab ("Engineering flawless output.", "Systems that respond.").

**Voz y tono:** directo, confiado, sin relleno, primera persona. **Practica lo que predica** (frases cortas, punchy, nivel 8º grado en modo A; jerga dev densa pero escaneable en modo B). Cero adjetivos vacíos.

**Relación jerárquica:** título = *qué* (nombre-comando/categoría) · cuerpo = *por qué/qué hace* (micro-párrafos o lista) · evidencia = *pruébalo*. Título ≫ subtítulo ≫ cuerpo ≫ caption.

**Patrón CTA (automatización de comentarios / ManyChat):**
> Pregunta `Want all {N} {skills}?` → instrucción `Comment "{KEYWORD}"` → promesa `and I'll send it to you.` → **mockup que muestra exactamente qué teclear** (reduce fricción). `{KEYWORD}` en display negro gigante, flanqueada por **comillas naranjas**, dentro de un marco con cotas.

---

## 10. Receta HTML/CSS completa

Esqueleto real (no pseudocódigo). Lienzo `1080×1350`. Para **export retina 2×** en el pipeline de carrusel-studio: renderizar con `deviceScaleFactor: 2` (Puppeteer/Playwright) o `.slide{ transform:scale(2); transform-origin:top left }` antes de capturar. Para export standalone, sustituir el `@import` por **@font-face base64** (mismo cuarteto de fuentes).

```html
<section class="slide" data-variant="skill">
  <div class="canvas">
    <div class="vignette"></div>

    <!-- FRAME + crosshairs -->
    <div class="frame">
      <span class="crosshair tl"></span><span class="crosshair tr"></span>
      <span class="crosshair bl"></span><span class="crosshair br"></span>
    </div>

    <div class="content">
      <!-- HEADER -->
      <header class="skill-head">
        <span class="tab">SKILL 01</span>
        <span class="rule"></span>
        <span class="arrow">&rarr;</span>
      </header>

      <!-- DISPLAY -->
      <h1 class="display"><span class="slash">/</span>DUMBIFY</h1>
      <div class="accent-rule"></div>

      <!-- BODY -->
      <div class="body">
        <p>I built this to rewrite everything at an 8th-grade reading level.</p>
        <p>Simpler language means less mental load.</p>
        <p>Ideas people get instantly go viral.</p>
      </div>

      <!-- EVIDENCE: par before/after -->
      <div class="evidence">
        <article class="card card--before stack">
          <span class="lbl">Before — complex</span>
          <p>Leverage cutting-edge paradigms to optimize synergistic value.</p>
        </article>
        <span class="arrow big">&rarr;</span>
        <article class="card card--after stack">
          <span class="lbl">After — simple</span>
          <p>Use smart tools. Solve real problems. Help more people.</p>
        </article>
      </div>
    </div>

    <!-- FOOTER (opcional) -->
    <footer class="footer-band">
      <span class="logo-target"></span>
      <span class="tagline">Engineering flawless content output.</span>
    </footer>
  </div>
</section>
```

```css
/* ===================== TOKENS ===================== */
@import url('https://fonts.googleapis.com/css2?family=Anton&family=Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;700&family=Roboto+Slab:wght@700&display=swap');

:root{
  --paper:#EDE6DA; --paper-warm:#F5EDE3; --paper-cool:#F0EFEB;
  --ink:#1F1B18; --accent:#D9521E; --accent-deep:#B8410F;
  --knockout:#F4EEE4; --line:#C7C1B6; --line-soft:#D8D2C7; --mute:#8C857A;
  --glow-blue:#2E9BE6; --glow-green:#37DD6E; --glow-orange:#FF7A1A;
  --f-display:'Anton',sans-serif; --f-kicker:'Oswald',sans-serif;
  --f-body:'Inter',sans-serif;    --f-mono:'JetBrains Mono',monospace;
  --f-slab:'Roboto Slab',serif;
}

/* ===================== LIENZO ===================== */
*{margin:0;box-sizing:border-box}
.slide{width:1080px;height:1350px;position:relative;overflow:hidden}
.canvas{width:100%;height:100%;position:relative;background:var(--paper);
  color:var(--ink);font-family:var(--f-body)}
.slide[data-variant="cover"] .canvas{background:var(--paper-warm)}
.slide[data-variant="catalog"] .canvas{background:var(--paper-cool)}

/* grano + grilla (ver §6) */
.canvas::before{content:"";position:absolute;inset:0;pointer-events:none;z-index:60;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='140' height='140'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' stitchTiles='stitch'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");
  background-size:280px;opacity:.06;mix-blend-mode:multiply}
.canvas::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:1;
  background-image:repeating-linear-gradient(0deg,transparent 0 47px,var(--line-soft) 47px 48px),
                   repeating-linear-gradient(90deg,transparent 0 47px,var(--line-soft) 47px 48px);
  opacity:.35}
.vignette{position:absolute;inset:0;z-index:2;pointer-events:none;
  background:radial-gradient(120% 120% at 50% 45%,transparent 60%,rgba(31,27,24,.10) 100%)}

/* frame + crosshairs (ver §5/§8) */
.frame{position:absolute;inset:40px;border:1.5px solid var(--ink);opacity:.55;z-index:3}
.crosshair{position:absolute;width:22px;height:22px;opacity:.6;color:var(--ink)}
.crosshair::before,.crosshair::after{content:"";position:absolute;background:currentColor}
.crosshair::before{left:50%;top:0;width:1.5px;height:100%;transform:translateX(-50%)}
.crosshair::after{top:50%;left:0;height:1.5px;width:100%;transform:translateY(-50%)}
.crosshair.tl{top:-11px;left:-11px}.crosshair.tr{top:-11px;right:-11px}
.crosshair.bl{bottom:-11px;left:-11px}.crosshair.br{bottom:-11px;right:-11px}

/* ===================== CONTENIDO ===================== */
.content{position:absolute;inset:0;padding:72px;z-index:10;
  display:flex;flex-direction:column}

.skill-head{display:flex;align-items:center;gap:20px;padding-top:6px}
.tab{background:var(--accent);color:var(--knockout);font-family:var(--f-kicker);
  font-weight:700;text-transform:uppercase;letter-spacing:.06em;font-size:26px;padding:8px 18px}
.skill-head .rule{flex:1;height:1.5px;
  background:repeating-linear-gradient(90deg,var(--line) 0 8px,transparent 8px 16px)}
.skill-head .arrow{color:var(--accent);font-size:34px;line-height:1}

.display{font-family:var(--f-display);font-weight:400;text-transform:uppercase;
  font-size:150px;line-height:.86;letter-spacing:-1px;margin-top:40px}
.slash{color:var(--accent);font-style:italic;display:inline-block;transform:skewX(-8deg)}
.accent-rule{width:180px;height:5px;background:var(--accent);margin:22px 0 34px}

.body{max-width:60%}
.body p{font-size:33px;line-height:1.3;margin-bottom:14px}

.evidence{margin-top:auto;display:flex;align-items:center;gap:34px}
.card{flex:1;padding:34px;position:relative}
.stack{box-shadow:14px 14px 0 rgba(31,27,24,.22),28px 28px 0 rgba(31,27,24,.10)}
.card--before{background:var(--ink);color:var(--knockout)}
.card--after{background:var(--paper);color:var(--ink);border:1.5px solid var(--ink)}
.card--before::after{content:"";position:absolute;inset:0;pointer-events:none;
  background-image:radial-gradient(var(--knockout) 1.2px,transparent 1.3px);
  background-size:6px 6px;opacity:.08}
.card .lbl{color:var(--accent);font-family:var(--f-kicker);font-weight:700;
  letter-spacing:.08em;font-size:20px;text-transform:uppercase;display:block;margin-bottom:12px}
.card p{font-size:26px;line-height:1.3;position:relative;z-index:1}
.arrow.big{color:var(--accent);font-size:56px;flex:none}

.footer-band{position:absolute;left:72px;right:72px;bottom:56px;z-index:10;
  display:flex;align-items:center;gap:16px}
.logo-target{width:34px;height:34px;background:var(--accent);position:relative;flex:none}
.logo-target::before,.logo-target::after{content:"";position:absolute;background:var(--knockout)}
.logo-target::before{left:50%;top:6px;bottom:6px;width:2px;transform:translateX(-50%)}
.logo-target::after{top:50%;left:6px;right:6px;height:2px;transform:translateY(-50%)}
.tagline{font-family:var(--f-slab);font-weight:700;font-size:34px}

/* ===================== VARIANTES ===================== */
/* PORTADA: display centrado, hero 3D, registration target */
.slide[data-variant="cover"] .content{align-items:center;text-align:center}
.slide[data-variant="cover"] .display{font-size:135px}
.hl{background:var(--accent);color:var(--knockout);padding:.02em .14em;
  -webkit-box-decoration-break:clone;box-decoration-break:clone}

/* CATÁLOGO: 2 columnas (panel + tickets) */
.slide[data-variant="catalog"] .layout{display:grid;grid-template-columns:40% 1fr;gap:48px}
.ticket{display:grid;grid-template-columns:64px 1fr;gap:16px;align-items:center;
  border:1.5px solid var(--ink);padding:14px 20px;position:relative;margin-bottom:14px;
  clip-path:polygon(0 0,100% 0,100% 74%,95% 100%,0 100%)}
.ticket::before{content:"";position:absolute;left:-1px;top:50%;transform:translateY(-50%);
  border:8px solid transparent;border-left-color:var(--ink)}
.ticket .num{font-family:var(--f-mono);font-weight:700;font-size:40px}
.ticket .name{font-family:var(--f-mono);font-weight:700;font-size:32px}
.ticket .desc{font-family:var(--f-mono);font-weight:400;font-size:22px;color:var(--mute)}
.spec{font-family:var(--f-mono);font-size:19px;letter-spacing:.06em;
  text-transform:uppercase;line-height:1.6}
.spec b{color:var(--accent);font-weight:700}

/* CTA: keyword + comillas + burbuja (ver §8) */
.slide[data-variant="cta"] .content{align-items:center;text-align:center;justify-content:center}
.cta-quotes{position:relative;display:inline-block}
.cta-quotes::before,.cta-quotes::after{position:absolute;top:-.1em;
  font-family:var(--f-display);font-size:1.1em;color:var(--accent);line-height:1}
.cta-quotes::before{content:"\201C";left:-.5em}
.cta-quotes::after{content:"\201D";right:-.5em}
.comment{display:flex;align-items:center;gap:14px;background:var(--knockout);
  border:1.5px solid var(--ink);border-radius:22px;padding:16px 22px;margin-top:48px;
  box-shadow:8px 8px 0 rgba(31,27,24,.18)}
.comment .avatar{width:44px;height:44px;border-radius:50%;background:var(--accent);flex:none}
.comment .field{font-family:var(--f-mono);font-size:24px;color:var(--mute)}
```

**Notas de pipeline:**
- **Fuentes standalone:** para PNG reproducible, reemplazar `@import` por `@font-face` con `src:url(data:font/woff2;base64,…)` de las 4 (5) familias. No dependas de red en el export.
- **Hero 3D:** insertar como `<img>` PNG con alpha, posicionado en `.evidence`/panel; halo con `filter:drop-shadow(0 0 24px var(--glow-*))`.
- **Retina 2×:** `deviceScaleFactor:2` al capturar (1080×1350 → 2160×2700).
- **z-index:** grid `1`, vignette `2`, frame `3`, contenido `10`, grano `60` (siempre encima para que la textura toque todo).

---

## 11. Checklist "se ve premium"

- [ ] **Solo 3 colores** (crema · tinta cálida · naranja). Cero segundo color saturado fuera del glow 3D o del interior de un mockup.
- [ ] **Tinta NUNCA `#000`** — usa `#1F1B18`; blanco NUNCA `#FFF` — usa `#F4EEE4`.
- [ ] **Contraste tipográfico extremo:** display Anton ≥130px contra cuerpo Inter ~33px. Si no "grita", súbelo.
- [ ] **Frame + 4 crosshairs + al menos 3 piezas de furniture** por slide (tab, dashed rule, flecha, cota, spec o viewfinder).
- [ ] **AccentRule naranja** (180×5) bajo cada título display.
- [ ] **Grano de papel + grilla tenue** activos en todos los fondos (nada de plano digital liso).
- [ ] **Alineación izquierda consistente** en slides de desarrollo; portada y CTA centrados.
- [ ] **Cada claim con evidencia bespoke** (card, mockup, gráfico o diagrama) — no solo texto.
- [ ] **Mascota 3D naranja consistente** con atrezzo temático distinto por slide; un solo glow por prop.
- [ ] **Copy que practica lo que predica:** frases cortas, primera persona, cero relleno.
- [ ] **CTA con mockup** que muestra exactamente qué teclear + keyword entre comillas naranjas gigantes.
- [ ] **Sin @handle ni logo-texto**: la identidad la sostiene el sistema (única firma: logo-diana naranja o `BY:` fake mono).