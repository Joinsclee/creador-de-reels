# Principios premium (universales, independientes del estilo)

Estas son las **leyes de craft** que ambos creadores top comparten y que hacen que un carrusel se
lea como "de alto valor" en vez de "plantilla de Canva". Se aplican **a cualquier marca y cualquier
estilo** — son el núcleo que se conserva aunque cambies paleta y tipografía por las del cliente.

## 0. La IMAGEN es el freno de scroll (regla nº1 — todo entra por los ojos)

Lo primero que decide si alguien se detiene y consume el slide es **la imagen**, no el texto. En un feed,
el usuario juzga en ~0,4 s: si la imagen no impacta, nunca lee el copy. Por eso el mayor multiplicador de
"se ve premium/top" es un **visual hero espectacular** — cinematográfico, con luz dramática, materialidad
rica, un sujeto potente y profundidad. **Diséñalo primero, el texto va encima.**

- **Slides image-led, no solo la portada.** No dejes la imagen wow solo en el slide 1. Al menos
  **50-70% de los slides** deben estar liderados por una imagen a sangre completa (full-bleed) con el
  texto encima sobre un scrim. Alterna con 1-2 slides "breather" (papel/tipográficos) para dar ritmo —
  ese contraste imagen-fuerte ↔ respiro es en sí mismo premium.
- **Cada imagen es única y a medida.** Nada de stock genérico. Genera con `imagegen` un visual propio por
  slide (ver [`04-imagegen-hero-visuals.md`](04-imagegen-hero-visuals.md)) que sea *metáfora o prueba* del
  mensaje, con la paleta de la marca y coherencia de tratamiento entre slides.
- **El texto se subordina a la imagen** cuando la imagen manda: menos palabras, tamaño grande, alto
  contraste sobre scrim, colocado en el aire negativo que dejaste a propósito al generar la imagen.
- **Test WOW (por slide image-led):** *"¿Solo con la imagen, sin leer, me detendría y querría ver más?"*
  Si no, la imagen no es suficientemente buena — regénerala más ambiciosa (más luz, más textura, más
  drama, mejor composición), no la rescates con texto.

> Palanca configurable: la **densidad de imagen** (cuántos slides son image-led vs breather) se define al
> inicio. Por defecto en modo "premium-visual": portada + mayoría de interiores con hero + 1 breather.

## 1. Restricción cromática = lujo

- **Un solo color de acento.** Nunca dos colores de marca compitiendo. El acento toca **1-2 palabras
  por slide** (la que resume la idea) y ocupa **≤8-14% del área**. Todo lo demás es neutro.
- **Nunca negro puro (`#000`) ni blanco puro (`#FFF`).** Usa un negro cálido/tinta (`#1F1B18`, `#0B0B0B`)
  y un blanco hueso (`#F1F3F0`, `#F4EEE4`). El color puro delata lo barato.
- Proporción objetivo: **~70% neutros · ~25% imagen/textura · ~5% acento.**

## 2. Contraste tipográfico brutal

- **Dos familias en tensión**, con roles inconfundibles: una de personalidad (serif de alto contraste
  o grotesca ultra-condensada) para los **monumentos**, y una neutra legible para el **cuerpo**.
- **Escala extrema:** la palabra-monumento va a **130-230px** mientras el masthead/labels van a **18-26px**.
  Ese salto de escala *es* la jerarquía de revista.
- **Máximo 2-3 familias** en todo el sistema. Una tercera fuente rompe el lujo.
- **Énfasis por PESO, no por adornos.** Las palabras clave del cuerpo van en `<b>` (800), **nunca**
  subrayadas con highlighter, ni en pill de colores, ni en cursiva forzada.

## 3. "Furniture" consistente = señal de estudio

- Un conjunto de elementos que se **repite idéntico** en cada slide (un masthead con handle+rol+fecha,
  o un frame con crosshairs + tab + flecha). Esa repetición milimétrica es lo que separa "marca" de "post".
- La consistencia la crea la **furniture**, **no** los adornos baratos. Evita: barras de progreso
  cursis, flechas gigantes en cada esquina, watermarks tapando todo.

## 4. Aire negativo generoso

- El texto **nunca llena el lienzo.** Ocupa <70% de la altura; los slides de síntesis dejan la mitad
  vacía. **El aire = confianza.** Apretar todo = amateur.
- Márgenes amplios y consistentes (72-96px). El contenido respira dentro de una safe zone clara.

## 5. Evidencia bespoke por afirmación

- Cada claim importante viene con una **prueba visual hecha a medida**: una card before/after, un
  gráfico real, un mockup hiperreal, un diagrama, una foto que *demuestra* el punto.
- **La imagen es metáfora o prueba del mensaje**, no decoración. Si la foto no dice nada, sobra.

## 6. Textura, no plano digital

- Siempre hay **grano, papel, viñeta o grilla** sutil. El fondo 100% liso y vectorial se ve barato.
- Se recrea con **SVG noise inline** y gradientes (sin assets externos): grano de película, papel
  prensado, grilla de blueprint, viñeta de esquinas. (Snippets en las specs de cada estilo.)

## 7. Un gesto orgánico calibrado (opcional pero potente)

- **Máximo UN** gesto a mano en todo el carrusel (un subrayado de pincel, una flecha diagonal
  manuscrita) que rompe la rigidez lo justo para no parecer plantilla. Ni cero (frío) ni dos (ruidoso).

## 8. Meta-coherencia y remate citable

- El carrusel **demuestra su propia tesis** en la ejecución (si habla de sistemas, se ve sistemático).
- Cada beat cierra con una **frase corta y citable** (screenshoteable). Copy declarativo, aforístico,
  cero relleno, paralelismos con clímax.

## 9. Jerarquía descendente clara

`Título (qué / concepto)` → `subtítulo bold (traducción accionable)` → `cuerpo (el cómo + ejemplo con
datos concretos)` → `remate citable`. Título ≫ subtítulo ≫ cuerpo ≫ caption, siempre.

## 10. Formato y export

- Lienzo **1080×1350** (4:5). Export **retina 2×** → **2160×2700**.
- Safe zone lateral 72-96px; nada crítico pegado al borde.
- Fuentes **embebidas** (base64) para que el HTML sea autónomo y el PNG salga nítido
  (`document.fonts.ready` antes de capturar).

---

### Test rápido "¿se ve premium?"

Si respondes NO a cualquiera, aún no está premium: ¿un solo acento? · ¿negro/blanco NO puros? ·
¿salto de escala brutal entre monumento y label? · ¿énfasis por peso y no por highlighter? ·
¿furniture idéntica en todos los slides? · ¿aire negativo generoso? · ¿cada claim con evidencia
propia? · ¿hay textura/grano? · ¿máximo un gesto a mano? · ¿remate citable?
