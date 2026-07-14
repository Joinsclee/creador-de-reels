# Sistema Visual — Carruseles de Cristhian Fonseca

> El estilo oficial y reproducible para **todos** los carruseles de Cristhian.
> Marca personal de **IA para negocio / automatización de contenido** (español).
> Modo **CLARO**, acabado premium. Se rotan 3 modos visuales para testear conversión.

---

## 0. Identidad y reglas de marca

| | |
|---|---|
| **Nombre / wordmark** | `CRISTHIAN FONSECA` |
| **Instagram** | `@cristhianfonseca.jc` |
| **YouTube** | `Cristhian Fonseca` |
| **Rol / bajada** | `Sistemas de contenido · IA` |
| **Nicho** | IA para negocio: automatización de contenido, sistemas, procesos, datos |
| **Tono** | Directo, mentor, cercano, aforístico. Segunda persona ("tú"). Frases cortas y citables. Cero relleno. |

**Regla de CTA (importante):** los carruseles invitan a **SEGUIR en Instagram** y **SUSCRIBIRSE en YouTube**.
NO usamos el clásico "comenta una palabra". El cierre siempre es una **tarjeta de perfil** con dos botones
(Seguir · Suscribirte) + una promesa de valor recurrente ("cada semana desgloso el sistema completo").

---

## 1. Tokens de color (fijos en los 3 modos)

```css
--ink:    #211B14   /* tinta cálida — NUNCA #000 */
--paper:  #F1EBDE   /* crema papel (fondo modos A y B) */
--paper2: #F4F0E8   /* crema claro (fondo modo C) */
--acc:    #E1522A   /* CORAL — acento ÚNICO (guiño a sus gafas naranjas) */
--accd:   #B23C18   /* sombra del coral */
--line:   #CEC5B3   /* keylines, grillas */
--mute:   #8B8168   /* texto secundario; para labels chicos usar #6E6552 (más contraste) */
--card:   #FCFAF5   /* superficie de tarjetas (modo C) */
```

**Disciplina del acento (lo que da el look premium):** un **solo** acento coral, toca **1–2 palabras por slide**
(la que resume la idea) + la furniture. Todo lo demás es neutro. Proporción ≈ 70% neutro · 25% evidencia/textura · 5% coral.
Nunca `#000` ni `#FFF` puros. Siempre hay textura sutil (grano SVG + grilla).

---

## 2. Tipografías (Google Fonts, vía @import)

- **Fraunces** — serif display de alto contraste (roman + italic). *Modo A.*
- **Archivo** / **Archivo Black (900)** — grotesca. Cuerpo y titulares modo A/C.
- **Anton** — grotesca condensada MAYÚS, titulares monumento. *Modo B.*
- **Oswald** — condensada para kickers/labels. *Modo B.*
- **Inter** — cuerpo neutro legible. *Modos B/C.*
- **JetBrains Mono** — mono técnica: mastheads, eyebrows, chips, specs, tickets.

Contraste de escala **brutal**: monumento 120–210px vs labels/mono 18–24px. Énfasis por **peso** (`<b>`), nunca por subrayador/highlighter.

---

## 3. Los 3 modos (se rotan y se testean)

| Modo | Piel | Tipografía | Cuándo usarlo |
|---|---|---|---|
| **A · Editorial** | Papel crema + grilla suave, serif de revista | Fraunces × Archivo × mono | Tono cálido, autoridad, storytelling, mensajes atemporales |
| **B · Blueprint / Spec** | Hoja de ingeniería: grilla + marco con crosshairs + marcas de registro, **data-viz bespoke** | Anton × Oswald × mono × Inter | **Datos, sistemas, procesos, impacto.** El de mayor fuerza de parada (recomendado para "IA para negocio") |
| **C · UI / Product** | Tarjetas off-white tipo app + chip de avatar + contador/puntos | Archivo 900 dos tonos × Inter × mono | Máxima **claridad móvil** y CTA tipo tarjeta de perfil muy creíble; didáctico |

> Regla: se elige el modo por el **mensaje**, no por gusto. Datos/sistema → B. Enseñar paso a paso → C. Editorial/marca → A.

---

## 4. Anatomía del slide (furniture — idéntica en todo el carrusel)

- **Masthead / header:** wordmark `CRISTHIAN FONSECA` + rol + `@cristhianfonseca.jc`. (Modo C: chip con avatar).
- **Eyebrow:** etiqueta mono en coral (la sección del slide).
- **Monumento:** el titular grande (1 idea).
- **Evidencia bespoke:** cada afirmación con su prueba visual (gráfico, diagrama de flujo, tarjetas, spec). Nunca solo texto.
- **Remate citable:** frase corta screenshoteable al pie.
- **Pie / paginación:** `n / NN` + indicador (puntos o ticks) + `Desliza →` (último slide: `Sígueme →`).

**Arco narrativo estándar del carrusel:**
`Portada (hook) → Insight/regla (con dato) → Mecanismo → Comparación/prueba → Proceso → Framework → Resultado → Urgencia → CTA seguir`.

---

## 5. Especificaciones técnicas

- **Lienzo:** 1080 × 1350 (4:5). **Export retina 2×:** 2160 × 2700.
- **Safe zone:** nada crítico a < 72–96px del borde. Aire negativo generoso (texto < 70% de altura).
- **Fuentes:** `@import` de Google Fonts (hay internet en el render). Grano por SVG noise inline.

---

## 6. Pipeline de producción (reproducible, solo con Google Chrome)

Cada carrusel vive en `Cristhian/Carruseles/<slug>/` con:
```
build.py       → Modo A (Editorial)     render/A-*.html → slides/A-*.png
b_build.py     → Modo B (Blueprint)     render/B-*.html → slides/B-*.png
build_c.py     → Modo C (UI)            render/C-*.html → slides/C-*.png
assets/        → retrato para el CTA (cristhian.jpg) y otros
slides/        → PNGs finales 2160×2700 (organizados por Modo-X-Nombre/)
```

Los 3 scripts comparten **tokens + @import de fuentes + copy**; solo cambia la "piel". El copy va como datos;
para un tema nuevo se cambia el texto manteniendo tokens y furniture.

**Comando de render (Chrome headless, retina 2×):**
```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-sandbox \
  --allow-file-access-from-files --force-device-scale-factor=2 \
  --window-size=1080,1350 --virtual-time-budget=20000 \
  --screenshot="slides/B-1.png" "file://$PWD/render/B-1.html"
```
Verificar dimensiones: `sips -g pixelWidth -g pixelHeight slides/B-1.png` → debe ser 2160×2700.

**Referencias visuales** de las que se destiló el craft: `Cristhian/Ejemplos/` (emanuelmdzz, start.ex, charliehills, shisharma).

---

## 7. Cómo crear un carrusel nuevo (checklist)

1. **Fuente:** parte del video/idea (si es video, transcribir y extraer el framework).
2. **Copy:** escribe el arco (§4) — 1 idea por slide, hook fuerte, remate citable, CTA de **seguir/suscribir**.
3. **Modo:** elige A/B/C según el mensaje (§3). Para testear, produce 2 modos.
4. **Build:** copia una carpeta de carrusel existente como plantilla, cambia el copy en el/los script(s), corre `python3 <script>.py`.
5. **Render + QA:** renderiza a PNG 2×, **abre cada PNG** y revisa overflow, márgenes, contraste, un solo acento coral.
6. **Entrega:** PNGs en `slides/Modo-X-Nombre/01..NN.png` (suben a IG en orden por nombre) + caption con CTA de seguir.

---

## Checklist "¿se ve premium?"
Un solo acento coral · negro/blanco no puros · salto de escala brutal · énfasis por peso (no highlighter) ·
furniture idéntica en todos los slides · aire negativo · cada claim con evidencia propia · textura/grano ·
remate citable · CTA de **seguir/suscribir** (no "comenta una palabra").
