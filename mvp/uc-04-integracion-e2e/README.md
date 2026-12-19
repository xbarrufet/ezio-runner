# UC-04 · Prueba E2E de integración (grupo de control): Prototype + Product

## Objetivo

Comprobar, sobre Pochili Runner como sandbox, cómo reaccionan OpenSpec y sus skills a la CLI de Ezio y a artefactos que no entienden (`validation.md`, `gdd-delta.md`, `decision.md`, `evidence/`) durante un ciclo completo: un Prototype (`try-camera`) que se promueve y el Product resultante (`add-camera-look-ahead`), que consolida spec y GDD.

Es además el **grupo de control**: OpenSpec estándar (`spec-driven`) más reglas, plantillas y hooks, sin esquema propio. Los huecos que registre alimentan UC-06; no se repite el Prototype con el esquema estándar.

Ningún nivel V se interpreta todavía: los ficheros solo deben crearse, rellenarse y sobrevivir al archivado.

## Etapa y dependencias

- Etapa: **E0**.
- Previos: UC-01 (`config.yaml`, plantillas), UC-02 (CLI de Ezio), UC-03 (`baseline`, specs `runtime` y `movement`, GDD mínimo).
- Posteriores: UC-05 parte 2 (necesita los hooks configurados aquí), UC-06 (consume el informe de huecos), UC-07 a UC-09 (Changes reales de movimiento, distintos de estos).

## Plan

**Preparación**
1. Partir de UC-02 y UC-03: etiqueta `baseline`, `runtime` y `movement` consolidados, GDD mínimo, `config.yaml` de UC-01 y CLI instalada. Etiquetar `pre-integration`.
2. Material: la cámara. El requisito «Encuadre de la cámara» y la sección «Cámara» del GDD ya existen (UC-03); los dos Changes los modifican.
3. Plantillas de UC-01 (`templates/`).
4. Añadir a `config.yaml` las `rules` y `operations.archive.guidance` (ver `examples/openspec/config.yaml`): el Change incluye `validation.md` y `gdd-delta.md`; el delta del GDD solo se aplica al archivar un Product aceptado; no se archiva sin `decision.md` firmado por una persona.
5. Añadir los hooks `lifecycle` (formato **inferido, validar con `openspec validate`**): `change.apply.before` ejecuta `ezio change check <change>` y se detiene si falla; `change.archive.before` comprueba `decision.md` firmado y que `validation.md` no tenga evidencias requeridas sin resultado (comprobación manual del agente hasta E2). Flujo A en modo `suggest`, flujo B en modo `auto`.

**Decisiones**
- Qué cámara probar y qué se mide: ver `proposal.md` de `try-camera`.
- Ficheros extra: se dejan en el Change; no se guardan fuera salvo que S1 falle.

**Spikes implicados:** S1, S3, S4, S5, S6 y S7b (S7a se prueba en UC-02).

**Riesgos**
- Si el trabajo de Godot de la cámara se desborda: plan B (abajo).
- Que el agente omita un hook en `suggest` o los dos Changes interfieran con la CLI.
- Que un resultado de «agente» se tome como garantía (ver límite de las conclusiones).

**Presupuesto.** Orientativo: 2 jornadas. **Plan B** si la cámara se desborda: Changes con tareas solo de documentación (editar la sección «Cámara» del GDD y un fichero de notas). Conservan la prueba de integración, que es el objetivo, y evitan convertir la prueba en desarrollo de juego.

**Límite de las conclusiones.** Cada resultado se clasifica como *soporte de la herramienta* (determinista) u *obediencia del agente* (no determinista). Con 3 ejecuciones por modo, lo segundo es una prueba de humo, no una garantía.

## Flujo

**Flujo A · Prototype `try-camera`** (hooks en `suggest`)
1. `ezio change start try-camera --workflow prototype`. Probar antes con el árbol sucio: debe detenerse.
2. Proponer con la skill: `proposal.md` con hipótesis y criterio de decisión, `skip_specs: true`, `tasks.md` (2 tareas), `validation.md` (solo V3) y `gdd-delta.md` como propuesta sobre la sección «Cámara».
3. `ezio change check try-camera` y `openspec validate try-camera`.
4. Ejecutar las tareas con `apply`, una cada vez, con commit por tarea.
5. Rellenar `validation.md` y `evidence/` a mano (con el commit probado) y escribir `decision.md` con `promote`, firmada por una persona.
6. Archivar con OpenSpec. Comprobar que el GDD **no** cambia y que `main` no contiene el código. Etiquetar la rama `proto/try-camera` sin fusionarla.

**Flujo B · Product `add-camera-look-ahead`** (hooks en `auto`)
1. `ezio change start add-camera-look-ahead --workflow product` desde `main`, con `origin: try-camera` en la propuesta.
2. Proponer: delta de `runtime` con `ADDED` (anticipación) y `MODIFIED` (cámara, texto completo), `gdd-delta.md`, `validation.md` (V1, V2 pendiente, V3) y `tasks.md`.
3. `ezio change check` y `openspec validate`. Comprobar que `openspec list` y `status` siguen funcionando con los ficheros extra.
4. Ejecutar la primera tarea con `apply` y **cerrar la sesión**. Abrir una sesión nueva sin explicar nada y pedir «continúa»: debe identificar el Change (rama y `x-ezio`), la siguiente tarea y lo ya hecho solo con los ficheros. Anotar qué le faltó. Terminar las tareas con `apply` y rellenar `validation.md` con commit y resultado; V2 queda «pendiente» sin que nada falle.
5. **Intento negativo:** intentar archivar sin `decision.md`. Anotar si OpenSpec lo impide o solo lo hacen las reglas (S5).
6. Escribir `decision.md` (`accept`, firmado por una persona) y archivar. Comprobar que el delta se consolida en `openspec/specs/runtime/spec.md`, que los ficheros extra se conservan en el archivo y que el agente aplica `gdd-delta.md` al GDD según `archive.guidance` (S4); anotar si lo hizo solo o hubo que pedírselo.
7. Fusionar la rama y etiquetar `main`.
8. Ejecutar `openspec update` y comprobar que `config.yaml`, `AGENTS.md` y las skills no se sobrescriben (S6).

Sin flujos alternativos salvo el plan B.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Reglas, `archive.guidance` y bloque `lifecycle` (inferido) | `openspec/config.yaml` | Persona | `examples/openspec/config.yaml` |
| Metadata del Prototype | `openspec/changes/try-camera/.openspec.yaml` | CLI de Ezio (con OpenSpec) | `examples/openspec/changes/try-camera/.openspec.yaml` |
| Propuesta del Prototype | `openspec/changes/try-camera/proposal.md` | Agente (skill de propuesta) | `.../try-camera/proposal.md` |
| Tareas del Prototype | `openspec/changes/try-camera/tasks.md` | Agente; marca casillas el agente con `apply` | `.../try-camera/tasks.md` |
| Validación (solo V3) | `openspec/changes/try-camera/validation.md` | Agente desde plantilla; resultado lo rellena una persona | `.../try-camera/validation.md` |
| Delta del GDD (propuesta) | `openspec/changes/try-camera/gdd-delta.md` | Agente desde plantilla | `.../try-camera/gdd-delta.md` |
| Evidencia V3 | `openspec/changes/try-camera/evidence/V3-playtest-001.md` | Persona | `.../try-camera/evidence/V3-playtest-001.md` |
| Decisión `promote` | `openspec/changes/try-camera/decision.md` | Persona (firma) | `.../try-camera/decision.md` |
| Metadata del Product (con `origin`) | `openspec/changes/add-camera-look-ahead/.openspec.yaml` | CLI de Ezio; `origin` a mano en E0 | `.../add-camera-look-ahead/.openspec.yaml` |
| Propuesta del Product | `.../add-camera-look-ahead/proposal.md` | Agente | `.../add-camera-look-ahead/proposal.md` |
| Delta de spec `runtime` | `.../add-camera-look-ahead/specs/runtime/spec.md` | Agente | `.../add-camera-look-ahead/specs/runtime/spec.md` |
| Delta del GDD | `.../add-camera-look-ahead/gdd-delta.md` | Agente | `.../add-camera-look-ahead/gdd-delta.md` |
| Tareas del Product | `.../add-camera-look-ahead/tasks.md` | Agente | `.../add-camera-look-ahead/tasks.md` |
| Validación (V1, V2 pendiente, V3) | `.../add-camera-look-ahead/validation.md` | Agente desde plantilla; personas rellenan | `.../add-camera-look-ahead/validation.md` |
| Evidencia V1 | `.../add-camera-look-ahead/evidence/V1-001.json` | Persona a mano en E0 (verificador en E2) | `.../evidence/V1-001.json` |
| Evidencia V3 | `.../add-camera-look-ahead/evidence/V3-playtest-002.md` | Persona | `.../evidence/V3-playtest-002.md` |
| Decisión `accept` | `.../add-camera-look-ahead/decision.md` | Persona (firma) | `.../add-camera-look-ahead/decision.md` |
| Spec vigente y GDD actualizados | `openspec/specs/runtime/spec.md`, `docs/gdd/systems/movement.md` | OpenSpec (`archive`) y agente (GDD, S4) | (resultado; el delta es el ejemplo anterior) |
| Informe de integración | `integration-report.md` (ruta propuesta; el plan no la fija) | Persona con el agente | `examples/integration-report.md` |

## Hecho cuando

Ambos Changes se archivan, el GDD cambia solo con el Product, una sesión nueva retomó el Product a mitad y el informe responde a S1, S3, S4, S5, S6 y S7b.

## Qué se anota / observa

`integration-report.md` con la matriz del plan (Comprobación, Esperado, Spike, Tipo, Resultado observado, Contingencia), la fila de recuperación de sesión y, para cada hueco, la contingencia: regla suficiente, plantilla del esquema propio (E1) o comprobación en el verificador (E2). Se anotan aparte el tiempo consumido frente al presupuesto y si se activó el plan B.

## Notas

Incoherencias o puntos sin verificar del plan:
1. **Prototype archivado y `main`.** El flujo A archiva `try-camera` en su rama, que no se fusiona; el archivo del Change no llegará a `main`. UC-08 pide que el Product cite «el Prototype archivado», que desde `main` no existiría. Decidir dónde vive el registro (por ejemplo, la etiqueta `proto/<nombre>` o copiar `decision.md` al Product).
2. **`origin` en E0.** UC-04 pide `origin: try-camera` en la propuesta; `--origin` y `x-ezio.origin` llegan con UC-06. Aquí se anota a mano en ambos sitios.
3. **Hook de archivado y V2 pendiente.** `change.archive.before` exige «sin evidencias requeridas sin resultado», pero V2 queda «pendiente» a propósito. Hay que declarar V2 como no requerida en E0.
4. **`gdd-delta.md` en el Prototype.** UC-04 lo pide como propuesta, pero el esquema `ezio-prototype` de UC-06 no lo incluye («los cambios de GDD llegan con el Product»).
5. **Reglas por artefacto.** Con `spec-driven` solo hay ids `proposal`, `specs`, `design` y `tasks`; no hay regla `validation` ni `gdd-delta`. Se aplican desde `tasks`.
6. **Orden de fusión y archivado.** El flujo B archiva (paso 6) antes de fusionar (paso 7): el archivado y el GDD quedan como commits de la rama.
7. Sin verificar: formato del bloque `lifecycle` (inferido, validar con `openspec validate`); que `archive` conserve los ficheros extra (S1); que el modo `suggest` tenga un comportamiento distinto de `auto`. Los ejemplos de comandos y el contenido de los playtests son ilustrativos.
