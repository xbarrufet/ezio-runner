<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/proposal.md
     Redactado por la skill de propuesta a partir de la seccion «Traspaso a Product» de
     openspec/changes/archive/doble-impulso/decision.md. Revisado por una persona. -->
# Propuesta · doble-salto

## Origen
Product derivado del Prototype `doble-impulso` (archivado, decisión `promote` de Ana (tutora), 2027-01-08).
Referencias, no copias: `openspec/changes/archive/doble-impulso/` (hipótesis, `decision.md`, `evidence/V3-playtest-001.md`)
y etiqueta `proto/doble-impulso` (código experimental, solo consulta). Este Change parte de `main`.

## Por qué
El playtest del prototipo mostró que un impulso adicional en el aire permite corregir la trayectoria y se percibe como
control, sin eliminar el riesgo de los obstáculos. Falta convertirlo en comportamiento de producto, con specs y pruebas.

## Qué cambia
- Un único impulso adicional tras un salto desde el suelo; el tercer salto se ignora hasta aterrizar.
- Al aterrizar se restablecen los saltos disponibles.
- Feedback visual placeholder del segundo salto, disparado por una señal del mundo.

## Alcance
Segundo salto, rechazo del tercero, recuperación al aterrizar y feedback visual placeholder.

## Exclusiones
- No cambia la altura ni la duración del salto inicial.
- Sin sonido, animaciones finales ni partículas definitivas.
- No se porta el selector de variantes ni las herramientas de depuración del prototipo.

## Decisiones tomadas (resueltas antes de planificar)
| Pregunta abierta del traspaso | Decisión | Dónde queda |
| --- | --- | --- |
| Caída desde el borde sin salto inicial: ¿hay impulso en el aire? | No. El impulso adicional solo existe tras un salto desde el suelo | Escenario en el delta de spec |
| Valor de saltos aéreos | `max_air_jumps = 1`, como dato (no constante en código) | `game/data/movement_data.tres` |
| ¿Quién avisa a la vista? | El mundo emite `air_jump_performed`; la vista se suscribe | `tasks.md` grupo 2 |

## Se reutiliza / se reescribe
- Reutiliza: el valor `max_air_jumps = 1` y las notas de playtest (como criterios).
- Reescribe desde `main`: la regla del segundo salto, el feedback y las pruebas V1 (el prototipo no las tenía).

## Criterios de aceptación candidatos
1. Segundo salto válido, tercero ignorado y recuperación al aterrizar, verificados por escenarios del delta de spec.
2. El avance automático y el salto desde el suelo no regresan.
3. Playtest V3: al menos 2 de 3 jugadores corrigen la trayectoria con el impulso sin considerar el juego trivial.

## Impacto
- Capability `movement`: ADDED "Segundo salto en el aire", MODIFIED "Salto desde el suelo".
- GDD: `docs/gdd/systems/movement.md` (ver `gdd-delta.md`).
