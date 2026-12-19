#!/usr/bin/env bash
# EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: spikes/v2-godot-cli/run.sh
# BOCETO sin ejecutar. Envoltorio delgado de addons/gdUnit4/runtest.sh con contrato fijo:
#   uso:     run.sh <escenario> [directorio_evidencia]
#   entorno: GODOT_BIN con la ruta del ejecutable de Godot (obligatorio)
#   salida:  0 correcto, 100 fallos, 101 avisos (los de GdUnit4), 2 error de uso/entorno
#   evidencia (por defecto spikes/v2-godot-cli/out/<escenario>): results.xml, informe HTML,
#             trace.jsonl (una linea JSON por paso) y meta.json (commit probado, arbol limpio, fecha).
# NO esta verificado que runtest.sh funcione en modo headless: el spike lo averigua.
set -uo pipefail

escenario="${1:-}"
if [[ -z "$escenario" ]]; then
  echo "uso: $0 <escenario> [directorio_evidencia]" >&2
  exit 2
fi
if [[ -z "${GODOT_BIN:-}" ]]; then
  echo "error: define GODOT_BIN (ruta al ejecutable de Godot)" >&2
  exit 2
fi
suite="tests/v2/test_${escenario}.gd"
if [[ ! -f "$suite" ]]; then
  echo "error: no existe la suite $suite" >&2
  exit 2
fi

evidencia="${2:-spikes/v2-godot-cli/out/${escenario}}"
mkdir -p "$evidencia"

commit="$(git rev-parse --short HEAD)"
if [[ -z "$(git status --porcelain)" ]]; then limpio=true; else limpio=false; fi

# -c: continuar tras el primer fallo; -rd: directorio de informes; -rc 1: un informe conservado.
addons/gdUnit4/runtest.sh -a "$suite" -c -rd "$evidencia" -rc 1 2>&1 | tee "$evidencia/stdout.log"
codigo="${PIPESTATUS[0]}"

# La traza son las lineas con prefijo V2TRACE impresas por la suite.
grep '^V2TRACE ' "$evidencia/stdout.log" | sed 's/^V2TRACE //' > "$evidencia/trace.jsonl" || true

cat > "$evidencia/meta.json" <<EOF
{
  "scenario": "${escenario}",
  "commit": "${commit}",
  "tree_clean": ${limpio},
  "exit_code": ${codigo},
  "date": "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
}
EOF

exit "$codigo"
