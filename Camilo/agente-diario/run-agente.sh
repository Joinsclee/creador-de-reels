#!/bin/bash
# Runner del agente diario de carruseles de Camilo.
# Ejecuta el pipeline completo (investigar → seleccionar → guionizar → diseñar → renderizar)
# de forma LOCAL (necesita Chrome headless + Codex para los modos con imagen).
# El agente NO publica: deja PNGs + caption para revisión humana.
#
# Uso manual (recomendado):   bash run-agente.sh
# Uso agendado:               ver install-cron.sh en esta carpeta.

set -euo pipefail
PROJECT="/Users/cristhian/Creador de Reels"
LOG_DIR="$PROJECT/Camilo/agente-diario/logs"
mkdir -p "$LOG_DIR"
STAMP="$(date +%Y-%m-%d_%H%M)"
LOG="$LOG_DIR/run-$STAMP.log"

CLAUDE="${CLAUDE_BIN:-$HOME/.local/bin/claude}"

PROMPT='Usa el agente camilo-carrusel-diario (skill carrusel-camilo) para generar los carruseles de HOY: investiga lo último de IA de las últimas 24-48h, selecciona hasta 2 historias con valor real, asígnales modo por la rotación de testing A/B, guionízalas, diséñalas y renderízalas a 2160x2700, y déjalas en Camilo/Carruseles/AAAA-MM-DD-<slug>/ con caption.txt, fuentes.md, meta.json y la fila en registro-conversion.csv. NO publiques. Al final reporta historia, modo y ruta de cada carrusel.'

echo "[$(date)] Iniciando agente diario Camilo" | tee "$LOG"
cd "$PROJECT"
# --permission-mode acceptEdits permite escribir archivos sin prompts; las herramientas de red y
# bash deben estar en allowedTools (settings) para correr 100% desatendido. En modo semi-atendido
# el usuario aprueba lo que falte.
"$CLAUDE" -p "$PROMPT" --permission-mode acceptEdits 2>&1 | tee -a "$LOG"
echo "[$(date)] Fin. Log: $LOG" | tee -a "$LOG"
