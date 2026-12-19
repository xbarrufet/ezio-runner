<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/tasks.md
     Una tarea por ejecucion de apply; commit `doble-salto/<n>: titulo`. Las casillas con x cuentan como hechas. -->
## 1. Regla del segundo salto
- [x] 1.1 Añadir `max_air_jumps = 1` a `game/data/movement_data.tres` y al script del recurso. Se verifica: el test `test_movement_data_loads` lee el valor desde el recurso.
- [x] 1.2 Implementar en `game/scripts/movement/jump_rules.gd` el contador de saltos aéreos usados y el impulso adicional. Se verifica: `tests/unit/test_jump_rules.gd` cubre el escenario "Segundo salto válido".
- [x] 1.3 Rechazar el tercer salto y restablecer los contadores al aterrizar. Se verifica: tests "Tercer salto rechazado" y "Saltos restablecidos al aterrizar".
- [x] 1.4 Ignorar la pulsación en el aire tras una caída sin salto inicial. Se verifica: test "Caída sin salto inicial".

## 2. Feedback visual placeholder
- [x] 2.1 Emitir la señal `air_jump_performed` desde el mundo al consumir el impulso adicional. Se verifica: test unitario que instancia el mundo sin ninguna escena de vista y espera la señal.
- [x] 2.2 Conectar la vista (`game/scripts/view/player_view.gd`) a la señal y mostrar un destello placeholder. Se verifica: `grep -R "view" game/scripts/movement game/scripts/world` sin resultados (el mundo no conoce la vista) y comprobación manual en la escena principal.

## 3. Regresión del movimiento base
- [x] 3.1 Ejecutar los tests de avance automático y salto desde el suelo existentes de `baseline`. Se verifica: toda la suite `tests/unit` pasa sin modificar esos tests.
- [x] 3.2 Comprobar a mano en la escena principal que el avance sigue constante y el primer salto no cambia de altura. Se verifica: nota en `evidence/V3-playtest-002.md`.

## 4. Validación
- [x] 4.1 Ejecutar build y tests y registrar `evidence/V1-001.json` a mano (el verificador llega en UC-10). Se verifica: el JSON contiene el commit probado y `tree_clean: true`.
- [x] 4.2 Marcar V2 como pendiente en `validation.md` con escenario y comando (UC-05 parte 2 / UC-11). Se verifica: `openspec validate doble-salto` sin errores.
- [x] 4.3 Playtest de aceptación V3 y nota en `evidence/V3-playtest-002.md`. Se verifica: la nota existe y enlaza el commit probado.
