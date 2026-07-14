# Imágenes hero "wow" con `imagegen` (el mayor multiplicador de premium)

> **Todo se vende por los ojos.** La imagen hero es lo que frena el scroll y hace que la persona se
> quede a leer. Este es el pilar nº1 del skill: generar visuales tan impactantes que, solo con verlos,
> el usuario se detenga. Ver también el principio 0 en [`00-principios-premium.md`](00-principios-premium.md).

## Regla de densidad de imagen

Define al inicio cuántos slides son **image-led** (imagen a sangre + texto encima) vs **breather**
(papel/tipográfico). Por defecto (modo *premium-visual*):

- **Portada:** imagen hero espectacular, siempre.
- **Interiores:** 50-70% image-led; 1-2 breather para dar ritmo.
- **CTA:** imagen atmosférica de fondo (o breather con acento fuerte).

Cada imagen es **única, generada a medida** y coherente con las demás (misma luz, grano, mood, paleta).

## Cómo se generan aquí: Codex `image_gen` (verificado)

El skill `imagegen` usa el tool integrado `image_gen`. En este entorno se ejecuta **a través de Codex CLI**
(autenticado por login de ChatGPT — el CLI `scripts/image_gen.py` NO sirve aquí porque exige `OPENAI_API_KEY`).
Receta que funciona (sandbox con escritura, sin desactivar seguridad):

```bash
cd "<carpeta del carrusel>"
codex exec --sandbox workspace-write --skip-git-repo-check -o /tmp/img.log \
  "Usa tu herramienta integrada image_gen para GENERAR UNA imagen (usa el tool directamente, no escribas código).
   Formato vertical 4:5. Mueve el PNG final a './assets/hero-NN.png'.
   Imagen: <PROMPT DE ART DIRECTION>."
```

- Genera **una imagen por llamada**; para varias, lanza varias en paralelo (background).
- Pide **fondo transparente** cuando el hero es un objeto/recorte que compondrás sobre el papel del slide.
- Puedes adjuntarle **imágenes de referencia** (incluso carruseles top o fotos reales de la marca) para fijar estilo/mood.
- El tool guarda en `~/.codex/generated_images/`; por eso instruimos que **mueva** el PNG a la carpeta del carrusel.
- Si necesitas exactitud de marca, mete los **HEX** en el prompt.

## Anatomía de un prompt "wow" (art direction, no descripción plana)

Un prompt premium tiene **7 capas**. Cuantas más controles, más impacta:

1. **Tipo + medio:** `cinematic editorial photograph` · `hyperreal 3D product render` · `macro photograph` · `aerial/architectural shot`.
2. **Sujeto potente:** un solo héroe claro y evocador (no una escena dispersa).
3. **Luz dramática:** `golden hour rim light` · `single window light, deep shadows` · `chiaroscuro` · `soft studio key + ambient occlusion`.
4. **Materialidad y textura:** superficies ricas (madera, piedra, lino, vapor, agua, metal cepillado, cristal ámbar) — la textura es lo que se siente "caro".
5. **Composición + profundidad:** `shallow depth of field`, `bokeh`, primer plano/fondo, `negative space en [zona] para el texto`.
6. **Color grade + acabado:** `muted cinematic grade`, `35mm film grain`, la **paleta de la marca** en HEX, `vignette`.
7. **Emoción/mood + límites:** `slow-living / aspirational / dramatic`, y negativos: `no text, no watermark, no people` (o sí, según el caso).

**Formato base rellenable:**
```
[tipo/medio], [sujeto héroe], [luz dramática], [materialidad/textura rica],
[composición: shallow DoF + negative space en la zona X para el texto],
[color grade + film grain], palette [HEX marca], [mood], no text, no watermark.
4:5 vertical.
```

## El "espacio para el texto" es parte del prompt

Siempre reserva **aire negativo** donde irá el copy (`generous empty negative space in the upper/left area
for text overlay`). Así el texto respira sobre la imagen sin pelear con el sujeto. Coloca el sujeto a un
lado/abajo y el vacío arriba, o viceversa según el layout.

## Coloca el texto DONDE está el aire (scrim direccional)

Regla aprendida en producción: **el texto va donde la imagen dejó el vacío**, y se oscurece solo esa zona
con un **scrim direccional** (no una caja fea). Empareja el aire de la imagen con el scrim y el anclaje:

| Aire negativo de la imagen | Scrim | Anclaje del texto |
|---|---|---|
| Arriba | `.scrim-t` (gradiente oscuro desde arriba) | `justify-content:flex-start` (texto arriba) |
| Abajo | `.scrim-b` | `justify-content:flex-end` (texto abajo) |
| Izquierda | `.scrim-l` | `justify-content:center`, texto a la izquierda |

Reglas de legibilidad sobre foto:
- Texto en **hueso/off-white** (nunca `#FFF` puro); el acento (dorado/etc.) para 1 palabra.
- Scrim suficiente para contraste ≥ ~4.5:1 en el cuerpo, pero **degradado** (que se vea la foto en el resto).
- **Grano por encima de la foto** (z-index alto) para unificar textura.
- Si la imagen no dejó aire, **regénerala** pidiéndolo — no metas una caja opaca.

Los scrims direccionales y el orden de capas están implementados en
[`../assets/build-template.py`](../assets/build-template.py) y explicados en
[`06-produccion-y-render.md`](06-produccion-y-render.md).

## Coherencia entre slides (mismo "mundo")

Aunque el sujeto cambie por slide, mantén **idéntico** el tratamiento: misma luz, mismo grano, misma
paleta, mismo grade. Truco: escribe un "recipe" fijo (luz + grano + grade + paleta) y solo cambia el
sujeto+composición por slide. Genera todas con el mismo recipe.

## Plantillas por estilo (ejemplos, adaptar sujeto + HEX de marca)

**EDITORIAL — foto cinematográfica (ej. inmobiliario / lifestyle / artesanal):**
```
cinematic editorial photograph, [sunlit modern living room with floor-to-ceiling windows and
long shadows / artisan hands shaping soap on a rustic table / a lone house on a green hill under
dramatic clouds], golden-hour rim light, rich materials (wood, linen, stone), shallow depth of
field, generous empty negative space in the upper area for text, muted cinematic grade + 35mm film
grain, palette [<<--ink>>] [<<--paper>>] [<<--accent>>], slow-living aspirational mood,
no text, no watermark. 4:5 vertical.
```

**BLUEPRINT — objeto/3D hiperreal (ej. producto / tech / datos):**
```
hyperreal isometric 3D render, [hero object of the sector], matte clay + brushed metal in
[<<--accent>>] and warm greys, single neon glow accent, dramatic studio key light, ambient
occlusion, soft cast shadow on a blueprint floor, shallow DoF, cream [<<--paper>>] or transparent
background, 8-bit clean high detail, no text. 4:5 vertical.
```

**Macro de textura (breather con impacto):**
```
extreme macro photograph of [texture: soap lather / cut stone / fabric weave / water droplets],
dramatic side light, ultra-rich detail, shallow DoF, muted grade + film grain, palette [HEX marca],
no text. 4:5 vertical.
```

## Después de generar (calidad)

- **Aplica el Test WOW:** ¿solo la imagen me detiene? Si no, regenera más ambiciosa (más luz/drama/textura), no la tapes con texto.
- Revisa "look IA evidente" (manos/caras/reflejos raros) → regenera o edita.
- Verifica que el **aire negativo** esté donde va el texto y que la **paleta** cuadre.
- Recorta con fondo transparente si va como objeto sobre el papel.
- Guarda en la carpeta del carrusel (`assets/`) y referencia la ruta en el HTML.
- Al renderizar con Chrome/Playwright para `<img>` locales, usa `--allow-file-access-from-files` y deja la
  foto **por encima** de cualquier capa de fallback (z-index) para que no la tape.
