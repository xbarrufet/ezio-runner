# UC-03 · Preparar el proyecto y el baseline

## Objetivo

Crear manualmente el proyecto Godot de Pochili Runner a partir del template acordado, redactar el GDD mínimo y obtener un baseline jugable: un primer Change Product (`create-minimal-world`) que prueba el flujo `ezio change start` → skill de propuesta → `apply` → `archive` sobre una modificación pequeña, la spec `movement` escrita a mano como contrato retroactivo, la implementación de auto-run y salto simple, y la etiqueta `baseline`.

## Etapa y dependencias

- Etapa: **E0**.
- UCs previos: UC-01 (config, plantillas), UC-02 (CLI instalada en el proyecto; precondición).
- UCs posteriores: UC-04 (parte de `baseline`, `runtime` y `movement` consolidados y de la sección «Cámara»), UC-05 (escena sobre la que corre el spike V2), UC-07 a UC-09 (modifican `movement`).

## Plan

- **Preparación:** UC-02 completado; template de proyecto Godot acordado para el piloto (versión del motor, carpetas, escena principal, datos, comandos).
- **Decisiones:**
  - La creación del proyecto no se automatiza todavía; la skill `project_definition` es una posible evolución.
  - El mundo mínimo es un Change **Product** (comportamiento observable en un delta de `runtime`); `skip_specs: true` queda para scaffolding puro.
  - `movement` se escribe a mano tras archivar, como contrato retroactivo fuera del flujo de Changes (a propósito); se anota como tal.
  - El Change del mundo es anterior al de movimiento para probar la skill de desarrollo y fijar una escena real.
  - Regla de contenido del GDD: intención y sensación, sin cifras (`TODO(<tema>)` para lo no decidido).
- **Spikes:** ninguno formal. Se observa cómo se comporta la skill `apply` sin hooks (todavía no hay hooks de `apply` ni `archive`).
- **Riesgos:** formato incorrecto en la spec escrita a mano (se detecta con `openspec validate --specs --strict`); cifras o comportamiento colados en el GDD; que la spec `movement` describa un comportamiento que luego no se implementa tal cual.

## Flujo

1. Crear manualmente el proyecto Godot desde el template: versión del motor, carpetas, escena principal, ubicación de datos y comandos de ejecución.
2. Registrar las decisiones del template en `project-definition.md` (o `.yaml`). Es el contrato de creación del proyecto.
3. Redactar `docs/gdd/vision.md` (corto) y `docs/gdd/systems/movement.md` con la intención, incluida una sección «Cámara» breve (cámara fija que encuadra plano y entidad). Lo no decidido queda como `TODO`.
4. Crear el Change Product del mundo mínimo en dos pasos: (a) `ezio change start create-minimal-world --workflow product` prepara rama y carpeta (delega en `openspec new change`; el Change se crea una vez); (b) la skill de propuesta redacta `proposal.md`, el delta de specs y `tasks.md`. El delta de `runtime` incluye plano con colisión, entidad sobre el plano, **cámara fija que encuadra plano y entidad** (requisito propio con escenario `WHEN / THEN`) y representación visible.
5. Ejecutar el Change con la skill `apply`, una tarea cada vez.
6. Aceptar solo cuando la escena arranque, plano y entidad sean visibles y estén encuadrados, y la entidad permanezca sobre el plano en condiciones iniciales reproducibles. Una persona firma un `decision.md` mínimo (plantilla de UC-01).
7. `openspec archive`: el delta se consolida en `openspec/specs/runtime/spec.md`. Después crear a mano `openspec/specs/movement/spec.md` con avance automático y salto desde el suelo (escenarios `WHEN / THEN`).
8. Revisar que el GDD cumple la regla de contenido de `AGENTS.md`; mover a las specs lo que no la cumpla.
9. Implementar auto-run y salto simple, con valores en un `Resource` y reglas separadas de la vista.
10. Ejecutar `openspec validate --specs --strict`; comprobar a mano los escenarios, ejecutar build y tests, y etiquetar `baseline`.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo en `examples/` |
| --- | --- | --- | --- |
| Definición del proyecto | `project-definition.md` | Persona | `examples/project-definition.md` |
| GDD: visión | `docs/gdd/vision.md` | Persona | `examples/docs/gdd/vision.md` |
| GDD: movimiento (con «Cámara») | `docs/gdd/systems/movement.md` | Persona | `examples/docs/gdd/systems/movement.md` |
| Metadatos del Change | `openspec/changes/create-minimal-world/.openspec.yaml` | CLI de Ezio | `examples/openspec/changes/create-minimal-world/.openspec.yaml` |
| Propuesta | `openspec/changes/create-minimal-world/proposal.md` | Agente (skill de propuesta) | `.../proposal.md` |
| Delta de `runtime` | `openspec/changes/create-minimal-world/specs/runtime/spec.md` | Agente (skill de propuesta) | `.../specs/runtime/spec.md` |
| Tareas | `openspec/changes/create-minimal-world/tasks.md` | Agente (skill de propuesta) | `.../tasks.md` |
| Validación | `openspec/changes/create-minimal-world/validation.md` | Persona / agente (plantilla de UC-01) | `.../validation.md` |
| Decisión firmada | `openspec/changes/create-minimal-world/decision.md` | Persona (Ana, tutora) | `.../decision.md` |
| Spec vigente `runtime` | `openspec/specs/runtime/spec.md` | OpenSpec (`openspec archive`) | `examples/openspec/specs/runtime/spec.md` |
| Spec vigente `movement` | `openspec/specs/movement/spec.md` | Persona (a mano, contrato retroactivo) | `examples/openspec/specs/movement/spec.md` |
| Código, datos y etiqueta `baseline` | `scenes/`, `game/`, tag Git | Agente / persona | (no se ilustra) |
| Nota sobre SHALL en español | (referencia, no es artefacto del juego) | — | `examples/NOTA-SHALL-en-espanol.md` |

## Hecho cuando

El proyecto arranca desde el template; el mundo y la entidad son visibles con la cámara fija; el juego se puede jugar dos minutos sin errores; cada requisito tiene escenarios observables; y `openspec validate --specs --strict` pasa.

## Qué se anota / observa

- Si `ezio change start` + skill de propuesta continúan el Change sin crear otro.
- Si la skill `apply` respeta una tarea cada vez y el formato de commit sin hooks.
- Errores de formato de `validate` en `movement` y en `runtime`.
- Qué decisiones del template resultaron estables (para decidir si merece la skill `project_definition`).
- Cifras o comportamiento detectados en el GDD y movidos a specs.

## Notas

- Ejemplos de código y comandos: bocetos sin ejecutar. Datos inventados (hashes, fechas, responsables).
- Incoherencia del plan: el paso 7 consolida `runtime` pero el requisito de cámara y el de «Entidad jugable» se redactan antes de que exista código de movimiento; `movement` es un contrato sobre comportamiento aún no implementado y el paso 10 exige que `validate --strict` pase; solo comprueba formato, no que el comportamiento exista.
- El plan nombra «carga de escena, mundo, cámara y representación» como contenido de `runtime`, pero el canon fija cuatro requisitos y ninguno es de «representación visible»; se refleja en la propuesta y las tareas, y los escenarios cubren la visibilidad. Revisar si debe ser requisito propio.
- El plan menciona `project-definition.md` o `.yaml` sin decidir; el ejemplo usa `.md`.
- El plan sitúa la firma de `decision.md` como requisito de `archive.guidance`, que es un consejo, no un bloqueo (S5 se prueba en UC-04); aquí lo cumple la persona.
- El orden: el GDD del paso 3 se escribe antes de que el Change cree la cámara; la revisión del paso 8 puede forzar cambios retroactivos.
- Sin verificar: que `openspec archive` acepte el delta de una capability nueva con `## Purpose` en el formato exacto del ejemplo; confirmar con `openspec validate create-minimal-world` antes de archivar.
- Los requisitos usan SHALL en inglés dentro de texto en español; ver `examples/NOTA-SHALL-en-espanol.md`.
