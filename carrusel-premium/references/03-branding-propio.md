# Aplicar la marca propia (lo más importante del skill)

Este documento resuelve el objetivo central: **producir carruseles al nivel premium de los
referentes, pero con la identidad del cliente** (para JoinsClee inmobiliario: su tipografía, sus
colores, su estilo). El look naranja/crema/serif de las referencias es solo el *molde de craft*;
aquí lo re-vestimos.

## Regla mental

> **Conservar la ESTRUCTURA. Reemplazar la PIEL.**
>
> - **Estructura (se queda):** escala tipográfica, contrastes, "furniture", grid, safe zones, aire
>   negativo, énfasis por peso, evidencia bespoke, textura, la regla de "un solo acento".
> - **Piel (se reemplaza por la marca):** los HEX exactos, las familias tipográficas, el logo/handle,
>   el tratamiento fotográfico, los motivos decorativos concretos.

## De dónde salen los tokens de marca

Del brand kit del cliente. Para JoinsClee inmobiliario:
`JoinsClee inmobiliario/Carruseles/branding/BRAND-KIT-JOINSCLY.md` →
`paleta`, `tipografias`, `kit_tipografico_recomendado`, `logo`, `tratamiento_fotografico`,
`elementos_graficos`, `anti_patrones`.

## Mapeo tokens de marca → variables del estilo

Cada plantilla de estilo expone un `:root` de variables. Sustituye así:

| Rol en el estilo (CSS var) | De dónde sale en el brand kit | Regla |
|---|---|---|
| `--accent` (acento único) | `paleta.secundario` (el color de CTAs/highlights) | Debe ser **uno solo**. Si la marca tiene 2 vivos, elige el de mayor energía; el otro pasa a neutro o se descarta. |
| `--ink` (tinta / texto oscuro) | `paleta.neutros.texto_oscuro` | Nunca `#000`. Si la marca da negro puro, oscurécelo a un cálido (`#1F1B18`) o enfríalo según el mood. |
| `--white` / `--knockout` (texto claro) | `paleta.neutros.texto_claro` | Nunca `#FFF`. Usa el hueso/marfil de marca. |
| `--bg-dark` (fondo oscuro) | `paleta.primario` (si es oscuro) o `neutros.background_dark` | Fondo cinematográfico. |
| `--paper` / `--bg-light` (fondo claro) | `paleta.neutros.background_light` | El crema/hueso de marca. |
| `--f-display` (titular monumento) | `tipografias.display.familia` | La fuente titular de marca. Si no rinde a 150px, ver "sustitución tipográfica" abajo. |
| `--f-body` (cuerpo) | `tipografias.body.familia` | Con sus fallbacks. |
| `--f-mono` / `--f-serif` (acento) | `tipografias.accent` o `kit_tipografico_recomendado` | Solo si la marca la tiene; si no, omítela. |
| logo / handle / masthead | `logo` + `como_escribirlo` | Reemplaza `GROWITHALEX` por el handle real; usa el logo/símbolo de marca en el footer. |

> **Consejo:** parte del `kit_tipografico_recomendado` del brand kit. Si el kit elegido es
> `KIT_04 SERIF CLASSIC` (Playfair + EB Garamond), el **estilo Editorial** casi calza directo. Si es
> `KIT_06 CORPORATE TECH` (Red Hat), encaja mejor con una variante sobria del **Blueprint**.

## Qué hacer cuando la marca NO es naranja

El acento de referencia es naranja bermellón. La mayoría de marcas no lo son — **no pasa nada**. Lo
premium no es el naranja, es **usar un solo acento con disciplina**. Reglas:

- Sustituye `--accent` por el color vivo de la marca (azul patrimonio, dorado, verde, terracota…).
- **Verifica contraste** del acento sobre los fondos (texto acento sobre claro ≥ 4.5:1). Si el acento
  es claro (p.ej. dorado), úsalo sobre fondos oscuros o como relleno con texto oscuro encima, no como
  texto fino sobre claro.
- Si el acento es un color "serio" (azul marino), puedes **subir su saturación solo para el rol de
  acento** (1-2 palabras), manteniéndolo institucional en fondos.
- Mantén negros/cremas como **neutros funcionales** (no cuentan como segundo color).

## Adaptar cada estilo al sector (ej. inmobiliario)

**Editorial → inmobiliario aspiracional:**
- Hero = **fotografía arquitectónica cinematográfica** (interiores con luz natural, fachadas al
  atardecer, detalles de acabados) en lugar del "astronauta surrealista". Mismo grano/viñeta/atmósfera.
- Monumento serif = la palabra-concepto ("patrimonio", "ubicación", "plusvalía").
- Masthead = handle real + rol ("ASESOR PATRIMONIAL" / "REAL ESTATE") + fecha ©año.
- Evita el cliché: nada de "familia feliz con llaves" ni apretón de manos.

**Blueprint → datos de mercado / "sistema de inversión":**
- El cosplay de "plano técnico" encaja naturalmente con planos arquitectónicos, fichas de propiedad,
  cotas y datos de mercado. El acento marca cifras clave (precio, ROI, m²).
- Hero/evidencia = **fichas de propiedad estilizadas, mapas, gráficos de plusvalía, planos** (no la
  mascota 3D naranja; esa es idiosincrática del referente — sustitúyela por objetos del sector o
  isométricos de edificios).
- Tickets/spec blocks = perfecto para listar características, pasos de un proceso, checklist legal.

## Adapta el REGISTRO del estilo al mood de la marca (lección clave)

El estilo Editorial de referencia es grotesca brutalista + naranja. Pero "premium" no es un solo registro:
**ajusta la ejecución al mood de la marca sin perder el craft.** Ejemplos:

- **Marca artesanal / premium-femenina / slow-living** (cosmética, wellness, decoración, inmobiliaria
  aspiracional cálida): registro **serif-forward y suave** — display serif elegante (p.ej. Cormorant
  Garamond), **small caps** para la furniture (masthead/eyebrow, p.ej. Cormorant SC), cuerpo serif legible
  (p.ej. Lora), acento **dorado/terracota** en vez de naranja, hairlines finas, ornamento botánico sutil.
- **Marca tech / corporativa / datos** (fintech, B2B, inmobiliaria de inversión): registro **grotesca +
  mono**, más geométrico y sobrio; encaja con el estilo Blueprint.
- **Marca energética / juvenil**: sí puede ir la grotesca pesada y el acento saturado del referente.

Lo que **no cambia** en ningún registro: un solo acento, contraste de escala brutal, furniture consistente,
aire, énfasis por peso, textura, imagen hero wow. Eso es el craft; el registro es la piel.

> Pairing serif-forward validado (para marcas premium cálidas): **display** Cormorant Garamond · **small
> caps/furniture** Cormorant SC · **cuerpo** Lora · **acento** dorado. Todas embebibles (Google Fonts).

## Lo que NO se copia de las referencias

- La **mascota 3D naranja** de Artem (es su personaje de marca) → usa objetos/isométricos del sector.
- El **handle, el nombre y la firma verbal** ("Create SMARTER", "GROWITHALEX") → los de la marca.
- Los **temas** (branding, skills de Claude) → los temas del cliente.
- El **naranja exacto** si no es color de marca.

Se copia el **nivel de craft**, no la identidad ajena.

## Flujo de decisión rápido

```
¿Hay brand kit del cliente?
├── Sí → carga tokens → mapea a las variables del estilo → verifica contraste → produce
└── No (caso JoinsCly hoy)
    ├── ¿Es una PRUEBA/piloto? → usa el look de referencia o los tokens de otra marca SOLO como demo
    └── ¿Es producción? → primero define el brand kit (brand-kit-builder-clee) y vuelve aquí
```
