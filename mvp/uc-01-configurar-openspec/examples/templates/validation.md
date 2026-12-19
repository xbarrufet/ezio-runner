<!-- PLANTILLA ILUSTRATIVA (UC-01). Ruta en el juego: templates/validation.md.
     Se copia a openspec/changes/<change>/validation.md. -->
# Validación · <change>

Niveles: V1 = build y tests automáticos; V2 = escenario ejecutado en Godot;
V3 = juicio humano (playtest).

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | <p. ej. el proyecto compila y pasan los tests> | <evidence/V1-001.json> | pendiente | <sha> |
| V3 | <p. ej. la cámara se siente estable> | <nota de playtest> | pendiente | <sha> |

Las entradas V2 anaden Escenario y Comando:

| Nivel | Criterio | Escenario | Comando | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| V2 | <criterio observable> | <nombre del escenario> | `<comando, p. ej. spikes/v2-godot-cli/run.sh jump_single>` | <ruta> | pendiente | <sha> |

Resultado: pendiente | correcto | fallo | obsoleto.
