# UC-08 · Prototype promovido a Product: doble impulso y análisis de la promoción

## Objetivo
Ejercitar el camino de **promoción** e identificar qué se conserva y qué se crea al convertir un experimento en producto. Change `doble-impulso`, workflow `prototype`.

## Etapa y dependencias
- Etapa: **E1**.
- Previos: UC-06 (esquema `ezio-prototype` con «Traspaso a Product»); UC-07 recomendable antes (camino de descarte); UC-03 (`baseline`).
- Posteriores: UC-09 (Product `doble-salto`, `--origin doble-impulso`), que parte de la tabla de promoción y del traspaso.

## Plan
- **Preparación:** `baseline`, esquemas propios, hipótesis con umbrales fijados antes del playtest, plantilla de `decision.md` con la sección de traspaso.
- **Decisiones:** qué variante se evalúa (`max_air_jumps`); quién firma; si el playtest favorece otra variante, el Product de UC-09 pasa a esa variante con la misma estructura (un requisito nuevo y uno modificado).
- **Spikes implicados:** S1 (ficheros extra y `promoted_to` al archivar), S3, S5, S7b.
- **Riesgos:** traspaso incompleto; copiar código del prototipo al Product; que `promoted_to` no tenga sitio en `.openspec.yaml` (se usa `x-ezio.promoted_to`, inferido).

## Flujo
1. `ezio change start doble-impulso --workflow prototype` desde `baseline`. Hipótesis medible: «un impulso adicional en el aire permite corregir la trayectoria y se percibe como control, sin eliminar el riesgo de los obstáculos».
2. `tasks.md`: variante de doble impulso controlada por `max_air_jumps` en los datos y selector en la build de playtest.
3. `validation.md` (V1 manual y V3), ejecución con `apply`, playtest y `decision.md`.
4. Con decisión `promote`: etiquetar `proto/doble-impulso`, no fusionar, archivar con `promoted_to` anotado y comprobar que `main` no contiene código del experimento.
5. **Traspaso a Product.** Sección de `decision.md` con: variante y valores de datos (p. ej. `max_air_jumps = 1`); aprendizajes del playtest; decisiones tomadas y preguntas abiertas (p. ej. caída desde una plataforma sin salto inicial); alcance, exclusiones y criterios de aceptación candidatos; qué se reutiliza y qué se reescribe.
6. **Análisis de la promoción:** registrar qué se mantiene (referenciado, no copiado) y qué se crea de nuevo. Se descarta: selector de variantes, código de otras variantes, herramientas de depuración del playtest y flags experimentales. Ver `examples/analisis-promocion.md`.
7. Evaluar qué debería automatizar o comprobar Ezio en la promoción (observación, no implementación): que `origin` apunte a un Prototype archivado con decisión `promote`, que el traspaso esté completo y que el Product parta de `main`. Anotar cuáles se repiten o se olvidan. Ver `examples/observaciones-promocion.md`.

## Artefactos
| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Metadata | `openspec/changes/doble-impulso/.openspec.yaml` | CLI de Ezio | `examples/openspec/changes/doble-impulso/.openspec.yaml` |
| Propuesta | `.../proposal.md` | Agente con la persona | `.../proposal.md` |
| Tareas | `.../tasks.md` | Agente | `.../tasks.md` |
| Validación | `.../validation.md` | Agente y persona | `.../validation.md` |
| Evidencia V3 | `.../evidence/V3-playtest-001.md` | Persona | `.../evidence/V3-playtest-001.md` |
| Decisión con traspaso | `.../decision.md` | Persona | `.../decision.md` |
| Etiqueta | `proto/doble-impulso` | Persona (git) | (comando en la nota de abajo) |
| Tabla de promoción | informe de UC-08 | Persona | `examples/analisis-promocion.md` |
| Observaciones | informe de UC-08 | Persona | `examples/observaciones-promocion.md` |

Boceto de comandos sin ejecutar: `git tag proto/doble-impulso change/doble-impulso`, `openspec archive doble-impulso`, `git diff --stat baseline..main -- game tests` (esperado: sin cambios del prototipo).

## Hecho cuando
Hay decisión `promote` firmada, `main` no contiene código experimental y la lista de elementos a mantener y crear está completa y alimenta el Product de UC-09.

## Qué se anota / observa
- Si el traspaso bastó para redactar la propuesta de UC-09 sin releer el prototipo.
- Qué elementos se repitieron u olvidaron en la promoción (lista de observaciones).
- Si `archive` conserva evidencias y la sección de traspaso.

## Notas
- Incoherencia del plan: el flujo dice archivar con `promoted_to` anotado, pero el Product aún no existe al archivar; el valor (`doble-salto`) se conoce por convención. Dónde se guarda `promoted_to` no está definido: se propone `x-ezio.promoted_to` (inferido, validar con `openspec validate`).
- Igual que en UC-07: cómo llega el archivo a `main` si la rama no se fusiona no está detallado; y `skip_specs: true` puede sobrar con `ezio-prototype`.
- El nombre «doble-impulso» (Prototype) frente a «doble-salto» (Product) es intencionado.
- Cifras de playtest, hashes y fechas son ilustrativos; los comandos Git son bocetos sin ejecutar.
