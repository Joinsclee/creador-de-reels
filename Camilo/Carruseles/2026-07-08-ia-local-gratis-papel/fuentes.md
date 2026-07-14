# Fuentes — "IA de frontera, gratis, dentro de tu compu" (2026-07-08 · PAPEL)

Historia: la ola open-weight de 2026 permite correr IA de frontera GRATIS y privada en tu
propia máquina (Ollama + modelos con licencia permisiva). Guía en 3 pasos.

Toda cifra de un slide sale de una de estas fuentes. Nada inventado.

## GLM-5.2 (Z.ai) — licencia MIT, benchmarks, contexto, ranking
- Simon Willison — "GLM-5.2" (17 jun 2026): pesos completos liberados bajo licencia **MIT**;
  **62.1 en SWE-bench Pro**, **81.0 en Terminal-Bench 2.1**; ventana de **1M de tokens**;
  **#1 open-weight del Artificial Analysis Intelligence Index**.
  https://simonwillison.net/2026/jun/17/glm-52/
- BuildFastWithAI — "AI News Today July 7 2026" (ZCode / GLM-5.2, 2 jul 2026): **62.1% SWE-bench Pro**,
  entorno agentic de coding open-weight con licencia MIT.
  https://www.buildfastwithai.com/blogs/ai-news-today-july-7-2026
- Flowtivity — "GLM-5.2 open-source frontier model": modelo abierto de frontera, licencia MIT.
  https://flowtivity.ai/blog/glm-5-2-open-source-frontier-model/
- Interconnects (Nathan Lambert) — "GLM-5.2 is the step change for open agents".
  https://www.interconnects.ai/p/glm-52-is-the-step-change-for-open

## Licencias permisivas (uso comercial, cero regalías)
- Techsy — "Best Open-Source LLMs: July 2026": **Qwen 3 bajo Apache 2.0**, **DeepSeek bajo MIT**,
  **GLM bajo MIT**; "puedes hacer lo que quieras, incluido fine-tuning y despliegue comercial
  sin regalías". También la frase: "la brecha entre una factura de API de $200/mes y un modelo
  open self-hosted nunca fue tan pequeña".
  https://techsy.io/en/blog/best-open-source-llms-2026
- Hugging Face blog — "Best Open-Source LLM Models in 2026": Qwen3 235B-A22B (Apache 2.0),
  **Phi-4 14B (MIT)**, DeepSeek R1 (MIT). Herramientas locales: Ollama, LM Studio, llama.cpp, vLLM, Jan.
  https://huggingface.co/blog/daya-shankar/open-source-llms

## Requisitos de hardware para correr local (VRAM)
- Local AI Master — "Ollama VRAM Requirements 2026": **Gemma 3 27B ≈ 15.1 GB a Q4** (cabe en 16 GB);
  **Qwen 3 8B ≈ 5 GB**, **Qwen 3 32B ≈ 19-20 GB** a Q4_K_M.
  https://localaimaster.com/blog/ollama-model-ram-vram-table
- Local AI Master — "How to Run Qwen3 Locally (2026)": comandos y tiers de VRAM para Qwen 3.
  https://localaimaster.com/blog/qwen-3-local-setup-guide
- Will It Run AI — "Gemma 3 VRAM Requirements": **Gemma 3 27B cabe en una RTX 4090 de 16 GB a Q4**,
  el modelo más potente que entra cómodo en una sola 4090.
  https://willitrunai.com/blog/gemma-3-local-inference-guide

## Herramienta (motor local)
- Ollama — sitio oficial (instalación Mac/Windows/Linux, `ollama run <modelo>`).
  https://ollama.com

## Notas de verificación
- Fecha de pesos de GLM-5.2: ~13-16 jun 2026 (Z.ai) — la pieza es un how-to/guía sobre la OLA
  open-weight de 2026, no un scoop de <48h. Las cifras de slide (62.1, 1M, #1 open-weight,
  licencias, VRAM) están todas ancladas a las fuentes de arriba.
- El comando `ollama run gemma3` / `ollama run qwen3` es ilustrativo del flujo real de Ollama.
