#!/bin/bash
# Genera UNA imagen con Codex image_gen (sandbox read-only) y la copia a OUT.
# uso: gen_img.sh OUT_PATH "ASPECTO" "SUJETO PRINCIPAL"
OUT="$1"; ASPECT="$2"; SUBJECT="$3"
PROMPT="Usa EXCLUSIVAMENTE la herramienta integrada image_gen (no uses comandos de shell) para generar UNA sola imagen fotografica ${ASPECT}, alta resolucion, para la marca de jaboneria y cosmetica artesanal SAVIAS. Estetica OBLIGATORIA: editorial tipo revista Kinfolk pero mas calida; luz natural difusa de golden hour; superficie de madera con textura o marmol claro; color grading calido (cream y dorado en las luces, verde sage en los medios tonos, marron calido en las sombras); saturacion moderada-baja; profundidad de campo corta; imperfeccion organica; composicion con aire negativo. PROHIBIDO: cualquier texto, letras, numeros, logos, marcas de agua, rostros humanos visibles, fondo blanco clinico, estetica de stock corporativo, filtros saturados. SUJETO PRINCIPAL: ${SUBJECT}. Al terminar imprime en una sola linea la ruta absoluta del PNG generado."
LOG=$(mktemp)
( cd "/Users/cristhian/Downloads/Paginas Web" && codex exec -s read-only --skip-git-repo-check "$PROMPT" ) >"$LOG" 2>&1
SID=$(grep -oE 'session id: [a-f0-9-]+' "$LOG" | head -1 | awk '{print $3}')
IMG=""
[ -n "$SID" ] && IMG=$(ls -t "$HOME/.codex/generated_images/$SID/"*.png 2>/dev/null | head -1)
[ -z "$IMG" ] && IMG=$(ls -t "$HOME/.codex/generated_images/"*/*.png 2>/dev/null | head -1)
mkdir -p "$(dirname "$OUT")"
if [ -n "$IMG" ] && [ -f "$IMG" ]; then cp "$IMG" "$OUT" && echo "OK  $OUT"; else echo "FAIL $OUT"; tail -3 "$LOG"; fi
rm -f "$LOG"
