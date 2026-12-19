# UC-10 · Verificar evidencias (V1)

## Objetivo

Construir una herramienta mínima (parte de la CLI de Ezio) que ejecute build y tests, escriba una evidencia V1 con el commit probado y el estado del árbol, y que antes de archivar compruebe que toda evidencia requerida existe, pasó y no está obsoleta, y que existe `decision.md` firmado. Convierte en comprobación mecánica lo que hasta ahora eran reglas y hooks que cumple el agente.

## Etapa y dependencias

- **Etapa:** E2 (pieza M5).
- **Previos:** UC-06 (`validation.md` y `decision.md` como artefactos), UC-09 (Change real con evidencias a mano), UC-05 parte 1 (comandos de test con GdUnit4).
- **Posteriores:** UC-11 (V2 se integra como evidencia en este verificador), UC-12.

## Plan

**Preparación**
- Definir dónde viven los comandos de build y test (`config`): propuesta, `x-ezio.verify.V1.commands` en `openspec/config.yaml` (inferido; si OpenSpec avisa por la clave, usar un `ezio.yaml` propio).
- Código en `tools/ezio-cli/` (mismo paquete que UC-02), con `pytest` sobre un repositorio Git temporal.

**Decisiones**
- Códigos de salida propios de Ezio (propuesta): `0` correcto, `10` evidencia fallida, `11` ausente, `12` obsoleta, `13` decisión no válida, `2` uso o entorno. Si hay varios problemas se devuelve el menor y se listan todos.
- Evidencia JSON con `schema_version`, para poder evolucionar el formato.
- La última evidencia de cada nivel (mayor `n`) es la que cuenta.
- **Regla de obsolescencia:** una evidencia es obsoleta si el estado a archivar difiere del commit probado. Se define "estado" como el contenido del repositorio **fuera de** `openspec/changes/<change>/` (si no, escribir y commitear la propia evidencia la volvería siempre obsoleta). También es obsoleta si `tree_clean` era `false` o si hay cambios sin guardar ahora.
- Resultados de `validation.md` y su efecto: `correcto`, `fallo`, `obsoleto` y `pendiente` bloquean si la entrada es V1 o V2; `manual` y `no aplica` no bloquean y generan aviso.

**Spikes implicados:** S5 (si OpenSpec no bloquea el archivado por una decisión pendiente, este verificador es la contingencia), S7b (el hook `change.archive.before` es solo una mediación del agente; el verificador es la comprobación real).

**Riesgos**
- Falsos fallos por entorno (Godot, `GODOT_BIN`, headless de GdUnit4 sin verificar): estabilizar antes de ampliar (go/no-go E2).
- El agente puede no invocar `ezio verify`: el hook no se puede forzar desde OpenSpec.
- Evidencia editable a mano: el verificador detecta incoherencias, no falsificaciones.

**Alcance de las comprobaciones de `decision.md`:** son de **existencia y forma**, no de contenido. Se comprueba que el fichero existe, que `Decisión` es `accept|reject|promote|discard` y que `Responsable` está rellenado. La firma es un campo de texto: no autentica a nadie ni valida que sea una persona. Esa garantía sigue siendo humana (revisión en la rama) y las reglas de `archive.guidance`.

## Flujo

1. **`ezio validate <change> --level V1`**: lee los comandos de `config`, comprueba rama y árbol, ejecuta build y test, mide duración y exit code de cada uno.
2. Escribe `openspec/changes/<change>/evidence/V1-<n>.json` (siguiente `n`): change, comandos, resultado, fecha, **commit probado** y `tree_clean`. Si algún comando falla, escribe igualmente la evidencia con `result: failed` y devuelve 10.
3. **`ezio verify <change>`** (antes de archivar): para cada entrada requerida de `validation.md`:
   1. la evidencia existe (si no, 11);
   2. su `result` es `passed` (si no, 10);
   3. su commit coincide con el estado a archivar (si no, 12);
   4. V3: existe la nota de playtest enlazada;
   5. existe `decision.md` con campos rellenados (si no, 13).
4. **Piloto:** el Change `verify-pilot` (nombre no canónico) con fallo provocado queda bloqueado en los tres casos: fallida (tarea 1.2), ausente (1.3) y obsoleta (1.4); el caso correcto (1.1) pasa.
5. **Integración como hook (inferido):** acción `ezio-verify-before-archive` en `change.archive.before`, modo `auto`; el agente ejecuta `ezio verify` y se detiene si el código no es 0 (ver `examples/openspec/config.yaml`). Validar el bloque con `openspec validate`. El hook no bloquea a OpenSpec: si el agente lo omite, `openspec archive` seguirá funcionando; por eso el control real es el comando.

**Flujo alternativo.** Una entrada V2 `pendiente` bloquea (11). Para archivar con V2 sin automatizar, una persona la marca `manual` y lo declara en `decision.md`; el verificador avisa pero no bloquea.

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| Herramienta (CLI) | `tools/ezio-cli/ezio_cli/` (repositorio de Ezio, se instala en el juego) | Persona/agente (E2) | `examples/tools/ezio-cli/ezio_cli/verify_sketch.py` |
| Esquema JSON de la evidencia | `tools/ezio-cli/schemas/evidence.schema.json` (repositorio de Ezio) | Persona | `examples/tools/ezio-cli/schemas/evidence.schema.json` |
| Evidencia V1 | `openspec/changes/<change>/evidence/V1-<n>.json` | CLI de Ezio (`ezio validate`) | `examples/cases/ok/evidence/V1-001.json` |
| Configuración y hook | `openspec/config.yaml` | Persona | `examples/openspec/config.yaml` |
| Change del piloto | `openspec/changes/verify-pilot/` | CLI de Ezio y agente | `examples/openspec/changes/verify-pilot/` |
| Casos negativos y salidas esperadas | no van al juego (documentación del piloto) | Persona | `examples/cases/{ok,failed,absent,obsolete}/` |

**Esquema de la evidencia (resumen)**

| Campo | Tipo | Notas |
| --- | --- | --- |
| `schema_version` | entero (1) | Versión del formato |
| `change`, `level` | texto, `V1` o `V2` | |
| `commands[]` | `{id, command, exit_code, duration_s}` | Uno por build/test |
| `result` | `passed` o `failed` | `passed` solo si todos los `exit_code` son 0 |
| `date` | fecha-hora ISO 8601 | |
| `commit` | sha corto o largo | Commit probado (HEAD al ejecutar) |
| `tree_clean` | booleano | `false` si había cambios sin guardar |
| `scenario`, `reports`, `environment` | opcionales | Los usa V2 (UC-11) |

**Salidas esperadas (todas sin ejecutar)**

| Caso | Condición | Código | Detalle |
| --- | --- | --- | --- |
| Correcto | Evidencia `passed`, commit coincide, decisión válida | 0 | `examples/cases/ok/output.txt` |
| Fallida | `result: failed` | 10 | `examples/cases/failed/output.txt` |
| Ausente | `validation.md` declara la entrada y no hay JSON | 11 | `examples/cases/absent/output.txt` |
| Obsoleta | commit probado distinto del estado a archivar | 12 | `examples/cases/obsolete/output.txt` |

## Hecho cuando

Los tres casos negativos se bloquean y el caso correcto pasa.

## Qué se anota / observa

- Falsos fallos del verificador (entorno, rutas, tiempos) y su frecuencia (criterio no-go de E2).
- Si la regla "estado fuera del Change" produce falsos positivos o negativos (por ejemplo, cambios en `docs/gdd/` tras la evidencia).
- Si el agente ejecuta `ezio verify` por el hook en `auto` y en `suggest` (S7b) y si se salta el bloqueo.
- Tiempo de `ezio validate` frente al ciclo de trabajo.
- Qué comprobaciones echó en falta quien firma la decisión (por ejemplo, contenido de `decision.md`).

## Notas

- **Regla de obsolescencia.** El plan dice "su commit coincide con el estado a archivar". Aplicada al pie de la letra, la evidencia queda obsoleta al commitearla. Se sigue el plan interpretando "estado" como el contenido fuera de `openspec/changes/<change>/`; es una decisión a confirmar.
- **`tree_clean: false`.** El plan solo pide registrarlo; aquí `verify` lo trata como obsoleta. Decisión propuesta, no del plan.
- **V2 pendiente.** UC-09 acepta archivar con V2 `pendiente`; este verificador la bloquea. El Change `doble-salto` ya está archivado; los siguientes deben usar `manual` o aportar la evidencia (UC-11).
- Los códigos de salida 10-13, el comando `ezio verify` y la ubicación de los comandos V1 son diseño propio, no verificados contra nada externo.
- El bloque `lifecycle` y `x-ezio.verify` en `config.yaml` son inferidos; validar con `openspec validate`.
- El Change `verify-pilot` y su `skip_specs` con `ezio-product` son supuestos del ejemplo.
- Que `runtest.sh` funcione en modo headless no está verificado (UC-05).
- El código Python es un boceto sin ejecutar: no cubre todos los errores (Git ausente, JSON corrupto).
