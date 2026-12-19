# UC-12 · Revisión del MVP

## Objetivo

Cerrar el piloto con una decisión escrita: revisar lo ocurrido en los Changes, medir qué aportó cada artefacto añadido y qué aportó el esquema propio frente a OpenSpec estándar con reglas, comprobar el flujo completo desde una sesión nueva y exportar a este repositorio ejemplos, esquemas y configuración depurados.

## Etapa y dependencias

- **Etapa:** E4.
- **Previos:** todos (UC-01 a UC-11). En particular `integration-report.md` (UC-04), `REPORT.md` de V2 (UC-05), esquemas (UC-06), Prototypes (UC-07, UC-08), Product (UC-09), verificador (UC-10) y V2 (UC-11).
- **Posteriores:** ninguno en el MVP. Si la decisión es continuar, abre la actualización de documentación de la sección 9 del plan (ADR y demás).

## Plan

**Preparación**
- Reunir `integration-report.md`, `REPORT.md`, el registro de ejecuciones V2, los Changes archivados (con `decision.md` y `evidence/`) y las anotaciones de cada UC ("Qué se anota").
- Anotar los tiempos de creación y mantenimiento de cada artefacto durante el piloto (sin eso, el coste no se puede medir).
- Elegir el Change Product de la prueba de sesión nueva: `add-coyote-time` en el ejemplo (no canónico; recoge el `TODO(caida-sin-salto)` de UC-09).

**Decisiones**
- Criterios de decisión escritos antes de mirar los datos (propuesta en `examples/mvp-review.md`, sección 6).
- Qué se exporta y qué se depura (hashes, nombres, rutas locales).

**Spikes implicados:** el resumen de S1 a S8 y el control UC-04 frente a UC-06; no se abren spikes nuevos.

**Riesgos**
- Sesgo de confirmación: una decisión de continuar sin comparar con el grupo de control de UC-04.
- Coste subestimado por no haber medido horas.
- Exportar ejemplos que ya no coinciden con los esquemas finales.

## Flujo

1. Revisar los Changes, decisiones, evidencias y problemas observados durante el piloto (sección 1 de `mvp-review.md`).
2. Responder al control: ¿qué aportó el esquema propio frente a OpenSpec estándar con reglas? (sección 2; comparar con los huecos de UC-04 y los resultados de S2/S8).
3. Medir el coste de cada artefacto añadido frente a lo que detectó o evitó (sección 3).
4. Ejecutar un Change Product completo desde una sesión nueva (sección 4): `ezio change start`, «continúa», y anotar cada intervención humana.
5. Decidir: continuar, simplificar o quedarse con la configuración ligera, con criterios explícitos (sección 6) y firma de una persona.
6. Exportar a este repositorio ejemplos, esquemas y configuración depurados (sección 7 y `MANIFEST.md`).

## Artefactos

| Artefacto | Ruta en el repositorio del juego | Quién lo crea | Ejemplo |
| --- | --- | --- | --- |
| `mvp-review.md` | repositorio de Ezio (raíz o `docs/`), no en el juego | Personas (con ayuda del agente para recopilar datos) | `examples/mvp-review.md` |
| Esquemas exportados | repositorio de Ezio: `examples/pochili-runner/schemas/` | Persona, copiando de `openspec/schemas/` | `examples/export/examples/pochili-runner/schemas/ezio-prototype/schema.yaml` |
| Plantillas exportadas | `examples/pochili-runner/schemas/*/templates/` | Persona | `.../schemas/ezio-prototype/templates/decision.md` |
| Manifiesto de la exportación | `examples/pochili-runner/MANIFEST.md` | Persona | `examples/export/examples/pochili-runner/MANIFEST.md` |
| Change de la sesión nueva (`add-coyote-time`) | `openspec/changes/add-coyote-time/` | Agente en sesión nueva, con CLI de Ezio y OpenSpec | no incluido (se documenta en la sección 4 de la plantilla) |

El ejemplo de `examples/export/` simula la raíz del repositorio de Ezio tras exportar (`examples/pochili-runner/...` y `tools/ezio-cli/`); solo se incluyen dos ficheros de muestra, el resto se describe en el manifiesto.

## Hecho cuando

Hay decisión escrita.

## Qué se anota / observa

- Cuántas intervenciones humanas necesitó la sesión nueva y de qué tipo.
- Qué artefactos no detectaron ni evitaron nada (candidatos a quitar).
- Si el resultado cambia con "obediencia del agente" frente a "soporte de la herramienta" (las dos categorías de UC-04).
- Qué se arrastra a la documentación existente (sección 9 del plan) según la decisión.

## Notas

- El plan enumera tres salidas (continuar, simplificar, configuración ligera), pero el criterio go/no-go de E4 solo distingue dos (aporta valor, o el coste supera el beneficio y se conserva la configuración ligera). "Simplificar" queda sin criterio propio; la plantilla propone uno, sin valor de plan.
- El plan no define umbrales numéricos ni la unidad de coste; los de la plantilla (horas, número de intervenciones) son propuestas.
- `add-coyote-time` y la distribución de directorios exportados son supuestos del ejemplo.
- Las cifras de las tablas de ejemplo están inventadas.
- El ADR y los cambios de documentación (sección 9 del plan) no se actualizan hasta que E0 confirmó la viabilidad; aquí se limitan a una casilla de la lista de exportación.
