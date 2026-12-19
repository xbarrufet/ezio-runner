# UC-05 · Prueba técnica de V2 en Godot, lanzada desde la validación de OpenSpec

## Objetivo

Averiguar si un escenario V2 (un test de GdUnit4 con *scene runner*, lanzado por CLI) puede ejecutarse y dar veredicto, y si la cadena completa es viable con **el origen en la validación del Change**: `validation.md` declara la entrada V2, un hook `lifecycle` instruye al agente, el comando lanza Godot, escribe la evidencia con el commit probado y el agente actualiza el resultado. Es un spike desechable, limitado a un día por parte.

`openspec validate` solo comprueba estructura y no ejecuta comandos externos: la ejecución no se puede forzar desde OpenSpec, la media el agente (igual que en S7b).

## Etapa y dependencias

- Etapa: **E0, en paralelo** (reduce pronto el mayor riesgo, M6).
- Previos: UC-03 (`baseline` con salto simple, escena y `InputMap`). La parte 2 necesita además UC-02 (CLI) y los hooks de UC-04.
- Posteriores: parte 3 en E1 (doble salto, UC-09), UC-06 (formato de la entrada V2 en la plantilla de `validation.md`) y E3 (M6, V2 en Godot).

## Plan

**Preparación**
1. Instalar GdUnit4 en Pochili Runner, fijar su versión, definir `GODOT_BIN` y anotar versión de Godot y sistema.
2. Hacer el juego observable: escena `tests/scenes/jump_arena.tscn`, `get_state()` y señales `air_jump_performed` y `landed`, acción `jump` en el `InputMap`.

**Decisiones**
- Veredicto solo por código de salida y `results.xml`. El MCP de Godot no emite el veredicto (pondría al agente dentro de la ejecución: no determinista); puede servir de ayuda de autoría y depuración.
- Escenario como datos (`.json` o `.tres`) con una suite fina por escenario.
- Esperar el aterrizaje con `await_signal("landed", ...)`, no con un número fijo de fotogramas.

**Spikes implicados:** S7b (mediación del agente, aquí aplicada a V2). La parte técnica de V2 (headless, delta fijo) es el riesgo propio de este UC.

**Riesgos**
- La documentación del CLI de GdUnit4 no describe el modo headless: si no funciona, V2 con ventana.
- `await_input_processed()` podría no bastar para que la acción llegue a `_physics_process`.
- Física inestable con delta variable.
- El agente puede omitir el hook en `suggest` o registrar una evidencia con otro commit.

## Flujo

**Parte 1 · GdUnit4 por CLI, sin OpenSpec**
1. Instalar GdUnit4, fijar su versión y definir `GODOT_BIN`. Anotar versión de Godot y sistema.
2. Escena `tests/scenes/jump_arena.tscn` (suelo plano y jugador real, sin elementos aleatorios), API `get_state()` (saltos usados, velocidad vertical, apoyo en suelo), señales `air_jump_performed` y `landed`, y acción `jump`.
3. Escenario como datos (`tests/v2/scenarios/<escenario>.tres` o JSON): estado inicial, pasos (acción, fotogramas, esperado). Una suite por escenario, `tests/v2/test_<escenario>.gd`, que los carga y ejecuta (`-a` selecciona directorios o suites, no tests sueltos).
4. Patrón de paso: `simulate_action_pressed` -> `await_input_processed()` -> `simulate_frames(n, delta_fijo)` -> leer `get_state()` -> asertar (tolerancia en flotantes) -> imprimir línea JSON de traza. Aterrizaje con `await_signal("landed", [], timeout)`.
5. Lanzar con `runtest.sh -a tests/v2/test_<escenario>.gd -c -rd <dir_evidencia>`. Veredicto: código de salida y `results.xml`; la traza JSON es evidencia.
6. Empaquetar como `spikes/v2-godot-cli/run.sh <escenario>`: envoltorio delgado con contrato fijo (argumento, directorio de evidencia, código de salida).
7. Responder: ¿funciona en headless con entradas simuladas?, ¿basta `await_input_processed()`?, ¿un `delta_ms` fijo da física estable en 10 de 10?, ¿cuánto dura cada ejecución?

**Parte 2 · Origen desde OpenSpec** (tras configurar los hooks en UC-04)
8. Crear el Change de humo `smoke-v2` con `ezio change start`. Su `validation.md` incluye una entrada V2 sobre el salto simple de `baseline`: «el personaje salta una vez y vuelve al suelo», con el comando `spikes/v2-godot-cli/run.sh jump_single`.
9. Configurar el hook para que, al terminar `apply` (o antes de archivar), el agente ejecute las entradas V2 pendientes, guarde la evidencia con el commit probado y actualice `validation.md`.
10. Ejecutar la cadena en modo `suggest` y `auto`, 3 veces cada uno. Anotar si el agente lanza Godot, si guarda la evidencia correcta y si marca el resultado.
11. Caso negativo: romper el salto a propósito. La cadena debe terminar con la entrada V2 en «fallida» y el Change no debe poder archivarse según `archive.guidance`.

**Parte 3 · Doble salto** (cuando exista, en E1)
12. Escenario `salto, salto, salto, aterrizaje, salto`: distinguir un segundo salto válido de un tercero rechazado y la recuperación al aterrizar.
13. Repetir 10 veces y anotar resultados y tiempos.

14. Redactar `REPORT.md` con veredicto **viable / con condiciones / riesgo pendiente**, separando lo técnico (Godot) de lo de integración (cadena desde OpenSpec).

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Plugin GdUnit4 fijado | `addons/gdUnit4/` | Persona | (no aplica) |
| Escena de prueba | `tests/scenes/jump_arena.tscn` | Persona o agente | `examples/tests/scenes/jump_arena.tscn` |
| Script de la escena (reenvío de señales) | `tests/scenes/jump_arena.gd` | Persona o agente | `examples/tests/scenes/jump_arena.gd` |
| `get_state()` y señales del jugador | `game/player/player.gd` | Persona o agente | `examples/game/player/player.gd` |
| Escenario como datos | `tests/v2/scenarios/jump_single.json` | Persona o agente | `examples/tests/v2/scenarios/jump_single.json` |
| Suite por escenario | `tests/v2/test_jump_single.gd` | Persona o agente | `examples/tests/v2/test_jump_single.gd` |
| Envoltorio de `runtest.sh` | `spikes/v2-godot-cli/run.sh` | Persona o agente | `examples/spikes/v2-godot-cli/run.sh` |
| Evidencia de una ejecución (`results.xml`, `trace.jsonl`, `meta.json`) | `openspec/changes/smoke-v2/evidence/V2-001/` | `run.sh` (copia el agente por el hook) | `examples/openspec/changes/smoke-v2/evidence/V2-001/` |
| Metadata, propuesta y tareas del Change de humo | `openspec/changes/smoke-v2/` | CLI de Ezio y agente | `examples/openspec/changes/smoke-v2/` |
| `validation.md` con la entrada V2 (escenario y comando) | `openspec/changes/smoke-v2/validation.md` | Agente desde plantilla; resultado lo actualiza el agente | `examples/openspec/changes/smoke-v2/validation.md` |
| Hook `change.apply.completed` (inferido) y guía de archivo | `openspec/config.yaml` | Persona | `examples/openspec/config.yaml` |
| Registro de ejecuciones suggest/auto (3+3) | `spikes/v2-godot-cli/runs.md` | Persona | `examples/spikes/v2-godot-cli/runs.md` |
| Informe del spike | `spikes/v2-godot-cli/REPORT.md` | Persona | `examples/spikes/v2-godot-cli/REPORT.md` |

## Hecho cuando

El informe responde: ¿se lanza?, ¿se leen estados?, ¿la cadena `validation.md` -> hook -> Godot -> evidencia funciona y en qué modo?, ¿falla bien en el caso negativo?, ¿se distinguen el segundo y el tercer salto?, ¿es reproducible?

## Qué se anota / observa

- Versiones (Godot, GdUnit4, sistema) y si hay headless; duración de cada ejecución y resultados de las 10 repeticiones.
- Por cada ejecución de la cadena, en `suggest` y `auto`: si el agente lanza Godot, guarda la evidencia con el commit correcto y marca el resultado.
- Caso negativo: entrada V2 en «fallo» y Change no archivable (y quién lo impide: OpenSpec o solo la regla).
- Separar soporte de la herramienta (determinista) de obediencia del agente (no determinista; 3 ejecuciones son una prueba de humo).

## Notas

1. **Parte 3 en un UC de E0.** El doble salto no existe hasta E1 (UC-09): la parte 3 no puede cerrarse en E0, y el «Hecho cuando» (pregunta del segundo y tercer salto) queda pendiente hasta entonces. Además, `air_jump_performed` no tiene emisor en `baseline`.
2. **Workflow de `smoke-v2`.** El plan no indica si es Prototype o Product; el ejemplo lo modela como Prototype sin specs.
3. **Estado «fallida».** El plan dice «fallida» para la entrada V2; el canon de `validation.md` usa `fallo`. Se usa `fallo`.
4. **Sin verificar:** funcionamiento en headless, que `await_input_processed()` baste, que `await_signal` funcione sobre una señal reenviada por la raíz de la escena, la semántica exacta de `-rc`, y el formato del bloque `lifecycle` (inferido, validar con `openspec validate`). Todo el código (GDScript, shell, `.tscn`) son bocetos sin ejecutar y los resultados de `runs.md`, `results.xml` y `trace.jsonl` son datos inventados de ejemplo.
5. **Dos hooks posibles.** El plan admite `change.apply.completed` o `change.archive.before`; el ejemplo usa el primero.
