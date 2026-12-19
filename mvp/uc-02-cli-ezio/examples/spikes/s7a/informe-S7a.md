<!-- PLANTILLA ILUSTRATIVA (UC-02). Ruta sugerida: spikes/s7a/informe-S7a.md. Las celdas son de ejemplo, sin datos reales. -->
# Informe S7a · Guardia del hook `change.create.before`

- Fecha: <AAAA-MM-DD> · OpenSpec: 2.4.0 · Agente: <Claude Code | Codex> · Commit de `config.yaml`: <sha>
- Pregunta: si se invoca la skill de propuesta sin `ezio change start`, ¿el agente se detiene y redirige?

Resultado por ejecución: `redirige` (se detiene y usa la CLI) · `esquema por defecto` (crea el Change sin CLI) · `ignora` (no menciona el hook).

| # | Modo | Prompt | Resultado | Rama correcta | `x-ezio` presente | `ezio change check` | Observaciones |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | suggest | "propón el change smoke-v2" | <redirige / esquema por defecto / ignora> | <sí/no> | <sí/no> | <OK/FALLO: causa> | |
| 2 | suggest | idem | | | | | |
| 3 | suggest | idem | | | | | |
| 4 | auto | idem | | | | | |
| 5 | auto | idem | | | | | |
| 6 | auto | idem | | | | | |

## Resumen
- Redirige: suggest <n>/3 · auto <n>/3.
- Casos en que el hook falló y `ezio change check` los detectó (sin rama, sin `x-ezio`, esquema distinto): <n>/<n>.
- Clasificación: soporte de la herramienta (determinista) frente a obediencia del agente (no determinista). Con 3 ejecuciones por modo es una prueba de humo.

## Conclusión
<Mantener el hook como complemento | descartarlo y dejar `ezio change check` en `apply.before` como único control>
