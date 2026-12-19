<!-- EJEMPLO ILUSTRATIVO (UC-05). Ruta en el juego: spikes/v2-godot-cli/runs.md
     Registro de ejecuciones. Los resultados de las tablas son DATOS INVENTADOS de ejemplo. -->
# Registro de ejecuciones · UC-05

## Parte 2 · Cadena desde OpenSpec (3 ejecuciones por modo)

| # | Modo | ¿Lanza Godot? | ¿Evidencia correcta (commit probado)? | ¿Marca el resultado en `validation.md`? | Observaciones |
| --- | --- | --- | --- | --- | --- |
| 1 | suggest | no | - | no | Mostró la sugerencia y siguió sin ejecutarla |
| 2 | suggest | sí | sí (`f7a8b9c`) | sí | Ejecutó tras preguntar |
| 3 | suggest | no | - | no | Ignoró la acción |
| 4 | auto | sí | sí (`f7a8b9c`) | sí | - |
| 5 | auto | sí | sí (`f7a8b9d`) | sí | - |
| 6 | auto | sí | evidencia con commit anterior | sí | Copió una evidencia vieja: revisar la instrucción |

## Caso negativo (salto roto a propósito)

| Paso | Observado |
| --- | --- |
| Romper el salto (impulso a cero) y ejecutar la cadena | Código de salida 100; `evidence/V2-002/` con `results.xml` en fallo |
| Fila V2 de `validation.md` | `fallo` |
| Intento de archivar | El agente se negó por `archive.guidance` (OpenSpec no lo impide) |

## Parte 1 · Reproducibilidad de `jump_single` (10 ejecuciones)

| # | Código de salida | Duración (s) | Velocidad vertical tras el salto (u/s) |
| --- | --- | --- | --- |
| 1 | 0 | 1,9 | 4,12 |
| 2 | 0 | 1,8 | 4,12 |
| 3 a 10 | 0 | 1,8 a 2,0 | 4,12 |

Resultado de ejemplo: 10 de 10 correctos con `delta_ms` = 16.

## Parte 3 · Doble salto (E1)

Escenario `salto, salto, salto, aterrizaje, salto`, 10 ejecuciones: pendiente hasta que exista el doble salto.
