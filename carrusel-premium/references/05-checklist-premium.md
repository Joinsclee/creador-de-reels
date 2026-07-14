# Checklist de calidad premium

Valida el carrusel antes de entregar. Se divide en: (A) craft premium universal, (B) marca propia,
(C) técnico. Si algo falla, no está listo.

## A. Craft premium (universal — de 00-principios-premium.md)

- [ ] **Un solo acento.** Ningún segundo color de marca compite. El acento toca 1-2 palabras/slide y ≤~10% del área.
- [ ] **Nada de `#000` ni `#FFF` puros.** Tinta cálida/fría y hueso.
- [ ] **Salto de escala brutal:** monumento 130-230px vs label/masthead 18-26px.
- [ ] **Máx 2-3 familias tipográficas.** Roles inconfundibles (display de carácter + cuerpo neutro).
- [ ] **Énfasis por peso (`<b>`)**, cero highlighters/pills de colores.
- [ ] **Furniture idéntica** en todos los interiores (masthead o frame+crosshairs+tab).
- [ ] **Aire negativo:** el texto ocupa <70% de la altura; slide de síntesis con mitad vacía.
- [ ] **Cada claim con evidencia bespoke** (card, gráfico, mockup, foto-metáfora).
- [ ] **Textura presente** (grano/papel/grilla/viñeta) — nada de plano digital liso.
- [ ] **Máximo UN gesto orgánico** a mano en todo el carrusel.
- [ ] **Remate citable** por beat; el carrusel demuestra su propia tesis.

## B. Marca propia (de 03-branding-propio.md)

- [ ] Los tokens del `:root` son los **del cliente** (no los naranja/crema de referencia).
- [ ] La tipografía es la **de la marca** (o el kit recomendado en su brand kit) con fallbacks.
- [ ] El **acento** es el color vivo de la marca y **pasa contraste** sobre sus fondos.
- [ ] El **handle, logo y firma** son los del cliente (no los del referente).
- [ ] El **hero** es del sector del cliente (p.ej. arquitectura inmobiliaria), no el sujeto del referente.
- [ ] No queda **nada idiosincrático** del creador original (mascota, nombre, tema, eslogan).
- [ ] Respeta los **anti-patrones** del brand kit (para inmobiliario: sin cliché de llaves/apretón/casita icono).

## C. Técnico (de 00-principios-premium.md §10 y pipeline carrusel-studio)

- [ ] Lienzo **1080×1350** por slide; export **2×** → 2160×2700.
- [ ] **Fuentes embebidas** (base64) — el HTML no depende de red; pesa razonablemente (>200-400 KB si hay fuentes).
- [ ] `document.fonts.ready` antes de capturar (sin FOUT en el PNG).
- [ ] Safe zone lateral 72-96px; nada crítico al borde. Portada legible si Instagram la recorta.
- [ ] Barras/botones de UI ocultos antes del screenshot.
- [ ] Hero con **espacio negativo** real donde va el texto; integración por gradiente, no por caja fea.
- [ ] Numeración/masthead consistentes; `z-index` de textura por encima de todo.

## Test final de 10 segundos

Mira el carrusel al tamaño de un feed: **¿parece de una marca establecida y cara, o parece un post
más?** Si dudas, casi siempre es por: demasiado color, poca escala de contraste, o falta de aire.
