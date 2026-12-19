# UC-09 · Product doble salto con el esquema propio

## Objetivo

Convertir el Prototype promovido `doble-impulso` en un Change Product `doble-salto`, con esquema `ezio-product`: spec (ADDED y MODIFIED), delta del GDD, validación, tareas, decisión firmada y archivado con spec vigente y GDD coherentes. Es el primer ciclo Product completo con los artefactos propios (`gdd-delta`, `validation`, `decision`).

## Etapa y dependencias

- **Etapa:** E1.
- **Previos:** UC-06 (esquemas `ezio-product` y CLI con `--origin`), UC-08 (decisión `promote` y «Traspaso a Product»), UC-03 (`movement` vigente), UC-04 (cámara ya consolidada en `main`).
- **Posteriores:** UC-10 (el verificador comprobará este tipo de Change), UC-11 (cierra el V2 pendiente), UC-12 (revisión).

## Plan

**Preparación**
- `main` etiquetado y limpio; UC-08 archivado con `proto/doble-impulso` y la tabla de promoción rellena.
- El Change parte de `main` (no de la rama del prototipo): `base_revision` es la punta de `main` en ese momento (`b7c8d9e` en el ejemplo, que ya incluye la cámara de UC-04).

**Entrada del traspaso (extracto de `decision.md` de `doble-impulso`, ilustrativo)**

| Campo del traspaso | Contenido de ejemplo |
| --- | --- |
| Variante y valores | Un impulso adicional, `max_air_jumps = 1` |
| Aprendizajes | Se percibe como control; riesgo de gastarlo por reflejo |
| Preguntas abiertas | Caída desde un borde sin salto inicial |
| Alcance candidato | Segundo salto, rechazo del tercero, recuperación, feedback placeholder |
| Reutiliza / reescribe | Reutiliza el valor y las notas; reescribe regla, feedback y pruebas |

**Decisiones (antes de planificar)**
- Caída sin salto inicial: no hay impulso adicional (queda escenario en el delta y `TODO(caida-sin-salto)` en el GDD).
- `max_air_jumps` vive en datos.
- El mundo emite `air_jump_performed`; la vista se suscribe. El mundo no conoce la vista.

**Spikes implicados:** S2 (las skills respetan `ezio-product` y sus artefactos; se re-verifica en UC-06 y se observa aquí), S4 (el agente aplica `gdd-delta.md` al archivar; en `ezio-product` puede ser tarea final), S5 (decisión pendiente y archivado). UC-05 parte 3 queda para UC-11.

**Riesgos**
- V2 pendiente al archivar: el comportamiento solo queda cubierto por V1 y V3 hasta UC-11.
- El agente puede omitir la aplicación del delta del GDD: se comprueba en la checklist.
- Los tests V1 solo cubren lógica; el feedback visual depende de la comprobación manual.

## Flujo

1. `ezio change start doble-salto --workflow product --origin doble-impulso` desde `main`. La propuesta se redacta desde el «Traspaso a Product» y cita el Prototype archivado (`proposal.md`).
2. Fijar el alcance: segundo salto, rechazo del tercero, recuperación al aterrizar y feedback visual placeholder. Excluye cambiar la altura del salto inicial.
3. Delta de spec (`specs/movement/spec.md`): `ADDED` "Segundo salto en el aire" y `MODIFIED` "Salto desde el suelo" con el texto completo. Resolver las decisiones pendientes (caída sin salto inicial) antes de planificar.
4. `gdd-delta.md`: propuesta de texto para `movement.md`; nada vigente cambia.
5. `validation.md`: V1 (lógica), V2 (pendiente, UC-05 parte 2 y E3), V3 (playtest de aceptación).
6. `tasks.md`: regla del segundo salto, feedback visual con señal del mundo, regresión del movimiento base; cada tarea con su verificación.
7. Ejecutar las tareas con `apply` (una por ejecución, commit `doble-salto/<n>: título`). `ezio change check doble-salto` antes de empezar.
8. Playtest de aceptación (`evidence/V3-playtest-002.md`) y `decision.md` firmado por una persona (`accept`, V2 pendiente aceptado como riesgo).
9. Archivar con `openspec archive doble-salto`: el delta se consolida en `openspec/specs/movement/spec.md`; aplicar `gdd-delta.md` a `docs/gdd/systems/movement.md` según `archive.guidance` (o la tarea final si S4 lo exigió).
10. Comprobar la coherencia (checklist más abajo) y etiquetar `main`.

**Flujo alternativo.** Si el playtest favorece otra variante (ver nota del plan tras UC-08), el Product pasa a ser esa variante con la misma estructura (un requisito nuevo y uno modificado); el nombre del Change se ajusta. Si la decisión es `reject`, no se archiva la spec: el Change se cierra sin consolidar.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Metadata del Change | `openspec/changes/doble-salto/.openspec.yaml` | CLI de Ezio (con `openspec new change`) | `examples/openspec/changes/doble-salto/.openspec.yaml` |
| Propuesta | `openspec/changes/doble-salto/proposal.md` | Agente (skill de propuesta) revisado por persona | `.../proposal.md` |
| Delta de spec | `openspec/changes/doble-salto/specs/movement/spec.md` | Agente, revisado por persona | `.../specs/movement/spec.md` |
| Delta del GDD | `openspec/changes/doble-salto/gdd-delta.md` | Agente, revisado por persona | `.../gdd-delta.md` |
| Tareas | `openspec/changes/doble-salto/tasks.md` | Agente | `.../tasks.md` |
| Validación | `openspec/changes/doble-salto/validation.md` | Agente; resultados rellenados por persona/agente | `.../validation.md` |
| Evidencia V1 | `openspec/changes/doble-salto/evidence/V1-001.json` | Persona (a mano en E1; el verificador en UC-10) | `.../evidence/V1-001.json` |
| Nota de playtest V3 | `openspec/changes/doble-salto/evidence/V3-playtest-002.md` | Personas | `.../evidence/V3-playtest-002.md` |
| Decisión | `openspec/changes/doble-salto/decision.md` | Persona (firma) | `.../decision.md` |
| Spec vigente `movement` (antes / después) | `openspec/specs/movement/spec.md` | OpenSpec (`archive`) | `examples/before-archive/openspec/specs/movement/spec.md` y `examples/openspec/specs/movement/spec.md` |
| GDD de movimiento (antes / después) | `docs/gdd/systems/movement.md` | Agente (aplica el delta al archivar) | `examples/before-archive/docs/gdd/systems/movement.md` y `examples/docs/gdd/systems/movement.md` |
| Dato `max_air_jumps` | `game/data/movement_data.tres` | Agente (tarea 1.1) | `examples/game/data/movement_data.tres` |
| Regla del salto | `game/scripts/movement/jump_rules.gd` | Agente (tareas 1.2-1.4, 2.1) | `examples/game/scripts/movement/jump_rules.gd` |
| Vista (feedback) | `game/scripts/view/player_view.gd` | Agente (tarea 2.2) | `examples/game/scripts/view/player_view.gd` |
| Tests V1 | `tests/unit/test_jump_rules.gd` | Agente | `examples/tests/unit/test_jump_rules.gd` |

Resultado de archivar (diff esencial de `openspec/specs/movement/spec.md`):

| Antes | Después |
| --- | --- |
| `Salto desde el suelo`: "... al aterrizar SHALL poder saltar de nuevo." | "... al aterrizar SHALL restablecerse los saltos disponibles." (escenario "Nuevo salto tras aterrizar" pasa a "Saltos restablecidos al aterrizar") |
| (no existe) | Nuevo requisito "Segundo salto en el aire" con 3 escenarios |

Diff esencial de `docs/gdd/systems/movement.md`: desaparece el texto del salto único y el `TODO(doble-salto)`; «Intención» y «Sensación de control» incorporan el segundo toque; aparece `TODO(caida-sin-salto)`. La sección «Cámara» no cambia.

El Change archivado conserva `validation.md`, `decision.md`, `gdd-delta.md` y `evidence/` (S1) bajo `openspec/changes/archive/`.

**Checklist de coherencia (paso 10)**

- [ ] `docs/gdd/systems/movement.md` no contiene texto de un solo salto ni `TODO(doble-salto)`.
- [ ] El GDD no contiene cifras ni comportamiento verificable (eso vive en la spec).
- [ ] `openspec validate --specs --strict` pasa; `movement` no tiene requisitos contradictorios (el MODIFIED ya no dice "poder saltar de nuevo" sin restablecer saltos).
- [ ] El Change está archivado con `decision.md` firmado y `evidence/` (V1, V3) y no quedan Changes activos ni propuestas sueltas (`openspec list`).
- [ ] `main` contiene la fusión de `change/doble-salto` y está etiquetado; el código del prototipo sigue solo bajo `proto/doble-impulso`.
- [ ] El mundo no referencia la vista (`grep -R "view" game/scripts/movement game/scripts/world` vacío).
- [ ] La suite de regresión del movimiento base pasa en `main`.

## Hecho cuando

Pasa la comprobación de coherencia y no quedan propuestas sueltas.

## Qué se anota / observa

- Si las skills `openspec-*` respetaron `ezio-product` y generaron/leyeron `gdd-delta`, `validation` y `decision` (S2).
- Si el agente aplicó `gdd-delta.md` al archivar solo o hubo que pedírselo (S4); si hizo falta la tarea final.
- Qué parte del traspaso de UC-08 se usó y qué faltó (alimenta la lista de elementos a automatizar de UC-08 paso 7).
- Si `ezio change check` detectó `origin` incoherente (no es obligatorio en el plan).
- Tiempo y coste de rellenar `validation.md` y `decision.md` (insumo de UC-12).

## Notas

- **V2 pendiente frente a hooks.** El plan permite V2 "pendiente" en UC-09 (y el hook de UC-04 lo tolera), pero UC-10 exige que toda evidencia requerida exista y pase. Con ese verificador este Change no se podría archivar sin una excepción explícita; el ejemplo lo documenta como riesgo aceptado en `decision.md` (comprobación de existencia, no de contenido).
- **Etiqueta de `main`.** El paso 10 pide "main etiquetado" sin nombre; el canon no lo fija. Se propone `accepted/doble-salto` (no canónico).
- **Base del Product.** UC-08 dice que `main` sigue en la revisión base mientras no se integre nada, pero UC-04 ya integró `add-camera-look-ahead`; por eso `base_revision` es distinta de `baseline`. No afecta al flujo.
- **Numeración de la evidencia V3.** El plan no fija la numeración; `V3-playtest-002` supone que la 001 es el playtest del Prototype.
- **Ruta del archivo y orden de requisitos.** La ruta exacta de `openspec/changes/archive/` y el orden de los requisitos tras consolidar están sin verificar.
- Los ejemplos de GDScript, `.tres` y tests son bocetos sin ejecutar.
- Sin verificar: el formato de `ezio-product` (definido en UC-06) y que `skip_specs` o `lifecycle` se comporten como se supone.
