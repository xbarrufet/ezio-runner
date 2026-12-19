# UC-06 · Diseñar los esquemas propios

## Objetivo
Crear dos esquemas de OpenSpec, `ezio-product` y `ezio-prototype`, de modo que cada workflow lleve sus artefactos y reglas propios, la CLI de Ezio los elija al crear el Change y las skills los respeten (S2).

## Etapa y dependencias
- Etapa: **E1** (primer caso de uso).
- Previos: UC-02 (CLI), UC-04 (huecos del grupo de control; resultados de S4, S5, S7a y S7b).
- Posteriores: UC-07, UC-08 y UC-09 usan estos esquemas.

## Plan
- **Preparación:** `integration-report.md` de UC-04 con la lista de huecos; CLI de UC-02 instalada; versión de OpenSpec anotada.
- **Decisiones:**
  - Qué entra: solo lo que se echó en falta en UC-04.
  - `decision` no es requisito de `apply` si S5 mostró que un artefacto pendiente impide archivar; si no, la comprobación pasa a la instrucción de `archive`.
  - Tarea final «aplicar el delta del GDD» solo si S4 mostró que el agente no lo aplica.
  - S8: se adopta un preset solo si simplifica.
- **Spikes:** S2 (skills y esquema propio), S8 (presets); re-test de S1, S4, S5, S7a, S7b y la cadena V2 de UC-05.
- **Riesgos:** esquemas experimentales (la API puede cambiar); el fork puede divergir (PROBABLE que `openspec update` no lo sincronice, NO verificado); las skills pueden ignorar artefactos nuevos (contingencia: skills propias que las envuelvan); comprobar que `openspec init --tools` soporta Claude Code y Codex.

## Flujo
1. Decidir qué entra a partir de los huecos de UC-04 y de S4, S5, S7a y S7b. No añadir nada que no se haya echado en falta.
2. `openspec schema fork spec-driven ezio-product` y `openspec schema init ezio-prototype`. Registrar la versión de OpenSpec en el fork y mantener el diff mínimo contra `spec-driven` (ver `FORK.md`); revisar el diff al subir de versión.
3. `ezio-product`: añadir `gdd-delta`, `validation` y `decision`; redefinir `apply.instruction` (una tarea, commit, parar); fijar `apply.requires` y el momento de `decision` según S5; añadir tarea final del GDD si S4 lo exige.
4. `ezio-prototype`: `proposal` (con hipótesis) → `tasks` → `validation` → `decision`; sin specs ni `gdd-delta`.
5. Plantillas: `validation.md` por niveles (V2 con escenario y comando, formato de UC-05); `gdd-delta.md` como en UC-01; `decision.md` de `ezio-prototype` con «Traspaso a Product», obligatoria solo con `promote`.
6. Mover a la `instruction` de cada esquema las reglas propias del workflow; `config.yaml` conserva solo lo común.
7. Documentar en `AGENTS.md` dónde vive cada regla (esquema, `config.rules`, hooks, `AGENTS.md`).
8. Actualizar la CLI: `product` → `ezio-product`, `prototype` → `ezio-prototype`, `--origin <change>` en `x-ezio.origin`, tests nuevos.
9. S8: probar `openspec preset` con `new change --preset`; adoptar solo si simplifica.
10. `openspec schema validate` de ambos esquemas.
11. Re-verificar con un Change de humo por esquema: S1, S4, S5, S7a, S7b y cadena V2; resolver S2; comprobar la elección de workflow desde Claude Code y Codex.

## Artefactos
| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Esquema Product | `openspec/schemas/ezio-product/schema.yaml` y `templates/` | OpenSpec (`schema fork`) + persona | `examples/openspec/schemas/ezio-product/` |
| Esquema Prototype | `openspec/schemas/ezio-prototype/schema.yaml` y `templates/` | OpenSpec (`schema init`) + persona | `examples/openspec/schemas/ezio-prototype/` |
| Registro de versión y diff | `openspec/schemas/FORK.md` | Persona | `examples/openspec/schemas/FORK.md` |
| Mapeo workflow → esquema y `--origin` | `tools/ezio-cli/` | Persona/agente (CLI de Ezio) | `examples/tools/ezio-cli/schema_mapping.py` |
| Tabla «dónde vive cada regla» | `AGENTS.md` | Persona | `examples/AGENTS-reglas.md` |
| Informe S8 | `spikes/s8-presets-report.md` | Persona | `examples/spikes/s8-presets-report.md` |
| Informe del re-test | `reports/retest-esquemas-propios.md` | Persona/agente | `examples/reports/retest-esquemas-propios.md` |

## Hecho cuando
Ambos esquemas validan, S2 y S8 están resueltos, S1, S4, S5, S7a y S7b se han re-verificado con los esquemas propios y el workflow se elige correctamente desde los dos agentes.

## Qué se anota / observa
- Cada resultado clasificado como herramienta (determinista) u obediencia del agente (3 ejecuciones por modo, prueba de humo).
- Si el diff contra `spec-driven` se mantiene mínimo; versión de OpenSpec del fork.
- Si `openspec update` toca los esquemas (se comprueba al subir de versión).
- Qué reglas acabaron en esquema, `config`, hooks y `AGENTS.md`.
- Si el esquema aporta algo frente al grupo de control (alimenta UC-12).

## Notas
- Los `schema.yaml` de ejemplo son bocetos: los artefactos heredados (`proposal`, `specs`, `design`, `tasks`) están resumidos; el fork real parte del fichero que genera `openspec schema fork`. Validar con `openspec schema validate`.
- Los hooks `lifecycle` (formato inferido) y el contenido de `AGENTS.md` se tratan en UC-01/UC-04; aquí solo se reparte dónde vive cada regla.
- Incoherencia leve del plan: el esquema `ezio-prototype` no tiene artefacto `specs`, pero el plan (UC-04, esquema estándar) usa `skip_specs: true`; los ejemplos de UC-07/08 lo mantienen en `.openspec.yaml` por seguridad. A confirmar si `ezio-prototype` lo necesita.
- La sección 2 del plan dice que S2, S8 y el re-test quedan en UC-06, y S7a se prueba en UC-02, pero el paso 11 los re-verifica aquí: se interpreta como repetición con los esquemas propios.
- Sin verificar: que `schema fork` no se sincronice con `openspec update`; que la ruta del paquete en `FORK.md` sea correcta; que las skills lean `apply.instruction` del esquema.
