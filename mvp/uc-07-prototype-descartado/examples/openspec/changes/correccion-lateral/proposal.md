<!-- ILUSTRATIVO. Ruta: openspec/changes/correccion-lateral/proposal.md -->
# Propuesta · correccion-lateral (Prototype)

## Peticion
Explorar si el jugador puede corregir su trayectoria en el aire con un desplazamiento lateral.

## Hipotesis (medible)
Un desplazamiento lateral limitado en el aire mejora el control sin trivializar los obstaculos.
Se mide en un playtest comparativo con el baseline, 5 sesiones de 5 minutos por variante:
- Control: valoracion media >= 4 sobre 5 en "puedo corregir mi salto" (baseline esperado <= 3).
- Obstaculos: la tasa de colisiones por minuto no baja mas de un 30 % respecto al baseline.

## Alcance
- Variante de correccion lateral controlada por `air_lateral_speed` en `game/data/jump_params.tres` (0 = baseline).
- Selector de variante en la build de playtest.

## Exclusiones
- Cambios de la altura o duracion del salto.
- Specs, GDD y feedback visual.

## Criterio de decision
- promote: se cumplen ambos umbrales.
- discard: el control mejora pero las colisiones bajan mas del 30 %, o el control no mejora.
