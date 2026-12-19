<!-- EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: openspec/changes/smoke-v2/validation.md
     Muestra la entrada V2 tras una ejecución correcta. Antes de ejecutarla, Evidencia = "(sin ejecutar)",
     Resultado = pendiente y Commit = "-". -->
# Validación · smoke-v2

Niveles: V1 = build y tests automáticos; V2 = escenario ejecutado en Godot; V3 = juicio humano (playtest).

| Nivel | Criterio | Escenario | Comando | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| V2 | El personaje salta una vez y vuelve al suelo | `jump_single` | `spikes/v2-godot-cli/run.sh jump_single` | `evidence/V2-001/` (`results.xml`, `trace.jsonl`, `meta.json`) | correcto | `f7a8b9c` |

Resultado: pendiente | correcto | fallo | obsoleto.

Caso negativo (salto roto a propósito): la misma fila queda con Resultado `fallo`, evidencia `evidence/V2-002/` y el Change no se archiva.
