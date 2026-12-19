# UC-01 · Configurar OpenSpec para Pochili Runner

## Objetivo

Dejar el repositorio del juego listo para trabajar con OpenSpec y con el método de Ezio: `openspec init`, `openspec/config.yaml` (contexto, reglas por artefacto y guías de `apply` y `archive`), `AGENTS.md` con las mismas reglas y el procedimiento de arranque de sesión, y las plantillas manuales `decision.md`, `validation.md` y `gdd-delta.md` que se usarán desde el primer Change.

## Etapa y dependencias

- Etapa: **E0** (pieza M1 y plantillas manuales de M2).
- UCs previos: ninguno.
- UCs posteriores: UC-02 (CLI mínima; añade el hook S7a al `config.yaml`), UC-03 (usa la plantilla `decision.md` y `archive.guidance`), UC-04 (añade hooks `apply`/`archive`, usa las tres plantillas), UC-06 (traslada plantillas y reglas propias de cada workflow a los esquemas).

## Plan

- **Preparación:** repositorio Git del juego inicializado; OpenSpec 2.4.0 instalado.
- **Decisiones:**
  - Esquema por defecto `spec-driven` en `config.yaml` (único para todo el proyecto; la distinción Prototype/Product llega con la CLI y, en E1, con esquemas propios).
  - `context` y `rules` cortos y accionables; `apply.guidance` y `archive.guidance` son consejos aditivos, no comprobaciones obligatorias.
  - `CLAUDE.md` solo remite a `AGENTS.md`, para no duplicar reglas entre agentes.
  - Regla de contenido: el GDD describe intención y sensación sin cifras; lo verificable vive en las specs.
- **Spikes implicados:** S6 (¿se puede fijar la versión de OpenSpec?). Se anota la versión usada; el resto de spikes se prueban en UC-02 y UC-04.
- **Riesgos:** que el agente ignore las guías (no son bloqueos); que `AGENTS.md` y `config.yaml` diverjan con el tiempo; que las plantillas resulten pesadas para Changes pequeños (por eso `decision.md` puede ser de tres líneas).

## Flujo

1. `openspec init` en el repositorio del juego; fijar y anotar la versión de OpenSpec (S6).
2. Redactar `config.yaml`: `context` (Godot 4, GDScript, el mundo calcula y la vista representa, datos en `game/data`) y `rules` por artefacto.
3. Redactar `operations.apply.guidance`: una sola tarea, comprobar criterios, commit `<change>/<n>: título`, parar y reportar.
4. Redactar `operations.archive.guidance`: no archivar sin `decision.md` firmado por una persona. Al archivar, `openspec archive` consolida el delta de specs.
5. Crear las plantillas manuales en `templates/`: `decision.md` (decisión · responsable · fecha · justificación · evidencias), `validation.md` (nivel V1/V2/V3 · criterio · evidencia · resultado · commit; para V2, además escenario y comando) y `gdd-delta.md` (sección · texto actual · texto propuesto). Para un Change pequeño, `decision.md` puede ser de tres líneas.
6. Redactar `AGENTS.md` con las mismas reglas y el procedimiento de arranque de sesión, e incluir la regla de contenido (GDD sin cifras; comportamiento verificable en las specs). Crear `CLAUDE.md` que remita a `AGENTS.md`.
7. Abrir una sesión nueva y preguntar qué reglas sigue y cuál es el siguiente paso.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo en `examples/` |
| --- | --- | --- | --- |
| Estructura OpenSpec | `openspec/` | CLI de OpenSpec (`openspec init`) | (generado por la herramienta) |
| Configuración | `openspec/config.yaml` | Persona (con ayuda del agente) | `examples/openspec/config.yaml` |
| Reglas para agentes | `AGENTS.md` | Persona | `examples/AGENTS.md` |
| Remisión a AGENTS | `CLAUDE.md` | Persona | `examples/CLAUDE.md` |
| Plantilla de decisión | `templates/decision.md` | Persona | `examples/templates/decision.md` |
| Plantilla de validación | `templates/validation.md` | Persona | `examples/templates/validation.md` |
| Plantilla de delta del GDD | `templates/gdd-delta.md` | Persona | `examples/templates/gdd-delta.md` |

## Hecho cuando

Una sesión nueva describe el método sin ayuda.

## Qué se anota / observa

- Versión de OpenSpec fijada (S6) y cómo se fijó (o que solo se documenta).
- Respuesta literal de la sesión nueva: reglas citadas, siguiente paso propuesto y qué olvidó.
- Si el agente lee `CLAUDE.md` y sigue la remisión a `AGENTS.md`.
- Plantillas que resultaron pesadas o ambiguas.

## Notas

- El bloque `lifecycle` (hooks) no se configura en este UC; llega en UC-02 (S7a, inferido) y UC-04 (S7b).
- Sin verificar: que `rules` por ID de artefacto se apliquen igual con todos los agentes; son instrucciones para las skills, no comprobaciones.
- Incoherencia menor del plan: UC-01 pide que `archive.guidance` exija `decision.md` firmado, pero las guías son consejos aditivos y no bloquean; el bloqueo real se estudia en S5 (UC-04). El ejemplo lo redacta como consejo.
- Los ejemplos de `config.yaml` solo usan claves verificadas en OpenSpec 2.4.0.
