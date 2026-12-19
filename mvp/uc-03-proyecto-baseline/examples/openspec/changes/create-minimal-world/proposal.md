<!-- EJEMPLO ILUSTRATIVO (UC-03). Redactado por la skill de propuesta de OpenSpec. -->
## Why
El proyecto aún no tiene escena. Hace falta un mundo mínimo y observable sobre el que probar el flujo de Changes y, después, las validaciones de movimiento.

## What Changes
- Escena principal que carga sin errores.
- Un plano con colisión.
- Una entidad jugable colocada sobre el plano, en condiciones iniciales reproducibles.
- Una cámara fija que encuadra plano y entidad.
- Representación visible de todo lo anterior.

Workflow: **Product** (cambia comportamiento observable; delta de `runtime`).

## Capabilities
### New Capabilities
- `runtime`: carga de la escena, mundo mínimo y cámara.

### Modified Capabilities
(ninguna)

## Impact
`scenes/main.tscn`, `game/world/`, `game/data/`. Sin cambios en `movement` (se escribe a mano después, ver UC-03 paso 7).
