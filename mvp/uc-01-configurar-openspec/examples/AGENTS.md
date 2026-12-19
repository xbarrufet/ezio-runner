<!-- EJEMPLO ILUSTRATIVO (UC-01). Ruta en el juego: AGENTS.md -->
# AGENTS.md · Pochili Runner

Reglas del proyecto para cualquier agente (Claude Code, Codex). Las mismas reglas
estan resumidas en `openspec/config.yaml`; si discrepan, gana este fichero y se avisa.

## Arranque de sesión
1. Leer este fichero y `openspec/config.yaml`.
2. `git status` y rama actual. Una rama por Change: `change/<nombre>`.
3. `openspec list` y `openspec status --change <nombre>` para ver el estado.
4. Informar de la tarea pendiente y esperar instrucciones; no empezar solo.

## Reglas
- Un Change equivale a una rama `change/<nombre>`. Se crea con
  `ezio change start <nombre> --workflow prototype|product` (a partir de UC-02), nunca a mano.
- Una sola tarea cada vez. Comprobar su criterio, commit `<change>/<n>: titulo`, parar y reportar.
- Alcance acotado: no tocar ficheros ajenos a la tarea.
- El agente NO acepta, descarta ni archiva un Change. Lo hace una persona.
- No archivar sin `decision.md` firmado por una persona.
- Plantillas manuales en `templates/` (`decision.md`, `validation.md`, `gdd-delta.md`).
- Sin `push`, sin ramas remotas, sin Pull Requests.

## Regla de contenido
- El GDD (`docs/gdd/`) describe intención y sensación, SIN cifras ni comportamiento
  verificable. Lo no decidido se marca `TODO(<tema>)`.
- El comportamiento verificable vive en `openspec/specs/` con escenarios WHEN / THEN.
- Los valores de ajuste viven en `game/data/` (Resources), no en el codigo.

## Arquitectura
El mundo calcula y la vista representa. GDScript, Godot 4.

## Versión de OpenSpec
Probada con 2.4.0 (S6). Revisar al actualizar.
