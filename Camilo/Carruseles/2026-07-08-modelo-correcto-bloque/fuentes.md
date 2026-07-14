# Fuentes — El modelo correcto, no el más caro (BLOQUE)

Historia / ángulo: tras hacerse público GPT-5.6 (Sol, Terra, Luna) el 8-10 jul 2026, el panorama
de modelos abiertos hace que el más caro ya no sea el mejor para todo. El modelo de $1 (Luna) supera
en Terminal-Bench al de gama media ($2,50, Terra). Guía de decisión: qué usar para qué.

## Cifra por cifra (cada dato en un slide sale de aquí)

- **13 modelos públicos, de $0,44 a $50 por millón de tokens** (slide 2) — roundup:
  https://www.buildfastwithai.com/blogs/ai-news-today-july-9-2026
  ("Pricing range spans $0.44–$50 per million output tokens. Thirteen models publicly available.")

- **Terminal-Bench 2.1: Sol Ultra 91,9% · Sol 88,8% · Luna 84,3% · Terra 82,5%** (slides 3 y 6) —
  https://www.datacamp.com/blog/gpt-5-6-sol-luna-terra
  Corroborado (91,9% vs 88,8% + Luna>Terra): https://www.buildfastwithai.com/blogs/ai-news-today-july-9-2026

- **Precios GPT-5.6 por 1M tokens: Sol $5/$30 · Terra $2,50/$15 · Luna $1/$6** (slides 3, 4, 6) —
  https://www.datacamp.com/blog/gpt-5-6-sol-luna-terra
  Corroborado: https://techjacksolutions.com/ai-tools/chatgpt/gpt-5-6-pricing/

- **Claude Sonnet 5 ≈ $2/$10 por 1M tokens** (slide 4, cheatsheet) — roundup:
  https://www.buildfastwithai.com/blogs/ai-news-today-july-9-2026
  ("Sonnet 5 ($2/$10) for production").

- **Luna en Cerebras / 750 tok/s (tiempo real)** (slide 4, cheatsheet) — fuente primaria OpenAI:
  https://openai.com/index/previewing-gpt-5-6-sol/

## Cálculos declarados en el carrusel
- "El de $1 le ganó al de $2,50": Luna ($1 in) 84,3% > Terra ($2,50 in) 82,5% en Terminal-Bench 2.1.
- "5× más por 4,5 puntos": Sol salida $30 / Luna salida $6 = 5×; 88,8% − 84,3% = 4,5 puntos.

## Notas de verificación
- Benchmarks corroborados en 2 fuentes (DataCamp + buildfast). Precios en 2 (DataCamp + TechJack).
- El landscape "13 modelos / $0,44–$50" es de agregador (buildfast); presentado como panorama, no
  como cifra oficial de un lab.
- Fecha de producción: 2026-07-08. Ventana de la noticia: <48h.
