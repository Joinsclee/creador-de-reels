# Producción y render (pipeline probado)

Cómo pasar de los tokens + copy + heroes a **PNGs 2160×2700 listos para publicar**. Este pipeline
está verificado end-to-end (se usó para producir un carrusel premium real). Es reproducible con solo
Google Chrome instalado — no requiere Playwright/Puppeteer.

## Motor: un generador + un render loop

El patrón que funciona es un pequeño script (`build.py`) que:
1. Define el **CSS del estilo** con el `:root` de tokens de la marca.
2. Define cada slide como un **string HTML** (masthead, hero, scrim, texto).
3. Escribe **un archivo HTML por slide** en `render/slide-N.html` (documento completo, CSS embebido) +
   un `carrusel-preview.html` con todos juntos para revisar en el navegador.
4. Un loop de **Chrome headless** captura cada `render/slide-N.html` a PNG retina 2×.

Plantilla lista para copiar: [`../assets/build-template.py`](../assets/build-template.py) (tokens y slides
como placeholders — se rellenan con la marca).

## Comando de render (Chrome headless, retina 2×)

```bash
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"   # macOS
for i in 1 2 3 4 5; do
  "$CHROME" --headless=new --disable-gpu --hide-scrollbars --no-sandbox \
    --allow-file-access-from-files \
    --force-device-scale-factor=2 --window-size=1080,1350 \
    --virtual-time-budget=16000 \
    --screenshot="slides/slide-0$i.png" "file://$PWD/render/slide-$i.html"
done
```

Claves (cada una resuelve un bug real que encontramos):

- **`--force-device-scale-factor=2` + `--window-size=1080,1350`** → PNG de **2160×2700** (retina). El
  lienzo del slide es 1080×1350; los tamaños px del CSS ya están calibrados para eso.
- **`--allow-file-access-from-files`** → **imprescindible** para que las `<img>` con rutas locales
  (`../assets/hero.png`) carguen bajo `file://`. Sin esto la foto no aparece y se ve el fallback.
- **`--virtual-time-budget=16000`** → da tiempo a que carguen las **fuentes de Google** (por `@import`) y
  las imágenes grandes antes de capturar. Sin esto salen fuentes fallback (Georgia) o fotos a medio cargar.
  Para producción 100% offline, embebe las fuentes en base64 en vez de `@import` (ver abajo).
- **`--headless=new`** → el headless moderno de Chrome (v109+). Renderiza igual que el navegador real.

## Regla de capas (z-index) — bug clásico

La foto hero **debe ir por encima** del fallback y por debajo del scrim/grano/contenido. Orden correcto:

```
hero-fallback  z-index:0   (gradiente de respaldo por si la foto no carga)
hero <img>     z-index:1   (la foto — DEBE ser mayor que el fallback o queda tapada)
scrim          z-index:2   (oscurecido direccional para legibilidad)
grain          z-index:3   (textura de grano, siempre encima del fondo)
content        z-index:4   (todo el texto)
masthead/pagenum z-index:5
```

> Si el fallback y la foto tienen el **mismo** z-index, el que va después en el DOM (el fallback) tapa la
> foto. Fue el bug que dejó la portada en negro la primera vez.

## Fuentes: dev vs producción

- **Desarrollo/preview:** `@import url('https://fonts.googleapis.com/...')` — Chrome las descarga (por eso
  el `--virtual-time-budget`).
- **Producción / entregable autónomo:** convierte las fuentes a **`@font-face` con `src:url(data:font/woff2;base64,…)`**
  para que el HTML no dependa de red y el PNG sea 100% reproducible. (Mismo criterio que `carrusel-studio`.)
- Antes de capturar, asegura `await document.fonts.ready` si usas Playwright; con Chrome headless el
  `--virtual-time-budget` cumple esa función.

## Alternativa: Playwright (si está disponible)

Si el entorno tiene Playwright/Puppeteer, el equivalente es `new_context(viewport={'width':1080,'height':1350},
device_scale_factor=2)`, `page.goto(file://...)`, `page.evaluate("document.fonts.ready")`,
`page.wait_for_timeout(3000)`, y `element.screenshot()` por slide. Chrome headless es el fallback sin instalar nada.

## Estructura de carpeta de un carrusel

```
<carrusel>/
├── build.py                 # generador (desde assets/build-template.py)
├── assets/                  # heroes generados con imagegen/Codex (hero-01.png …)
├── render/                  # slide-1.html … (uno por slide, generado por build.py)
├── carrusel-preview.html    # todos los slides juntos para revisar
└── slides/                  # PNGs finales 2160×2700 (slide-01.png …)
```

## Checklist de render

- [ ] PNGs a **2160×2700** (verifica con `sips -g pixelWidth -g pixelHeight`).
- [ ] Las fotos cargaron (peso del PNG alto, ~2-7 MB; si es ~1 MB y esperabas foto, revisa `--allow-file-access-from-files` y z-index).
- [ ] Fuentes correctas (no Georgia fallback) — si fallan, sube `--virtual-time-budget` o embebe base64.
- [ ] Sin barras/botones de UI en la captura.
- [ ] Texto legible sobre la foto (scrim suficiente) — ver colocación de texto en [`04-imagegen-hero-visuals.md`](04-imagegen-hero-visuals.md).
