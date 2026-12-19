<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/validation.md -->
# Validación · doble-salto

Niveles: V1 = build y tests automáticos; V2 = escenario ejecutado en Godot; V3 = juicio humano (playtest).

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | El proyecto compila y pasan los tests de la regla del segundo salto y del movimiento base | `evidence/V1-001.json` | correcto | `e5f6a7b` |
| V3 | Al menos 2 de 3 jugadores corrigen la trayectoria con el impulso sin considerar el juego trivial; el movimiento base no se nota distinto | `evidence/V3-playtest-002.md` | correcto | `e5f6a7b` |

Entradas V2 (escenario y comando):

| Nivel | Criterio | Escenario | Comando | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| V2 | Salto, segundo impulso, tercero ignorado, aterrizaje y salto de nuevo | `jump_three_inputs_and_land` | `spikes/v2-godot-cli/run.sh jump_three_inputs_and_land` | `evidence/V2-001.json` (futura) | pendiente | — |

Resultado: pendiente | correcto | fallo | obsoleto.
V2 pendiente: no existe aún el escenario (UC-11, E3). Riesgo aceptado en `decision.md`.
