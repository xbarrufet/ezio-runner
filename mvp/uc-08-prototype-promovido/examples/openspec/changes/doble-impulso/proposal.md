<!-- ILUSTRATIVO. Ruta: openspec/changes/doble-impulso/proposal.md -->
# Propuesta · doble-impulso (Prototype)

## Peticion
Explorar un impulso adicional en el aire.

## Hipotesis (medible)
Un impulso adicional en el aire permite corregir la trayectoria y se percibe como control, sin eliminar el riesgo de los obstaculos. Playtest comparativo con el baseline, 5 sesiones de 5 minutos por variante:
- Control: media >= 4 sobre 5 en "puedo corregir mi salto".
- Riesgo: la tasa de colisiones por minuto no baja mas de un 30 % respecto al baseline.

## Alcance
- Variante controlada por `max_air_jumps` en `game/data/jump_params.tres` (0 = baseline).
- Selector de variante en la build de playtest.

## Exclusiones
Cambiar la altura del salto inicial; feedback visual; specs y GDD.

## Criterio de decision
promote si se cumplen ambos umbrales; discard si no.
