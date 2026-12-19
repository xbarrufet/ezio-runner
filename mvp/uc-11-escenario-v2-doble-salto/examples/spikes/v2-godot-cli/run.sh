#!/usr/bin/env bash
# EJEMPLO ILUSTRATIVO (UC-11, reutiliza el contrato de UC-05): BOCETO sin ejecutar.
# Ruta en el juego: spikes/v2-godot-cli/run.sh
# Contrato: $1 = escenario, EVIDENCE_DIR = directorio de evidencia (por defecto ./evidence/run),
# codigo de salida = el de GdUnit4 (0 correcto, 100 fallos, 101 avisos). Requiere GODOT_BIN.
set -u
scenario="${1:?uso: run.sh <escenario>}"
out="${EVIDENCE_DIR:-evidence/run}"
mkdir -p "$out"
addons/gdUnit4/runtest.sh -a "tests/v2/test_${scenario}.gd" -c -rd "$out" -rc 1 | tee "$out/console.log"
code=${PIPESTATUS[0]}
grep -h '"v2_trace"' "$out/console.log" > "$out/trace.jsonl" || true
exit "$code"
