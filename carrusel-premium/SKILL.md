---
name: carrusel-premium
description: >-
  Sistema de diseño para producir carruseles de Instagram con acabado PREMIUM de alto
  valor — al nivel de los mejores creadores. Codifica dos sistemas visuales de referencia
  (ESTILO EDITORIAL: serif display de alto contraste + grotesca, fondos IA cinematográficos,
  masthead de revista; y ESTILO BLUEPRINT/SPEC-SHEET: grotesca ultra-condensada, papel con
  grilla y marcas de registro, render 3D, cards de datos) con tokens, tipografía, "furniture",
  recetas HTML/CSS reproducibles y prompts para generar los visuales hero con el skill de
  imágenes. NO es para clonar: toma el CRAFT premium y lo re-viste con la marca propia del
  cliente (tipografía, colores e identidad). Úsalo SIEMPRE que pidan un carrusel que se vea
  "premium", "top", "de alto valor", "profesional", "como los mejores", "estilo revista/editorial",
  "estilo técnico/blueprint", o que mencionen: diseño premium de carrusel, carrusel de agencia,
  apariencia visual top, upgrade visual de carrusel, carrusel de marca personal premium. Encadena
  con carrusel-guionista (copy) y usa el brand kit del cliente para aplicar su identidad.
---

# Carrusel Premium — sistema de diseño de alto valor

Convierte a Claude en un **director de arte senior** que produce carruseles de Instagram con el
acabado de los mejores creadores del mundo. No inventa el look desde cero: parte de **dos sistemas
visuales de referencia destilados de creadores top** y los **re-viste con la marca del cliente**.

## Principio rector (léelo primero)

> **NO es copiar. Es reproducir el CRAFT premium con identidad propia.**

Los dos estilos que trae este skill (Editorial y Blueprint) vienen con una paleta y una tipografía
de *referencia* (el look de los creadores originales). **Ese look NO es el entregable.** El
entregable es un carrusel que:

1. **Conserva la ESTRUCTURA y el CRAFT premium** — los contrastes tipográficos brutales, la
   restricción cromática (un solo acento), la "furniture" consistente, el aire negativo generoso,
   el énfasis por peso, la evidencia bespoke por afirmación, la textura (nada de plano digital).
2. **Reemplaza la piel por la marca del cliente** — su tipografía, sus colores, su identidad
   (ver [`references/03-branding-propio.md`](references/03-branding-propio.md)). Para JoinsClee
   inmobiliario, sus tokens salen de `branding/BRAND-KIT-JOINSCLY.md`.

El resultado se **inspira** en esos carruseles top, pero es **una pieza original de la marca**, no un clon.

## Los dos estilos disponibles

| | **ESTILO EDITORIAL** | **ESTILO BLUEPRINT / SPEC-SHEET** |
|---|---|---|
| Sensación | Revista de lujo, cinematográfico, atemporal | Hoja de ingeniería / print-shop riso, técnico, con carácter |
| Tipografía ref. | Serif Didone (Playfair) × grotesca Black (Archivo) | Grotesca ultra-condensada (Anton) + mono técnica (JetBrains Mono) + Inter |
| Fondo ref. | Foto/IA cinematográfica, near-black o papel crema | Papel crema con grilla + marcas de registro (crosshairs) |
| Hero | "Mundo" surrealista por slide (foto IA) | Mascota/objeto 3D + mockups de evidencia |
| Acento ref. | Un naranja bermellón, 1-2 palabras por slide | Un naranja quemado + "furniture" de plano |
| Ideal para | Marca personal, autoridad, lifestyle premium, storytelling | Producto/tech, "sistemas", datos, catálogos, how-to |
| Spec completa | [`references/01-estilo-editorial.md`](references/01-estilo-editorial.md) | [`references/02-estilo-blueprint.md`](references/02-estilo-blueprint.md) |

> Ambos son premium; se elige por el mensaje y la marca. Un inmobiliario aspiracional suele
> encajar en **Editorial**; uno de datos de mercado / "sistema de inversión" puede ir en **Blueprint**.
> Nada impide crear un tercer estilo derivado; estos son la base.

## Cuándo usar / no usar

**Usar** cuando el objetivo es que el carrusel se vea premium/top/de alto valor, o cuando el
usuario admira un estilo así y quiere producir con su propia marca.

**No usar** para: escribir el copy (eso es [carrusel-guionista](../carrusel-guionista)), definir la
identidad de marca (eso es [brand-kit-builder-clee](../brand-kit-builder-clee)), o un carrusel
"estándar" sin exigencia premium (para eso basta [carrusel-studio](../carrusel-studio)).

## Cómo encaja con los otros skills

```
carrusel-guionista        →  carrusel-premium (este)         →  render 2× (pipeline carrusel-studio)
(COPY: hooks, estructura,     (DISEÑO PREMIUM: elige estilo,     (HTML → PNG 2160×2700 con
 CTA, brief)                   aplica tokens de marca,            Playwright/headless)
                               genera hero con imagegen,
                               arma el HTML)
        ▲                                 ▲
   brand-kit del cliente ─────────────────┘   (tokens: color, tipografía, logo, voz)
   (BRAND-KIT-JOINSCLY.md)
```

- **Entrada de copy:** idealmente un brief de `carrusel-guionista` (doble hook, estructura, CTA).
  Si no hay, primero consíguelo o escríbelo.
- **Entrada de marca:** los tokens del brand kit del cliente. Sin marca definida (caso JoinsCly hoy),
  se puede pilotar con el look de referencia o con la marca de otro proyecto **solo como prueba**.
- **Salida:** HTML standalone (fuentes embebidas) + PNGs retina 2× (1080×1350 → 2160×2700), usando
  el mismo pipeline de export de `carrusel-studio`.

## Generar los visuales hero con `imagegen` (skill ya instalado)

Lo que hace que estos carruseles se vean de alto valor son sus **imágenes hero** (fotos IA
cinematográficas, objetos 3D renderizados, mockups, texturas). Para crearlas usa el skill
**`imagegen`** (generación de imágenes de Claude Code, modo integrado `image_gen`, sin API key).
Puedes pasarle imágenes de referencia (incluso estos mismos carruseles), pedir **fondo transparente**
para recortes que se integren en el HTML, y guiarlo con la **paleta de la marca**. Prompts listos por
estilo en [`references/04-imagegen-hero-visuals.md`](references/04-imagegen-hero-visuals.md).

## Workflow (8 pasos)

1. **Copy listo.** Toma el brief de `carrusel-guionista` (o escríbelo). Necesitas: hook de portada,
   rol de cada slide, cuerpo, CTA.
2. **Elige el estilo** (Editorial o Blueprint) según mensaje + marca. Justifícalo en 1 frase.
3. **Carga los tokens de marca** del brand kit (color, tipografía, logo, voz). Mapea marca → variables
   del estilo con [`references/03-branding-propio.md`](references/03-branding-propio.md). Si un color
   de marca no encaja con el rol de "acento único", resuelve según esa guía.
4. **Aplica los principios premium** de [`references/00-principios-premium.md`](references/00-principios-premium.md)
   (son universales, independientes del estilo).
5. **Genera los visuales hero "wow" con `imagegen`** — este es el mayor multiplicador de premium
   (*todo entra por los ojos*). No solo la portada: haz **image-led el 50-70% de los slides** con
   imágenes a sangre + texto encima, dejando 1-2 breather tipográficos para el ritmo. Aplica el
   **Test WOW** (¿solo la imagen me detiene?) a cada hero. Paleta de marca en el prompt. Detalle y
   receta de generación (Codex) en [`references/04-imagegen-hero-visuals.md`](references/04-imagegen-hero-visuals.md).
6. **Arma el HTML** con el motor [`assets/build-template.py`](assets/build-template.py) (o las plantillas
   [`template-editorial.html`](assets/template-editorial.html) / [`template-blueprint.html`](assets/template-blueprint.html)):
   reemplaza los tokens del `:root` por los de la marca, coloca el texto donde la imagen dejó el aire
   (scrim direccional), monta cada slide como `<section class="slide">`.
7. **Renderiza a PNG 2×** siguiendo [`references/06-produccion-y-render.md`](references/06-produccion-y-render.md)
   (Chrome headless `--force-device-scale-factor=2 --allow-file-access-from-files --virtual-time-budget`,
   foto por encima del fallback en z-index). 1080×1350 → 2160×2700.
8. **Valida** contra [`references/05-checklist-premium.md`](references/05-checklist-premium.md) y entrega
   HTML + PNGs + caption.

## Referencias

- [`references/00-principios-premium.md`](references/00-principios-premium.md) — leyes de craft premium (universales).
- [`references/01-estilo-editorial.md`](references/01-estilo-editorial.md) — sistema Editorial completo.
- [`references/02-estilo-blueprint.md`](references/02-estilo-blueprint.md) — sistema Blueprint completo.
- [`references/03-branding-propio.md`](references/03-branding-propio.md) — cómo aplicar la marca propia (lo importante).
- [`references/04-imagegen-hero-visuals.md`](references/04-imagegen-hero-visuals.md) — crear los hero con `imagegen`.
- [`references/05-checklist-premium.md`](references/05-checklist-premium.md) — checklist de calidad.
- [`references/06-produccion-y-render.md`](references/06-produccion-y-render.md) — pipeline de render probado (Chrome headless 2×).
- [`assets/build-template.py`](assets/build-template.py) — motor generador (image-led, scrims direccionales) listo para rellenar.
- [`assets/`](assets/) — plantillas HTML reproducibles por estilo.

> Créditos: los dos sistemas se destilaron analizando carruseles públicos de dos creadores top como
> **referencia de craft**. El objetivo del skill es alcanzar ese nivel de calidad con identidad propia,
> no reproducir su marca.
