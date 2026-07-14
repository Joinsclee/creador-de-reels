# Creador de Reels

Workspace de creación de contenido de **JoinsClee**: skills de Claude Code, sistemas visuales de marca, brand kits de clientes y los proyectos de render.

El repo guarda el **conocimiento y el código**, no los entregables. Los carruseles renderizados (PNG), los videos (MP4/MOV) y los `node_modules` quedan fuera a propósito: todo eso se **re-genera** desde el HTML y los builders que sí están aquí.

---

## Estructura

| Carpeta | Qué es |
|---|---|
| `.claude/` | Skills, agents y rules de Claude Code. Es la maquinaria: se clona y funciona. |
| `carrusel-premium/` | Sistema de diseño premium para carruseles (SKILL.md + referencias). |
| `Camilo/` | Marca personal Camilo (IA/agentes). Sistema visual, HTML fuente y agente diario. |
| `Cristhian/` | Marca personal Cristhian Fonseca. Sistema visual y HTML fuente. |
| `Lina Toro/` | Cliente SAVIAS. Brand kit, sistema visual y HTML de carruseles. |
| `Cromoterapia/`, `Tipo postre/` | Clientes. Contexto de marca y fuentes. |
| `Piloto Carrusel Premium/` | Builder en Python (`build.py`) + slides. |
| `Ejemplos de carruseles tops/` | Referencias visuales de análisis. |
| `remotion-visitas/` | Proyecto Remotion: VSLs, videos de venta, subtítulos. |
| `contentos/` | ⚠️ **No está en este repo.** Es NARRI4, vive en `github.com/Joinsclee/narri4`. |

---

## Setup en un computador nuevo

### 1. Requisitos

- **Node.js 18+** (Remotion 4.x + React 19)
- **Python 3.10+** (builders de carruseles)
- **ffmpeg** → `brew install ffmpeg`
- **Claude Code** → las skills de `.claude/` se activan solas al abrir el proyecto

### 2. Clonar

```bash
git clone https://github.com/Joinsclee/creador-de-reels.git
cd creador-de-reels
```

### 3. Clonar NARRI4 aparte (opcional, solo si vas a trabajar en el SaaS)

```bash
git clone https://github.com/Joinsclee/narri4.git contentos
cd contentos
npm install
cp .env.example .env.local   # y rellena las claves
npm run dev
cd ..
```

### 4. Proyecto de video (remotion-visitas)

```bash
cd remotion-visitas
npm install
npm start          # abre Remotion Studio
```

Para renderizar:

```bash
npm run render:vsl     # ver package.json para todos los targets
```

**Modelo de Whisper** (transcripción/subtítulos, ~1.5 GB, no está en el repo):

```bash
mkdir -p models
curl -L -o models/ggml-medium.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-medium.bin
```

**Videos fuente**: `public/*.mp4` tampoco está en el repo. Bájalos de Drive y colócalos ahí antes de renderizar.

### 5. Carruseles

Los HTML fuente están en cada carpeta de marca. Para re-renderizar a PNG se usa el pipeline de la skill `carrusel-premium` / `carrusel-studio` (screenshot con Playwright a 2x). El builder de Python:

```bash
cd "Piloto Carrusel Premium"
python3 build.py
```

---

## Qué NO está en el repo (y dónde vive)

- **Carruseles renderizados** (PNG) → se re-generan desde el HTML.
- **Videos** (MP4/MOV), fuente y renders → Google Drive.
- **Modelo Whisper** (`ggml-medium.bin`) → se descarga (ver arriba).
- **`node_modules/`, `.next/`** → `npm install`.
- **Secretos** (`.env.local`) → nunca en git. Usa `.env.example` como plantilla.
