# carrusel-premium

Skill de **diseño premium de carruseles de Instagram**. Codifica dos sistemas visuales de referencia
destilados de creadores top y los aplica con la **marca propia del cliente** para producir piezas de
alto valor — sin clonar.

- **Qué hace:** elige un estilo (Editorial o Blueprint), aplica los tokens de marca, genera los
  visuales hero con `imagegen`, arma el HTML reproducible y lo exporta a PNG retina 2× con el pipeline
  de `carrusel-studio`.
- **Con qué se encadena:** `carrusel-guionista` (copy) → **carrusel-premium** (diseño) · brand kit del
  cliente (identidad) · `imagegen` (imágenes hero).
- **Filosofía:** conservar el CRAFT premium, reemplazar la piel por la marca. Ver `SKILL.md`.

## Contenido

- `SKILL.md` — instrucciones y workflow.
- `references/00-principios-premium.md` — leyes de craft (universales).
- `references/01-estilo-editorial.md` — sistema Editorial (serif + grotesca, foto IA).
- `references/02-estilo-blueprint.md` — sistema Blueprint (condensada + papel técnico, 3D).
- `references/03-branding-propio.md` — aplicar la marca del cliente (lo importante).
- `references/04-imagegen-hero-visuals.md` — crear los hero con `imagegen`.
- `references/05-checklist-premium.md` — checklist de calidad.
- `references/06-produccion-y-render.md` — pipeline de render probado (Chrome headless 2×, capas, fuentes).
- `assets/build-template.py` — motor generador image-led (scrims direccionales) listo para rellenar.
- `assets/template-editorial.html` · `assets/template-blueprint.html` — plantillas HTML por estilo.

Destilado analizando carruseles públicos de dos creadores top como **referencia de craft**; el
objetivo es alcanzar ese nivel con identidad propia.
