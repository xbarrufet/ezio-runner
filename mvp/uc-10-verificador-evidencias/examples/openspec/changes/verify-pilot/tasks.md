<!-- EJEMPLO ILUSTRATIVO (UC-10). Ruta en el juego: openspec/changes/verify-pilot/tasks.md -->
## 1. Piloto del verificador
- [x] 1.1 Añadir un test trivial `tests/unit/test_pilot.gd` que pasa. Se verifica: `ezio validate verify-pilot --level V1` devuelve 0 y escribe `V1-001.json`.
- [x] 1.2 Romper el test a propósito (esperar un valor erróneo). Se verifica: `ezio validate` devuelve 10 y escribe `V1-002.json` con `result: failed`.
- [x] 1.3 Borrar `evidence/` de una copia del Change. Se verifica: `ezio verify` devuelve 11.
- [x] 1.4 Tras una evidencia correcta, modificar `game/scripts/movement/jump_rules.gd`. Se verifica: `ezio verify` devuelve 12.
