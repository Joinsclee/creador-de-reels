<!-- ══════════════════════════════════════════════════════════════════
  ESTILO "EDITORIAL" — sistema visual de referencia (inspirado en un
  creador top, NO para clonar). Es el LOOK y el CRAFT a reproducir.
  Los HEX y las fuentes de aquí son el look de REFERENCIA: al producir
  para una marca real (p.ej. JoinsClee inmobiliario) REEMPLAZA la paleta
  y la tipografía por las de la marca (ver 03-branding-propio.md) y
  CONSERVA la estructura, los contrastes, la "furniture" y el aire.
══════════════════════════════════════════════════════════════════ -->

# SISTEMA VISUAL "ALEX EDITORIAL" — Guía de Sistema Premium para Carruseles de Instagram

> Fusión de 3 carruseles del creador (Brand World · Hook · Storytelling Formula) destilada al **sistema repetible**. Todo lo idiosincrático de un solo post se marca como *opcional*; el núcleo es reproducible slide a slide.

---

## 1. Resumen del sistema (qué lo hace premium)

Es un sistema **editorial-de-revista aplicado a Instagram**: monocromo disciplinado (negro tinta + blanco hueso) con **un único acento naranja bermellón** que solo toca 1–2 palabras por slide, sobre un **duelo tipográfico** de serif Didone de altísimo contraste (lujo) contra grotesca neo-suiza Black (autoridad), donde el *italic* serif se reserva para la frase citable/"screenshoteable". Cada slide es un **"mundo" cinematográfico** distinto generado por IA (mismo grano, misma viñeta, misma atmósfera) que *demuestra literalmente* la tesis del carrusel, sostenido por una **"furniture" tipo masthead** (fecha ©año · handle · rol) idéntica en todos los interiores y una firma verbal recurrente ("Create SMARTER"). El lujo nace de la **restricción** (un acento, dos familias, cero adornos baratos), el **aire negativo generoso** (el texto nunca llena el lienzo), el **énfasis por peso y no por subrayadores**, y un **único gesto orgánico calibrado** (un trazo a mano) que rompe la rigidez lo justo para no parecer plantilla de Canva.

---

## 2. Tokens de color

```css
:root{
  /* ——— NÚCLEO (siempre presentes) ——— */
  --accent:      #F1531E;  /* Naranja bermellón de marca — acento ÚNICO. 3–8% del área.
                              Rango real muestreado #F1531E → #FF5E2A; usar 1 valor fijo. */
  --ink:         #0B0B0B;  /* Negro tinta — texto sobre claro + fondos oscuros. ~35% */
  --white:       #F1F3F0;  /* Blanco hueso (NO #FFF puro) — texto sobre oscuro/foto + header. ~15% */

  /* ——— FONDOS DE "MUNDO" (elige 1 por slide) ——— */
  --bg-dark:     #0B090A;  /* Near-black cinematográfico (covers, handle, CTA base). ~40% de slides */
  --paper:       #DCD3C2;  /* Crema papel impreso — slides "descanso"/síntesis. Textura obligatoria */
  --paper-grey:  #EBEAE7;  /* Gris papel frío — variante clara alterna */
  --light:       #EEEEEE;  /* Gris galería/museo — slides de aire */

  /* ——— APOYO / RESALTADO ——— */
  --accent-deep: #7A2E12;  /* Naranja quemado — vignettes de fuego (cover/CTA), NO para texto */
  --organic:     #2E3A1E;  /* Verde tinta — ÚNICO gesto a mano (subrayado/scribble). 1 vez máx. */
  --navy:        #12263A;  /* Navy profundo — cielo de gradiente en covers */

  /* Sombras / scrims */
  --scrim:       rgba(0,0,0,.65);
}
```

**Regla de oro cromática: UN acento, nunca dos.** El naranja se reserva para el término que resume la idea del slide (`WORLD`, `re-won`, `cliff edge`, `FORMULA`, `HOLD`). Todo lo demás es negro/blanco/papel. El verde `--organic` no cuenta como segundo color de marca: es un gesto manuscrito de un solo uso.

**Proporción global objetivo por carrusel:** ~70% neutros (tinta/blanco/papel) · ~25% foto cinematográfica · ~5% naranja.

---

## 3. Escala tipográfica

**Pairing exacto:** `Playfair Display` (Didone display, roman + italic) × `Archivo` (grotesca, 400/500/700/900). Sin mono. Fallback serif: `Fraunces` (opsz alto). Fallback grotesca: `Inter`.

```
Embeber (Google Fonts):
Playfair Display — 400, 400i, 700, 700i
Archivo — 400, 500, 700, 900
```

| # | Rol | Fuente 1ª / alt | Peso | Caja | Tracking | Tamaño (px @1080×1350) | Line-height |
|---|-----|-----------------|------|------|----------|------------------------|-------------|
| 1 | **Masthead / furniture** (fecha·handle·rol) | Archivo / Inter | 700 | UPPER | +0.18em | 18–21 | 1.0 |
| 2 | **Eyebrow numeral** (O N E, T W O) + regla | Archivo / Inter | 700 | UPPER | +0.35em | 22 | 1.0 |
| 3 | **Serif display MONUMENTO** (`attention`, palabra-héroe) | Playfair / Fraunces | 500–600 | sentence | -0.005em | 180–210 | 0.90 |
| 4 | **Serif título de regla** (`The Frame`, `Cold Open`) | Playfair / Fraunces | 400–500 | sentence | -0.01em | 128–170 | 0.92 |
| 5 | **Serif ITALIC citable** (`It's a formula.`, `ALEX`) | Playfair Italic / Fraunces Italic | 400–500 *italic* | sentence | 0 | 100–150 | 1.0 |
| 6 | **Grotesca MONUMENTO** (`WORLD`,`HOOKS`,`HOLD`,`FORMULA`) | Archivo Black / Inter Black | 900 | UPPER | -0.04em | 155–230 | 0.86 |
| 7 | **`the` (eyebrow del lockup)** | Archivo | 700 | lower | -0.01em | 56–64 | 0.9 |
| 8 | **Kicker / subline bold** (`A world has locations.`) | Archivo | 700 | sentence | -0.01em | 42–48 | 1.05 |
| 9 | **Cuerpo** (párrafos) | Archivo / Inter | 500 | sentence | 0 | 30–40 | 1.18–1.38 |
| 10 | **Cuerpo énfasis** (`<b>`) | Archivo | 800 | sentence | 0 | =cuerpo | =cuerpo |
| 11 | **Badge numérico** (círculo) | Archivo Black | 900 | — | 0 | 56–90 | 1.0 |
| 12 | **CTA label** (`My name's` + `ALEX`) | Archivo 700 + Playfair Italic | 700 / 400i | sentence | +0.02em / 0 | 32 + 52 | 1.0 |

**Reglas de uso tipográfico (la firma):**
- **Roman serif = etiqueta** (nombre del beat/regla). **Italic serif = remate emocional** que invita al screenshot. Nunca al revés.
- **Grotesca Black para las palabras-monumento** (una por slide, escala arquitectónica) con tracking muy negativo (letras casi tocándose).
- **Lockup "the + PALABRA":** `the` en grotesca bold pequeña arriba-izquierda, palabra clave en serif Didone gigante debajo. Ancla visual de cada beat/regla.
- **Mezcla inline serif-en-grotesca** para un matiz: `break the <span class="serif-i">rythm</span>`.
- **Énfasis por peso, no por caja.** Las palabras clave del cuerpo van en `<b>` (800), no subrayadas ni en pill.

---

## 4. Grid y safe zones

- **Lienzo:** `1080 × 1350` (4:5). Export retina **2×** (2160 × 2700).
- **Márgenes laterales:** `96px` (rango 90–112px). El header y el texto viven dentro.
- **Margen superior del masthead:** `58–72px` desde el borde.
- **Alineación dominante:** **izquierda, bandera.** Excepciones centradas: cover, slide-tesis y CTA.
- **Columna de cuerpo:** ancho medido 60–70% del útil (línea legible ~40–50 caracteres).
- **Ritmo vertical "sandwich" (interiores):**
  1. Masthead (y≈60px)
  2. Eyebrow numeral **o** badge (y≈8–12%)
  3. Lockup título serif / monumento (y≈15–32%)
  4. Kicker bold (y≈34–42%)
  5. Imagen hero respirando en el centro (full-bleed detrás)
  6. Cuerpo / remate al pie, a veces en **2 columnas enfrentadas** (NOT/YES, Weak/Strong, pregunta/respuesta) (y≈62–90%)
- **Slides "solo texto" (síntesis/bonus):** título gigante top-left, cuerpo en bloques con doble interlínea, **mitad inferior vacía** (aire = confianza).
- **Sin numeración de página, sin flechas →, sin footer, sin barra de progreso.** La consistencia la da el masthead, no adornos.

---

## 5. Catálogo de FURNITURE

### 5.1 Masthead interior (slides 2 → penúltimo) — OBLIGATORIO
Rejilla de 3 columnas justificada a los bordes del área útil:
```
[ JUNE ©2026 ]      [ GROWITHALEX ]      [ CREATIVE STRATEGIST ]
   fecha+©año           handle (1 palabra, sin @)        rol
```
```css
.masthead{position:absolute;top:60px;left:var(--pad);right:var(--pad);
  display:flex;justify-content:space-between;align-items:center;
  font:700 19px/1 var(--grot);letter-spacing:.18em;text-transform:uppercase;
  color:var(--white);}                 /* var(--ink) sobre fondos claros */
.masthead .center{position:absolute;left:50%;transform:translateX(-50%);}
```
El `©año` es el truco editorial que da sensación de "revista coleccionable".

### 5.2 Masthead de COVER (solo portada) — media brand
Clúster centrado con prueba social:
```
GROW WITH ALEX   [▶ YouTube rojo #FF0000]   229K SUBSCRIBERS
```

### 5.3 CTA header (solo cierre) — firma
Dos bloques en esquinas superiores:
```
izq: My name's ALEX          der: Create SMARTER
     (grot 700 + serif italic)     (grot 700 + serif italic)
```

### 5.4 Numeración de progreso — elige UNA convención por carrusel
- **A) Eyebrow numeral + regla** (recomendado): `O N E` deletreado, tracking +0.35em, con línea fina que se extiende ~58% a la derecha.
- **B) Badge circular** (alternativa): círculo tinta sólido Ø92px, número blanco Archivo Black, pegado a la izquierda del título serif.
```css
/* A */
.eyebrow{display:flex;align-items:center;gap:28px;
  font:700 22px/1 var(--grot);letter-spacing:.35em;text-transform:uppercase;color:var(--ink);}
.eyebrow::after{content:"";flex:1 1 58%;height:3px;background:currentColor;}
/* B */
.badge{width:92px;height:92px;border-radius:50%;background:var(--ink);color:var(--white);
  font:900 56px/92px var(--grot);text-align:center;display:inline-block;
  vertical-align:middle;margin-right:20px;}
```

### 5.5 Lockup "the + PALABRA" — ancla de beat/regla
```css
.lockup .the{font:700 60px/0.9 var(--grot);}
.lockup .word{font:500 160px/0.86 var(--serif);letter-spacing:-.01em;display:block;}
```

### 5.6 Firma verbal recurrente
`"Create SMARTER"` aparece como callout y en el CTA — es el sign-off de marca (la propia regla "The Voice" aplicada). Siempre entre comillas tipográficas cuando es cita.

**Tratamiento del handle:** siempre `GROWITHALEX` (una palabra, MAYÚS, sin @) como logotipo tipográfico.

---

## 6. Textura y fondo

- **Grano de película en TODA foto:** `filter: grayscale(1) contrast(1.05)` + overlay de ruido. Look analógico/cinematográfico.
- **Papel prensado** (slides crema/síntesis): color base `--paper` + textura de fibra. Recrear con SVG noise sin assets externos:
```css
.paper{background:var(--paper);position:relative;}
.paper::after{content:"";position:absolute;inset:0;pointer-events:none;
  mix-blend-mode:multiply;opacity:.5;
  background-image:url("data:image/svg+xml;utf8,\
<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'>\
<filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/>\
<feColorMatrix type='saturate' values='0'/></filter>\
<rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");}
```
- **Scrim de legibilidad sobre foto** (nunca caja fea; solo gradiente del propio fondo):
```css
.scrim-top::before{content:"";position:absolute;inset:0;
  background:linear-gradient(180deg,var(--scrim),transparent 42%);}
.scrim-bottom::before{content:"";position:absolute;inset:0;
  background:linear-gradient(0deg,rgba(0,0,0,.75),transparent 45%);}
/* invertir a rgba(230,235,232,.65) para aclarar top en slides claros */
```
- **Viñeta radial en covers:** `radial-gradient(circle at 50% 40%, transparent 40%, #000 100%)`.
- **Gradiente cinematográfico de cover:** `linear-gradient(180deg,#12263A 0%,#062051 24%,#E6A275 55%,#1a0c06 80%,#040301 100%)`.
- **Light-leaks / prisma del CTA:** 2–3 gradientes lineales diagonales (45°) con `mix-blend-mode:screen`, franjas finas `rgba(255,120,40,.5)`, `rgba(90,180,255,.35)`, `rgba(180,120,255,.3)`.
- **Sin grilla de puntos, crosshairs, corner-ticks ni marcas de registro.** La textura es fotográfica/impresa, nunca "blueprint técnico".

---

## 7. Sistema de HERO / imaginería

**Tipo:** foto/render **surrealista cinematográfico generado por IA**, un "mundo" distinto por slide pero con **tratamiento coherente** (grano, viñeta, contraste, atmósfera, un sujeto solitario a escala dramática), donde la imagen es *metáfora visual* del punto del slide. El sujeto se coloca al centro/derecha; el texto ocupa el aire negativo (cielo, niebla, hierba, agua). Integración texto-imagen por gradiente del propio fondo, nunca por caja.

**Prompt plantilla A — Fondo conceptual ("un mundo"):**
```
cinematic surreal editorial photograph, [SUJETO METÁFORA: e.g. lone astronaut
meditating cross-legged on a small planet of wildflowers / man's bald head buried
to the chin in orange desert sand / white horse galloping over a deep-green grass
ocean], single subject, dramatic rim light, shallow depth of field, muted
cinematic color grade, heavy 35mm film grain, strong vignette to near-black
#0B090A in the corners, one warm bermellón #F1531E light accent, generous
negative space in the [sky/upper-left] for text overlay, hyperreal, 4:5 vertical
```

**Prompt plantilla B — Objeto/mockup 3D flotante (cover lead-magnet):**
```
floating 3D magazine-cover mockup tilted -4deg with soft long drop shadow, glossy
editorial cover styled like a fashion magazine, high-contrast serif Didone + heavy
grotesque typography, small numbered badge, palette limited to ink #0B0B0B off-white
#F1F3F0 and bermellón #F1531E accent, studio product render, transparent background
```

**Prompt plantilla C — Retrato de CTA (creador):**
```
warm cinematic frontal portrait of a bearded man in a black hoodie looking at
camera, moody brown-orange key light #7A2E12, diagonal anamorphic prism lens-flare
streaks crossing the frame, shallow DoF, film grain, dark background for white text
overlay, editorial magazine cover energy, 4:5 vertical
```

**Post-proceso común a todos:** `grayscale(1) contrast(1.05)` cuando el "mundo" es B&N, dejando **un solo pop de color** accidental (un aro azul, una capa roja) o el naranja de marca.

---

## 8. Librería de motivos y componentes

### 8.1 Badge circular numerado
```css
.badge{width:92px;height:92px;border-radius:50%;background:var(--ink);color:var(--white);
  font:900 56px/92px var(--grot);text-align:center;}
```

### 8.2 Badge de diagrama (arquitectura, círculo grande blanco)
```css
.badge-diagram{width:250px;height:250px;border-radius:50%;background:var(--white);
  color:var(--ink);display:grid;place-content:center;text-align:center;}
.badge-diagram .label{font:700 44px var(--grot);}
.badge-diagram .num{font:900 90px var(--grot);}
/* uso: Setup 1-2 · Tension 3-5 · Payoff 6 */
```

### 8.3 Highlight box (blanca / negra) — usar con moderación
```css
.hl{border-radius:24px;padding:40px 44px;font:500 34px/1.3 var(--grot);}
.hl--white{background:var(--white);color:var(--ink);}
.hl--dark {background:var(--bg-dark);color:var(--white);}
.hl b{font-weight:800;}
```

### 8.4 Card comparativa NOT / YES
```css
.compare{display:grid;grid-template-columns:1fr 1fr;gap:28px;}
.card{background:var(--white);color:var(--ink);border-radius:24px;padding:34px;}
.card h4{font:900 30px var(--grot);text-transform:uppercase;text-align:center;letter-spacing:.04em;}
.card--no h4{color:var(--ink);} .card--yes h4{color:var(--accent);}
.card p{font:500 32px/1.25 var(--grot);margin-top:16px;}
```

### 8.5 Índice / tabla de contenidos (tick naranja)
```css
.idx{position:relative;background:var(--white);color:var(--ink);
  padding:22px 26px;font:700 30px/1 var(--grot);}
.idx::before{content:"";position:absolute;left:0;top:0;bottom:0;width:9px;background:var(--accent);}
/* grid 2×3 para "The 6 beats" */
```

### 8.6 Bloque Weak / Strong (label italic naranja + divisor)
```css
.ws label{font:italic 500 34px var(--serif);color:var(--accent);}
.ws hr{border:0;height:2px;background:var(--ink);opacity:.15;margin:18px 0;}
```

### 8.7 Subrayado orgánico a mano (ÚNICO gesto — 1 por carrusel máx)
```css
.hand-underline{position:relative;display:inline-block;}
.hand-underline::after{content:"";position:absolute;left:-2%;right:-4%;bottom:-.12em;height:.14em;
  background:var(--organic);border-radius:50%;transform:rotate(-1.2deg);
  /* mejor: SVG path irregular como mask para trazo de pincel real */
  -webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='20'><path d='M2 12 Q80 4 150 10 T298 8' stroke='black' stroke-width='9' fill='none' stroke-linecap='round'/></svg>") center/100% 100% no-repeat;}
```

### 8.8 Regla horizontal editorial (divisor de síntesis)
```css
.rule-hr{height:10px;background:var(--ink);width:640px;margin:24px 0;}
```

### 8.9 Acento inline (palabra naranja + puntuación como diseño)
```css
.accent{color:var(--accent);}
/* puntos y punto-y-coma en bold como remate: re-won.  loops.  once; */
```

**NO usar:** pills rellenas, sombras duras baratas, crosshairs, corner-ticks, líneas técnicas, flechas, gradientes arcoíris de texto. El minimalismo ES el lujo.

---

## 9. Sistema de COPY

**Hook de portada (contrarian + reencuadre):**
`[creencia común que la audiencia ya cree/hace] → [giro que la voltea]`.
Ej.: *"You built the system. Now build the WORLD."* · *"attention isn't won — it's re-won."* · *"Most carousels don't flop because the idea was bad. They flop because they were written like a list."*
Título visual reducido a 3 palabras; subtítulo con beneficio emocional.

**Estructura de slides (arquetipo):**
`Cover (promesa + prueba social) → Tesis/Setup (a veces con índice) → Mecanismo/dolor → 3–6 pasos NOMBRADOS con metáfora coherente → Síntesis (slide papel, solo texto) → CTA`.
Cada paso = **etiqueta serif ("the X")** → **regla en 1 frase bold (kicker)** → **mecánica/ejemplo (cuerpo)** → **remate italic serif citable**. Descendente de abstracto a práctico.

**Metáfora rectora coherente** que da cohesión y memorabilidad (cine/mundo: Frame·Set·Voice·Cast·Loop·Moat / beats: Cold Open·Mirror·Spine·Rhythm·Turn·Payoff). El propio carrusel **demuestra su tesis** en la ejecución (meta-coherencia).

**Voz y tono:** declarativo, aforístico, de estratega. Segunda persona. Imperativos "Stop X. Start Y." Frases cortas y sentenciosas ("A world is." · "Vary it or they drop." · "One that closes is a funnel."). Paralelismo con clímax ("A palette isn't a brand. A system isn't either. A world is."). Cero relleno.

**Patrón de CTA (ManyChat/DM):** `comment [PALABRA-GATILLO]` (en naranja, monumento) `and I'll send you [recurso concreto empaquetado]` ("the 5-layer checklist" / "on one page" / "the one-page cheat sheet"). Contrapone CTA débil ("follow for more") vs fuerte (comment→DM), **enseñando la técnica mientras la ejecuta**. Cierra con firma `My name's ALEX / Create SMARTER`.

**Relación título/subtítulo/cuerpo:** título serif (concepto abstracto) → kicker bold (traducción literal accionable) → cuerpo (el cómo + ejemplo con números concretos) → italic serif (frase para recordar/screenshot).

---

## 10. Receta HTML/CSS completa

Punto de partida real, compatible con pipeline carrusel-studio (lienzo 1080×1350, export retina 2×). Standalone, fuentes embebibles vía Google Fonts.

```html
<!-- Un <section class="slide"> por lámina. Renderizar cada uno a PNG 2160×2700. -->
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500;1,600&family=Archivo:wght@400;500;700;900&display=swap');

:root{
  --accent:#F1531E; --ink:#0B0B0B; --white:#F1F3F0;
  --bg-dark:#0B090A; --paper:#DCD3C2; --paper-grey:#EBEAE7; --light:#EEEEEE;
  --organic:#2E3A1E; --navy:#12263A; --scrim:rgba(0,0,0,.65);
  --serif:'Playfair Display','Fraunces',serif;
  --grot:'Archivo','Inter',system-ui,sans-serif;
  --pad:96px;
}
*{margin:0;box-sizing:border-box;}
.stage{ /* wrapper para export retina: escala visual sin tocar el layout */
  width:1080px;height:1350px; }
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;
  background:var(--bg-dark);color:var(--white);
  font-family:var(--grot);-webkit-font-smoothing:antialiased;}
.slide--paper{background:var(--paper);color:var(--ink);}
.slide--light{background:var(--light);color:var(--ink);}

/* ——— fondo hero + scrims ——— */
.hero{position:absolute;inset:0;object-fit:cover;z-index:0;
  filter:grayscale(1) contrast(1.05);}
.hero-scrim{position:absolute;inset:0;z-index:1;pointer-events:none;
  background:linear-gradient(180deg,var(--scrim),transparent 42%),
             linear-gradient(0deg,rgba(0,0,0,.75),transparent 45%);}
.content{position:relative;z-index:2;height:100%;padding:0 var(--pad);}

/* ——— masthead ——— */
.masthead{position:absolute;top:60px;left:var(--pad);right:var(--pad);z-index:3;
  display:flex;justify-content:space-between;align-items:center;
  font:700 19px/1 var(--grot);letter-spacing:.18em;text-transform:uppercase;color:inherit;}
.masthead .c{position:absolute;left:50%;transform:translateX(-50%);}

/* ——— eyebrow numeral + regla ——— */
.eyebrow{display:flex;align-items:center;gap:28px;
  font:700 22px/1 var(--grot);letter-spacing:.35em;text-transform:uppercase;color:inherit;}
.eyebrow::after{content:"";flex:1 1 58%;height:3px;background:currentColor;}

/* ——— badge ——— */
.badge{width:92px;height:92px;border-radius:50%;background:var(--ink);color:var(--white);
  font:900 56px/92px var(--grot);text-align:center;display:inline-block;vertical-align:middle;margin-right:20px;}

/* ——— tipografía display ——— */
.serif-mono{font:600 200px/0.90 var(--serif);letter-spacing:-.005em;}
.rule-title{font:400 150px/0.92 var(--serif);letter-spacing:-.01em;}
.serif-i{font-style:italic;font-weight:500;font-family:var(--serif);}
.mono{font:900 200px/0.86 var(--grot);letter-spacing:-.04em;text-transform:uppercase;color:var(--accent);}
.lockup .the{font:700 60px/0.9 var(--grot);display:block;}
.lockup .word{font:500 160px/0.86 var(--serif);letter-spacing:-.01em;display:block;}

/* ——— texto de apoyo ——— */
.kicker{font:700 46px/1.05 var(--grot);letter-spacing:-.01em;margin-top:26px;}
.body{font:500 38px/1.24 var(--grot);max-width:70%;}
.body b{font-weight:800;}
.accent{color:var(--accent);}

/* ——— componentes ——— */
.compare{display:grid;grid-template-columns:1fr 1fr;gap:28px;}
.card{background:var(--white);color:var(--ink);border-radius:24px;padding:34px;}
.card h4{font:900 30px var(--grot);text-transform:uppercase;text-align:center;letter-spacing:.04em;}
.card--yes h4{color:var(--accent);}
.card p{font:500 32px/1.25 var(--grot);margin-top:16px;}
.hl{border-radius:24px;padding:40px 44px;font:500 34px/1.3 var(--grot);}
.hl--white{background:var(--white);color:var(--ink);} .hl--dark{background:var(--bg-dark);color:var(--white);}
.idx{position:relative;background:var(--white);color:var(--ink);padding:22px 26px;font:700 30px/1 var(--grot);}
.idx::before{content:"";position:absolute;left:0;top:0;bottom:0;width:9px;background:var(--accent);}

/* ——— gesto orgánico (1 uso) ——— */
.hand{position:relative;display:inline-block;}
.hand::after{content:"";position:absolute;left:-2%;right:-4%;bottom:-.14em;height:.16em;background:var(--organic);
  -webkit-mask:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='20'><path d='M2 12 Q80 4 150 10 T298 8' stroke='black' stroke-width='9' fill='none' stroke-linecap='round'/></svg>") center/100% 100% no-repeat;}

/* ——— papel / grano ——— */
.slide--paper::after{content:"";position:absolute;inset:0;z-index:1;pointer-events:none;
  mix-blend-mode:multiply;opacity:.5;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/><feColorMatrix type='saturate' values='0'/></filter><rect width='100%25' height='100%25' filter='url(%23n)'/></svg>");}

/* ——— CTA light-leaks ——— */
.leaks{position:absolute;inset:0;z-index:1;pointer-events:none;mix-blend-mode:screen;
  background:
    linear-gradient(45deg,transparent 40%,rgba(255,120,40,.5) 50%,transparent 60%),
    linear-gradient(45deg,transparent 55%,rgba(90,180,255,.35) 62%,transparent 70%);}
</style>

<!-- ═══════ EJEMPLO: slide de regla/beat (interior) ═══════ -->
<div class="stage">
  <section class="slide">
    <img class="hero" src="world-03.jpg" alt="">
    <div class="hero-scrim"></div>

    <header class="masthead">
      <span>JUNE ©2026</span>
      <span class="c">GROWITHALEX</span>
      <span>CREATIVE STRATEGIST</span>
    </header>

    <div class="content" style="display:flex;flex-direction:column;justify-content:flex-start;padding-top:230px;">
      <div class="eyebrow">O&nbsp;N&nbsp;E</div>

      <div class="lockup" style="margin-top:40px;">
        <span class="the">the</span>
        <span class="word">Cold Open</span>
      </div>

      <p class="kicker" style="margin-top:34px;">
        Open at the <b>most interesting moment</b>. Then back up.
      </p>

      <div style="margin-top:auto;padding-bottom:120px;">
        <div class="compare">
          <div class="card card--no"><h4>Not</h4>
            <p>"I want to talk about storytelling."</p></div>
          <div class="card card--yes"><h4>Yes</h4>
            <p>"I deleted 40,000 followers on purpose."</p></div>
        </div>
        <p class="body" style="max-width:100%;margin-top:34px;color:var(--white);font-weight:700;">
          Your first slide isn't a title. It's the <span class="accent">cliff edge.</span>
        </p>
      </div>
    </div>
  </section>
</div>
```

**Notas de export retina 2×** (pipeline carrusel-studio):
- No escalar el DOM: renderizar el `.slide` de 1080×1350 con `deviceScaleFactor: 2` (Puppeteer/Playwright `screenshot`) o `html2canvas({scale:2})`. Los tamaños px del sistema ya están calibrados para 1080 y quedan nítidos a 2160×2700.
- Un archivo por slide o un `.stage` por slide con `page.$(".slide").screenshot()`.
- Precargar fuentes: `await document.fonts.ready` antes de capturar (evita FOUT en el PNG).

---

## 11. Checklist "se ve premium"

1. **¿Un solo acento naranja?** Nada más lleva color. Si hay un segundo color de marca, elimínalo.
2. **¿El naranja toca solo 1–2 palabras** (la que resume el slide) y ≤8% del área? Si "grita", redúcelo.
3. **¿Duelo tipográfico presente?** Serif Didone (Playfair) para héroe/etiqueta + grotesca Black (Archivo) para monumento/funcional. Sin una tercera fuente.
4. **¿El italic serif se reserva para la frase citable** y no para etiquetas? Roman = etiqueta, italic = remate.
5. **¿Énfasis por peso (`<b>`), no por subrayadores ni pills?** Cero highlighters baratos.
6. **¿Masthead idéntico** (fecha ©año · handle · rol) en todos los interiores, dentro del margen de 96px?
7. **¿Una sola convención de progreso** (eyebrow numeral O badge, no ambas mezcladas)?
8. **¿Cada slide es un "mundo" cinematográfico** con mismo grano/viñeta/atmósfera, integrado por gradiente y no por caja?
9. **¿Aire negativo generoso?** El texto ocupa <70% de la altura; el slide de síntesis deja la mitad inferior vacía.
10. **¿Escala de contraste brutal** entre la palabra-monumento (155–230px) y el masthead (19–22px)?
11. **¿Máximo UN gesto orgánico** (trazo a mano) en todo el carrusel? Ni cero (frío) ni dos (ruidoso).
12. **¿El carrusel demuestra su propia tesis** (meta-coherencia) y cierra con `comment [PALABRA]` + firma `Create SMARTER`?