<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/evidence/V3-playtest-002.md
     Nota de playtest de aceptacion rellenada por personas. Numeracion 002: el playtest del Prototype fue la 001. -->
# Playtest de aceptación · doble-salto

- **Fecha:** 2027-01-14
- **Versión probada:** `e5f6a7b` (build de `change/doble-salto`, sin selector de variantes)
- **Participantes:** Leo (alumno), Marta (invitada), Pau (invitado). Observa: Ana (tutora)
- **Duración:** 3 sesiones de 5 minutos cada una

## Qué se pidió
Jugar el nivel de pruebas intentando corregir saltos mal medidos con el segundo toque y notar si algo del movimiento base cambió.

## Observaciones
| Jugador | Corrige la trayectoria | Lo ve trivial | Nota |
| --- | --- | --- | --- |
| Leo | Sí | No | Usa el segundo toque para alargar saltos. Pide un aviso más claro del destello |
| Marta | Sí | No | Falla el timing del tercer toque y entiende que no hay más impulsos |
| Pau | Parcial | No | Pulsa dos veces seguidas por reflejo; el segundo salto se consume sin querer |

## Regresión del movimiento base
Avance constante y altura del primer salto sin diferencias percibidas respecto a `baseline`.

## Preguntas abiertas
- Caída desde un borde: los tres intentaron saltar tras caer y no pasó nada; Leo lo echó en falta. Queda como `TODO(caida-sin-salto)` en el GDD.

## Resultado
Criterio de aceptación cumplido (2 de 3 corrigen trayectoria sin trivializar; en realidad 2 plenos y 1 parcial). Resultado: **correcto**.
