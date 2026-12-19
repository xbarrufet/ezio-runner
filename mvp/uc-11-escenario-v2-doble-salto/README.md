# UC-11 · Escenario V2 del doble salto

## Objetivo

Convertir la sonda desechable de UC-05 en un escenario V2 reutilizable del doble salto (condiciones iniciales fijas, entradas, aserciones sobre el estado y traza para diagnosticar), integrarlo en el verificador de evidencias como evidencia V2 con commit probado, y demostrar que es fiable (10 de 10) y que detecta una regresión.

## Etapa y dependencias

- **Etapa:** E3 (pieza M6).
- **Previos:** UC-05 (GdUnit4 por CLI, `jump_arena`, `run.sh`), UC-09 (spec y código del doble salto; V2 quedó pendiente), UC-10 (verificador y esquema de evidencia).
- **Posteriores:** UC-12.

## Plan

**Preparación**
- `GODOT_BIN` definido, GdUnit4 fijado, `tests/scenes/jump_arena.tscn` con `get_state()` y las señales `air_jump_performed` y `landed` (UC-05).
- Decidir dónde se registra el V2: `doble-salto` ya está archivado con V2 pendiente. Se propone un Change de seguimiento `add-v2-doble-salto` (nombre no canónico) que aporta el escenario y su evidencia; no se edita el archivo del Change archivado.

**Decisiones**
- Escenario como datos (JSON), una suite fina por escenario. Pasos: acción, fotogramas, estado esperado y totales de señales.
- Esperar el aterrizaje con `await_signal("landed", [], timeout)`, no con fotogramas fijos. `delta_ms` fijo (16).
- Veredicto: código de salida de `runtest.sh` (0 / 100 / 101) más `results.xml`; la traza JSON se guarda como evidencia.
- La evidencia V2 usa el esquema de UC-10 con `level: V2`, `scenario` e informes en `reports`.

**Spikes implicados:** UC-05 parte 3 (distinguir segundo y tercer salto; 10 repeticiones); S7b (que el agente lance V2 desde el hook); la pregunta del modo headless de GdUnit4 sigue sin verificar.

**Riesgos**
- Inestabilidad por tiempos de física o de arranque de Godot.
- Headless no verificado: si no funciona, V2 con ventana (más lento, no apto para CI).
- El escenario puede acoplarse a detalles internos (`get_state()`); mantenerlo sobre estado observable.

## Flujo

1. Convertir la sonda de UC-05 en escenario reutilizable: `tests/v2/scenarios/jump_three_inputs_and_land.json` con estado inicial fijo, pasos y esperados; suite `tests/v2/test_jump_three_inputs_and_land.gd`. Cada paso: `simulate_action_pressed` → `await_input_processed()` → `simulate_frames(n, delta_ms)` o `await_signal` → leer `get_state()` → asertar con tolerancia → imprimir la línea de traza.
2. Escenario `salto, salto, salto, aterrizaje, salto`:

| Paso | Entrada | Estado esperado |
| --- | --- | --- |
| 1 | salto desde el suelo | en el aire, 0 saltos aéreos usados, velocidad vertical positiva |
| 2 | segundo salto | 1 salto aéreo usado, impulso aplicado, señal `air_jump_performed` (1) |
| 3 | tercer salto | sigue 1 salto aéreo usado, sin impulso, ninguna señal nueva |
| 4 | esperar aterrizaje | en el suelo, 0 saltos usados, señal `landed` |
| 5 | salto | en el aire de nuevo, 0 saltos aéreos usados (recuperación) |

3. Integrarlo en el verificador: `validation.md` declara la entrada V2 (escenario y comando); `ezio validate <change> --level V2` ejecuta el comando de esa fila y escribe `evidence/V2-001.json` con commit probado y `tree_clean`; `ezio verify` lo comprueba como cualquier evidencia.
4. Ejecutar 10 veces y registrar resultado y duración (`spikes/v2-godot-cli/runs/jump_three_inputs_and_land.md`).
5. Provocar la regresión: aplicar en una rama temporal `regression/remove-air-jump-limit.patch` (quita `air_jumps_used < max_air_jumps`).
   - **Resultado esperado:** el escenario falla en el paso 3 y `run.sh` devuelve **100**; `ezio validate --level V2` escribe `V2-002.json` con `result: failed` y devuelve 10; `ezio verify` bloquea. Descartar la rama después.
6. Si es inestable: ajustar pasos y tolerancias (más fotogramas tras cada entrada, esperar por señal, `delta_ms` fijo, subir la tolerancia de la velocidad); si persiste, registrar la comprobación como `pendiente` o `manual` en `validation.md` y conservar V1 (criterio no-go de E3).

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Escenario (datos) | `tests/v2/scenarios/jump_three_inputs_and_land.json` | Persona/agente | `examples/tests/v2/scenarios/jump_three_inputs_and_land.json` |
| Suite GdUnit4 | `tests/v2/test_jump_three_inputs_and_land.gd` | Persona/agente | `examples/tests/v2/test_jump_three_inputs_and_land.gd` |
| Envoltorio de ejecución (de UC-05) | `spikes/v2-godot-cli/run.sh` | Persona (UC-05) | `examples/spikes/v2-godot-cli/run.sh` |
| Change de seguimiento | `openspec/changes/add-v2-doble-salto/` | CLI de Ezio y agente | `examples/openspec/changes/add-v2-doble-salto/` |
| Entrada V2 en `validation.md` | `openspec/changes/add-v2-doble-salto/validation.md` | Agente/persona | `.../validation.md` |
| Evidencia V2 | `openspec/changes/add-v2-doble-salto/evidence/V2-001.json` (+ `V2-001/trace.jsonl`, `results.xml`) | CLI de Ezio (`ezio validate --level V2`) | `.../evidence/V2-001.json` |
| Registro de 10 ejecuciones | `spikes/v2-godot-cli/runs/jump_three_inputs_and_land.md` | Persona | `examples/spikes/v2-godot-cli/runs/jump_three_inputs_and_land.md` |
| Regresión provocada | rama temporal (no se integra) | Persona | `examples/regression/` |

## Hecho cuando

Hay 10 de 10 ejecuciones correctas y se detecta la regresión provocada.

## Qué se anota / observa

- Resultado y duración de cada ejecución; dispersión de la espera de aterrizaje.
- Si funciona en headless o hace falta ventana (alimenta el informe de UC-05).
- Si basta `await_input_processed()` para que la acción llegue a `_physics_process`.
- Si la regresión la detecta solo V2 o también V1 (aquí el test unitario `test_tercer_salto_rechazado` también fallaría; el valor añadido de V2 es probar la integración real: acción del `InputMap`, física y señales).
- Falsos fallos y qué ajuste los resolvió.

## Notas

- **V2 tras archivar.** El plan manda V2 pendiente en UC-09 y lo integra en E3, pero el Change `doble-salto` ya está archivado. Se usa un Change de seguimiento (no canónico); alternativa: añadir la evidencia al archivo, que no se recomienda.
- **`skip_specs` con `ezio-product`** y el esquema del Change de seguimiento son supuestos; validar con `openspec validate`.
- El plan cita el escenario como `salto, salto, salto, aterrizaje, salto` en UC-05 y UC-11; se respeta el orden y se añade el paso de espera de aterrizaje como parte de "aterrizaje".
- `get_state()`, la propiedad `world` y las señales son hipótesis de `jump_arena`; el uso de `invoke` y `get_property` sobre ellas no está verificado.
- Modo headless de GdUnit4 no verificado. Los datos de las 10 ejecuciones y de la traza son inventados para mostrar el formato.
- Los scripts (GDScript, shell, parche) son bocetos sin ejecutar.
