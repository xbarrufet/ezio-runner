<!-- ILUSTRATIVO. Fragmento a incorporar en AGENTS.md del juego (seccion "Donde vive cada regla"). -->
## Donde vive cada regla

| Lugar | Para que | Quien lo lee | Ejemplos |
| --- | --- | --- | --- |
| Esquema (`openspec/schemas/<s>/schema.yaml`, campo `instruction` y `apply.instruction`) | Reglas propias de un workflow | La skill, siempre, desde el esquema del Change | "El delta del GDD solo se aplica al archivar un Product aceptado"; "un Prototype no se fusiona"; una tarea por `apply` |
| `config.yaml` -> `rules` | Reglas comunes por artefacto, para ambos workflows | La skill al generar ese artefacto | "Cada tarea indica como se verifica" |
| `config.yaml` -> `operations.*.guidance` | Consejos aditivos comunes de apply y archive | La skill de apply o archive | "No archivar sin decision.md firmado por una persona" |
| Hooks `lifecycle` (inferido, validar con `openspec validate`) | Comprobaciones que ejecutan comandos | El agente, que los cumple (OpenSpec no ejecuta nada) | `ezio change check` antes de apply |
| `AGENTS.md` | Arranque de sesion y regla de contenido del GDD | El agente al empezar | Procedimiento de arranque; GDD sin cifras |
| CLI de Ezio | Reglas deterministas de Git y esquema | Quien la invoca | Rama por Change; esquema coincidente con el workflow |
