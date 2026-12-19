<!-- ILUSTRATIVO. Ruta: openspec/schemas/FORK.md. Registro de versiones y revision del diff. -->
# Registro de esquemas propios

| Esquema | Origen | Version de OpenSpec | Fecha | Cambios respecto al origen |
| --- | --- | --- | --- | --- |
| ezio-product | fork de `spec-driven` | 2.4.0 | 2026-12-17 | + artefactos gdd-delta, validation, decision; apply.instruction; instrucciones de proposal y tasks |
| ezio-prototype | `schema init` (sin origen) | 2.4.0 | 2026-12-17 | esquema propio: sin specs ni gdd-delta |

## Revisar el diff contra spec-driven (BOCETO sin ejecutar)

El paquete de OpenSpec instalado contiene `schemas/spec-driven/`; la ruta depende de la instalacion.
Que `schema fork` NO se sincronice con `openspec update` es PROBABLE pero NO esta verificado: se comprueba al subir de version.

```bash
OPENSPEC_PKG="$(npm root -g)/@fission-ai/openspec"          # ruta supuesta, comprobar
diff -ru "$OPENSPEC_PKG/schemas/spec-driven" openspec/schemas/ezio-product
openspec schema validate ezio-product
openspec schema validate ezio-prototype
```

Procedimiento al actualizar OpenSpec: anotar la version nueva, ejecutar `openspec update`, repetir el `diff`,
incorporar a mano solo lo que interese, actualizar la tabla y validar ambos esquemas.
