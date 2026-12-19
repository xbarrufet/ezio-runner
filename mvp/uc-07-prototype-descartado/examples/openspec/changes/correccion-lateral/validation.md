<!-- ILUSTRATIVO. Ruta: openspec/changes/correccion-lateral/validation.md -->
# Validacion · correccion-lateral

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | Manual: el juego arranca y con `air_lateral_speed = 0` se comporta como baseline; con 3.0 hay desplazamiento lateral en el aire | Nota en esta tabla: comprobado a mano por Leo el 2026-12-21 | correcto | e5f6a7b |
| V3 | Playtest comparativo con el baseline segun los umbrales de `proposal.md` | evidence/V3-playtest-001.md | correcto (ejecutado; ver decision) | e5f6a7b |

V2: no aplica. El comportamiento se juzga por sensacion y por comparacion con el baseline, no por una asercion determinista; ademas el prototipo se descarta o se reescribe, y un escenario automatico sobre codigo experimental no se reutilizaria.

Nota: "correcto" en V3 significa que el playtest se realizo y quedo documentado, no que la hipotesis se confirmara.
