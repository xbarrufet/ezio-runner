<!-- ILUSTRATIVO: PLANTILLA del re-test con esquemas propios (UC-06 paso 11). Marcadores a rellenar. -->
# Re-test con esquemas propios

Fecha: <AAAA-MM-DD> · OpenSpec: <version> · Commit: <sha>
Changes de humo (se descartan): `smoke-product` (`ezio-product`) y `smoke-prototype` (`ezio-prototype`).
Tipo: Herramienta (determinista) o Agente (no determinista; 3 ejecuciones por modo es prueba de humo).

| Spike | Comprobacion | Esquema | Esperado | Resultado | Tipo | Notas |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | `validate`, `list`, `status` y `archive` toleran validation/decision/gdd-delta/evidence | ambos | Sin errores; ficheros conservados | <...> | Herramienta | |
| S2 | Las skills propose/apply/archive respetan el esquema propio y sus artefactos | ambos | Generan los artefactos nuevos y siguen `apply.instruction` | <...> | Agente | desde Claude Code y Codex |
| S4 | El agente aplica `gdd-delta` al archivar un Product aceptado (y no un Prototype) | ambos | Solo en Product | <...> | Agente | si falla, tarea final en `tasks` |
| S5 | Un `decision` pendiente impide archivar | ambos | Bloquea, o solo lo hace la regla | <...> | Herramienta | decide `apply.requires` |
| S7a | Guardia `change.create.before` | ambos | Redirige a `ezio change start` | <...> | Agente | `suggest` x3, `auto` x3 |
| S7b | Hooks `apply.before` y `archive.before` | ambos | El agente ejecuta los comandos | <...> | Agente | `suggest` x3, `auto` x3 |
| V2 | Cadena `validation.md` -> hook -> Godot -> evidencia -> actualizacion | ambos | Evidencia con commit; resultado actualizado | <...> | Agente | usa `jump_single` |

## Extra
- `openspec schema validate ezio-product` y `ezio-prototype`: <resultado>
- `openspec init --tools` soporta Claude Code y Codex: <si/no>
- Eleccion de workflow desde Claude Code y desde Codex (`ezio change start` y despues la skill): <resultado>
- Ficheros no sobrescritos por `openspec update`: <resultado>

## Conclusion
Huecos del grupo de control (UC-04) cubiertos por el esquema: <lista> · Pendientes (E2): <lista>
