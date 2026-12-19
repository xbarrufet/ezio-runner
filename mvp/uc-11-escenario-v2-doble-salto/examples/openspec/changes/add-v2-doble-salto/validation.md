<!-- EJEMPLO ILUSTRATIVO (UC-11). Ruta en el juego: openspec/changes/add-v2-doble-salto/validation.md
     Entrada V2 con commit probado. Este Change cierra el riesgo "V2 pendiente" de doble-salto. -->
# Validación · add-v2-doble-salto

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | La suite `tests/unit` sigue pasando | `evidence/V1-001.json` | correcto | `d4e5f6a` |

Entradas V2 (escenario y comando):

| Nivel | Criterio | Escenario | Comando | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| V2 | Salto, segundo impulso, tercero ignorado, aterrizaje y salto de nuevo | `jump_three_inputs_and_land` | `spikes/v2-godot-cli/run.sh jump_three_inputs_and_land` | `evidence/V2-001.json` | correcto | `d4e5f6a` |

Resultado: pendiente | correcto | fallo | obsoleto.
V3: no aplica (sin cambio perceptible para el jugador).
