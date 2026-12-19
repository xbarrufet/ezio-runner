<!-- ILUSTRATIVO: PLANTILLA del informe de S8. Los resultados son marcadores a rellenar, no resultados reales. -->
# S8 · Presets de OpenSpec (informe)

Fecha: <AAAA-MM-DD> · OpenSpec: <version> · Commit: <sha>

Pregunta: un preset (`openspec preset add/update/extract`, `openspec new change --preset`) permite configuracion propia por workflow (esquema, reglas y guias) que `config.yaml` no admite?

## Procedimiento (a ejecutar)
1. `openspec preset --help`, `openspec new change --help`: anotar que admite un preset.
2. Crear un preset para cada workflow (`openspec preset extract` o `add`), anotando los comandos exactos.
3. `openspec new change prueba-preset --preset <p>`: comprobar que esquema, reglas y guias se aplican.
4. Comprobar si `rules` o `apply/archive.guidance` pueden diferir por workflow.
5. Comprobar si `openspec update` toca el preset.

## Resultados
| Pregunta | Resultado | Evidencia |
| --- | --- | --- |
| El preset fija esquema por workflow | <si/no> | <salida> |
| Admite reglas/guias por workflow | <si/no> | <salida> |
| Se combina con `ezio change start` | <si/no> | <salida> |
| `openspec update` lo respeta | <si/no> | <salida> |

## Veredicto
Adoptar solo si simplifica (menos reglas dentro de `instruction`, sin perder la guardia de la CLI): **<adoptar / no adoptar>**.
Si no: solo esquemas, con las reglas de cada workflow en su `instruction`.
