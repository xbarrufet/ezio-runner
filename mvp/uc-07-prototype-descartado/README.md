# UC-07 · Prototype descartado: corrección lateral en el aire

## Objetivo
Ejercitar el camino de **descarte**: qué se conserva, qué queda fuera del producto y si el motivo es recuperable más tarde. Change `correccion-lateral`, workflow `prototype`.

## Etapa y dependencias
- Etapa: **E1**.
- Previos: UC-06 (esquema `ezio-prototype`), UC-03 (`baseline`; el salto ya lee sus valores de datos, así que el prototipo no depende de nada que se pierda).
- Posteriores: UC-08 (el otro Prototype), UC-12 (revisión). Criterio go de E1: el motivo del descarte se reconstruye desde una sesión nueva.

## Plan
- **Preparación:** etiqueta `baseline`, esquemas propios validados, CLI con el mapeo de UC-06, plantillas de `validation` y `decision`.
- **Decisiones:** quién firma (persona: Ana o Leo); umbrales de la hipótesis fijados antes del playtest; V2 «no aplica» justificado.
- **Spikes implicados:** S3 (Prototype sin specs, ahora con esquema propio), S1 (ficheros extra), S5 (decisión), S7b (hooks distinguen descarte de aceptación).
- **Riesgos:** que `openspec archive` rechace un Change sin specs; que el resultado real no sea el descarte (ver plan alternativo); que el archivo del Change no llegue a `main` si la rama no se fusiona.

## Flujo
1. `ezio change start correccion-lateral --workflow prototype` desde `baseline`. `proposal.md`: petición, **hipótesis medible**, alcance, exclusiones y criterio de decisión.
2. `tasks.md`: variante controlada por un parámetro de datos y selector en la build de playtest.
3. `validation.md`: V1 manual y V3 (playtest comparativo con el baseline). V2 «no aplica» con justificación.
4. Ejecutar las tareas con `apply`, una cada vez, con commit por tarea.
5. Playtest. Una persona rellena la evidencia V3 y firma `decision.md` con el motivo.
6. Con decisión `discard`:
   1. Etiquetar la punta de la rama `proto/correccion-lateral` y no fusionar.
   2. Archivar con OpenSpec y comprobar que no cambia nada bajo `openspec/specs/` ni `docs/gdd/`.
   3. Comprobar que `main` no contiene código del experimento (`git diff baseline..main` sin cambios del prototipo). Ver `examples/git-comprobaciones.md`.
7. **Prueba de memoria:** sesión nueva, pregunta «¿por qué descartamos la corrección lateral?»; debe responder solo con el Change archivado. Ver `examples/prueba-de-memoria.md`.

**Flujo alternativo (si la decisión real no es el descarte).** El resultado del playtest no se decide de antemano. Si la decisión real es promover, el camino de descarte se prueba con un Change de humo (`smoke-descarte`) y una decisión `discard` marcada explícitamente como prueba técnica, no como decisión de diseño. Se anota en el informe. Ver `examples/openspec/changes/smoke-descarte/`.

## Artefactos
| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Metadata del Change | `openspec/changes/correccion-lateral/.openspec.yaml` | CLI de Ezio (`ezio change start`) | `examples/openspec/changes/correccion-lateral/.openspec.yaml` |
| Propuesta | `.../proposal.md` | Agente (skill de propuesta) con la persona | `.../proposal.md` |
| Tareas | `.../tasks.md` | Agente | `.../tasks.md` |
| Validación | `.../validation.md` | Agente (plantilla) y persona (V1/V3) | `.../validation.md` |
| Evidencia V3 | `.../evidence/V3-playtest-001.md` | Persona | `.../evidence/V3-playtest-001.md` |
| Decisión | `.../decision.md` | Persona | `.../decision.md` |
| Etiqueta | `proto/correccion-lateral` | Persona (git) | `examples/git-comprobaciones.md` |
| Change archivado | `openspec/changes/archive/<fecha>-correccion-lateral/` | OpenSpec (`openspec archive`) | (mismos ficheros) |
| Change de humo (alternativo) | `openspec/changes/smoke-descarte/` | CLI de Ezio y persona | `examples/openspec/changes/smoke-descarte/` |

## Hecho cuando
Hay decisión humana firmada; `main`, las specs y el GDD no cambian; y una sesión nueva reconstruye el motivo del descarte solo con el archivo.

## Qué se anota / observa
- Si `openspec archive` acepta un Change sin specs.
- Dónde quedan las evidencias y si el motivo se encuentra con facilidad.
- Si los hooks y reglas distinguen el descarte de la aceptación (p. ej. no aplicar `gdd-delta`, no exigir tests).
- Qué ficheros necesitó la sesión de la prueba de memoria y qué le faltó.

## Notas
- Los ficheros de ejemplo de `correccion-lateral` están en su ruta de trabajo; tras archivar pasan a `openspec/changes/archive/` (el nombre con fecha es una suposición, sin verificar).
- Incoherencia del plan: el flujo pide archivar con OpenSpec sin fusionar la rama, pero el Change vive en la rama del Prototype; el plan no dice cómo llega el archivo a `main`. Se anota; propuesta a validar: un commit solo con `openspec/changes/archive/`.
- Incoherencia: `skip_specs: true` se documenta para el esquema estándar; con `ezio-prototype` (sin artefacto `specs`) puede sobrar. Se mantiene por seguridad.
- Los umbrales y cifras del playtest son inventados e ilustrativos. Los comandos Git son bocetos sin ejecutar.
- Sin verificar: que el hook de archive distinga `discard` de `accept` (S7b).
