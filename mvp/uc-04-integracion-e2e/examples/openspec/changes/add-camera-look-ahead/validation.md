<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/add-camera-look-ahead/validation.md
     V2 queda "pendiente" sin que nada falle (el verificador llega en E2/E3). -->
# Validación · add-camera-look-ahead

Niveles: V1 = build y tests automáticos; V2 = escenario ejecutado en Godot; V3 = juicio humano (playtest).

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | El proyecto compila y pasan los tests de lógica de la cámara | `evidence/V1-001.json` | correcto | `e5f6a7b` |
| V3 | 3 de 3 jugadores ven los obstáculos a tiempo y nadie pierde de vista al personaje | `evidence/V3-playtest-002.md` | correcto | `e5f6a7b` |

Entrada V2 (con Escenario y Comando):

| Nivel | Criterio | Escenario | Comando | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- | --- | --- |
| V2 | El encuadre se desplaza hacia delante al avanzar y el personaje sigue visible | `camera_look_ahead` | `spikes/v2-godot-cli/run.sh camera_look_ahead` | (sin ejecutar) | pendiente | - |

Resultado: pendiente | correcto | fallo | obsoleto.
