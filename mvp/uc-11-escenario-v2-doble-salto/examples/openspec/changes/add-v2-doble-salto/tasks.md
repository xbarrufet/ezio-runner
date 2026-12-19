<!-- EJEMPLO ILUSTRATIVO (UC-11). Ruta en el juego: openspec/changes/add-v2-doble-salto/tasks.md -->
## 1. Escenario
- [x] 1.1 Escribir `tests/v2/scenarios/jump_three_inputs_and_land.json` a partir de la sonda de UC-05. Se verifica: el JSON carga con `JSON.parse_string` en la suite.
- [x] 1.2 Escribir `tests/v2/test_jump_three_inputs_and_land.gd`. Se verifica: `spikes/v2-godot-cli/run.sh jump_three_inputs_and_land` devuelve 0.

## 2. Integración y fiabilidad
- [x] 2.1 Extender `ezio validate` a `--level V2` (lee Escenario y Comando de `validation.md`). Se verifica: escribe `evidence/V2-001.json` con commit y `tree_clean`.
- [x] 2.2 Ejecutar 10 veces y registrar resultados y duraciones. Se verifica: `spikes/v2-godot-cli/runs/jump_three_inputs_and_land.md` con 10 de 10.
- [x] 2.3 Provocar la regresión (quitar el límite de saltos) en una rama temporal. Se verifica: el escenario falla con código 100 y `ezio verify` devuelve 10.
