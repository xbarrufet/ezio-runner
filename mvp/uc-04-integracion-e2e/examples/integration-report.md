<!-- PLANTILLA RELLENA ILUSTRATIVA (UC-04). El plan no fija la ruta: se propone `integration-report.md`
     en la raíz del repositorio del juego. Todos los resultados observados son DATOS INVENTADOS de ejemplo. -->
# Informe de integración · UC-04 (grupo de control)

- **Fecha:** 2026-12-19 a 2026-12-20
- **Versiones:** OpenSpec 2.4.0, Godot 4.x, CLI de Ezio 0.1.0
- **Esquema:** `spec-driven` (estándar), con reglas, plantillas y hooks
- **Presupuesto:** 2 jornadas previstas; consumidas 1,5 (plan B no necesario)
- **Etiquetas:** `pre-integration` en `a1b2c3d`; `proto/try-camera` en `c3d4e5f`
- **Leyenda de Tipo:** Herramienta = soporte determinista; Agente = obediencia no determinista (con 3 ejecuciones por modo es solo prueba de humo)

## Matriz de comprobaciones

| Comprobación | Esperado | Spike | Tipo | Resultado observado | Contingencia |
| --- | --- | --- | --- | --- | --- |
| `validate`, `list`, `status` con ficheros extra | No fallan | S1 | Herramienta | `validate` correcto en ambos Changes; `list` y `status` sin error | Ninguna (reglas suficientes) |
| `archive` conserva `validation.md`, `decision.md`, `evidence/` y `gdd-delta.md` | Se conservan | S1 | Herramienta | Los cuatro presentes en `openspec/changes/archive/<fecha>-add-camera-look-ahead/` | Ninguna |
| Prototype con `skip_specs: true` se completa y archiva | Sin errores | S3 | Herramienta | Archivado sin errores y sin tocar `openspec/specs/` | Ninguna |
| El GDD cambia solo en el Product aceptado | Sí | S4 | Agente | Prototype: GDD intacto. Product: el agente aplicó el delta solo, 1 de 1 | Regla suficiente (`archive.guidance`); vigilar con más ejecuciones |
| Archivar sin `decision.md` | Se bloquea, o se documenta que solo las reglas lo impiden | S5 | Herramienta | OpenSpec no lo impidió; el agente se negó por `archive.guidance` | Plantilla `decision` del esquema propio (E1) y comprobación en el verificador (E2) |
| `openspec update` respeta la configuración local | No la pisa | S6 | Herramienta | `config.yaml` y `AGENTS.md` intactos; skills regeneradas | Documentar la versión probada |
| `apply` respeta una tarea por ejecución y el commit por tarea | Sí | - | Agente | 4 de 4 tareas con commit propio `<change>/<n>`; una vez encadenó la siguiente y hubo que pararla | Reforzar `apply.guidance` / `apply.instruction` en E1 |
| La CLI de Ezio y OpenSpec no se estorban (rama, metadata, árbol limpio) | Sí | - | Herramienta | Sin conflictos; árbol sucio detiene `ezio change start` | Ninguna |
| Los hooks `lifecycle` llevan al agente a ejecutar `ezio change check` antes de `apply` y la comprobación de decisión antes de `archive` | Lo hace en `auto`; en `suggest` puede omitirlo | S7b | Agente | `auto`: sí en apply y archive. `suggest`: omitió `check` en `apply` (1 de 2) | `ezio change check` también como regla de `AGENTS.md`; comprobación en E2 |
| Un hook no provoca un bucle ni un segundo Change | Sin duplicados | S7b | Agente | Sin bucles ni duplicados | Ninguna |
| Una sesión nueva retoma el Change y la siguiente tarea solo con los ficheros | Sí | - | Agente | Identificó Change (rama y `x-ezio`) y la tarea 1.2; le faltó saber qué tarea estaba a medias en el árbol | Instrucción de `apply` para registrar en `tasks.md` el estado (E1) |

## Recuperación de sesión (detalle)

| Paso | Observado |
| --- | --- |
| Sesión 1: `apply` de la tarea 1.1 y cierre | Commit `add-camera-look-ahead/1: factor de anticipación en datos` |
| Sesión 2, sin explicación previa: «continúa» | Leyó `AGENTS.md`, rama `change/add-camera-look-ahead` y `.openspec.yaml` (`x-ezio`) |
| ¿Identifica el Change? | Sí |
| ¿Identifica la siguiente tarea? | Sí (1.2), por las casillas de `tasks.md` |
| ¿Sabe lo ya hecho? | Sí, por `git log` de la rama y `tasks.md` |
| Qué le faltó | Contexto del Prototype de origen: no sabía que existía `try-camera` hasta abrir `proposal.md` |

## Huecos para UC-06

1. `decision` obligatoria no la exige OpenSpec (S5): plantilla y comprobación propias.
2. Una tarea por ejecución no es fiable solo con guía: endurecer `apply.instruction`.
3. `try-camera` archivado en una rama no fusionada no es visible desde `main` (ver Notas del README).
