<!-- ILUSTRATIVO. Ruta: openspec/changes/doble-impulso/validation.md -->
# Validacion · doble-impulso

| Nivel | Criterio | Evidencia | Resultado | Commit |
| --- | --- | --- | --- | --- |
| V1 | Manual: con `max_air_jumps = 0` se comporta como baseline; con 1 hay un impulso extra y el siguiente se ignora hasta aterrizar | Comprobado a mano por Leo, 2026-12-23 | correcto | c9d0e1f |
| V3 | Playtest comparativo con el baseline segun los umbrales de `proposal.md` | evidence/V3-playtest-001.md | correcto | c9d0e1f |

V2: no aplica en el Prototype (codigo experimental que se reescribe en el Product). El escenario V2 `salto, salto, salto, aterrizaje, salto` se define en el Product `doble-salto`.
