# MVP de Ezio sobre OpenSpec: casos de uso

Una carpeta por caso de uso. Cada una tiene un `README.md` (objetivo, plan, flujo, artefactos, "hecho cuando", notas) y un `examples/` con artefactos de ejemplo que replican la ruta que tendrían en el repositorio del juego (Pochili Runner).

Fuente de verdad: [../openspec_custom_mvp_plan.md](../openspec_custom_mvp_plan.md). Todo lo de `examples/` es ILUSTRATIVO: el código son bocetos sin ejecutar y los datos (hashes, fechas, resultados de playtest) están inventados.

La decisió vigent és [../MVP_GIT_DECISION.md](../MVP_GIT_DECISION.md): el flux
de l'MVP no exigeix Git ni utilitza branques o commits com a font de veritat.
Els exemples que encara en parlen són registres il·lustratius del disseny
anterior i s'han de regenerar quan es torni a executar el pilot.

| Etapa | UC | Carpeta | Contenido |
|---|---|---|---|
| E0 | 01 | [uc-01-configurar-openspec](uc-01-configurar-openspec/) | config.yaml, AGENTS.md, plantillas |
| E0 | 02 | [uc-02-cli-ezio](uc-02-cli-ezio/) | CLI mínima, guardia S7a |
| E0 | 03 | [uc-03-proyecto-baseline](uc-03-proyecto-baseline/) | proyecto, GDD, specs baseline |
| E0 | 04 | [uc-04-integracion-e2e](uc-04-integracion-e2e/) | grupo de control Prototype + Product |
| E0 | 05 | [uc-05-v2-godot-gdunit4](uc-05-v2-godot-gdunit4/) | spike V2 con GdUnit4 |
| E1 | 06 | [uc-06-esquemas-propios](uc-06-esquemas-propios/) | esquemas ezio-product / ezio-prototype |
| E1 | 07 | [uc-07-prototype-descartado](uc-07-prototype-descartado/) | `correccion-lateral` |
| E1 | 08 | [uc-08-prototype-promovido](uc-08-prototype-promovido/) | `doble-impulso` y traspaso |
| E1 | 09 | [uc-09-product-doble-salto](uc-09-product-doble-salto/) | `doble-salto` |
| E2 | 10 | [uc-10-verificador-evidencias](uc-10-verificador-evidencias/) | verificador V1 |
| E3 | 11 | [uc-11-escenario-v2-doble-salto](uc-11-escenario-v2-doble-salto/) | escenario V2 |
| E4 | 12 | [uc-12-revision-mvp](uc-12-revision-mvp/) | revisión y decisión |

## Incoherencias del plan detectadas al redactar (pendientes de decidir)

- **V2 pendiente vs verificador (UC-04/09 vs UC-10):** el plan permite archivar con V2 pendiente, pero el verificador exige toda evidencia requerida. Hay que declarar V2 como no requerida en E0 o marcarla `manual`.
- **Archivo de Prototypes no fusionados (UC-04/07/08):** el archivo del Change vive en una rama que no se fusiona, así que no llega a `main`. Falta definir cómo se conserva el registro.
- **Regla de obsolescència (UC-10):** comparar la `scope_fingerprint` provada amb l'estat a arxivar invalida l'evidència si no coincideix. La carpeta de l'evidència i els fitxers volàtils queden fora de l'abast.
- **Base de UC-09:** el Product parteix del snapshot vigent del directori, no d'una branca ni d'una `base_revision` Git.
- **V2 de un Change ya archivado (UC-09/11):** se resuelve en los ejemplos con un Change de seguimiento `add-v2-doble-salto` (nombre no canónico).
- **`gdd-delta` en Prototype (UC-04 vs UC-06):** UC-04 lo pide y `ezio-prototype` no lo incluye. Con `spec-driven` tampoco se pueden definir reglas para `validation`/`gdd-delta`.
- **UC-05 parte 3** (doble salto) no se puede cerrar en E0.
- **UC-12:** el plan enumera tres salidas, el go/no-go de E4 distingue dos, y faltan umbrales numéricos.

Sin verificar (spikes): formato del bloque `lifecycle`, S1–S8, modo headless de GdUnit4, que `schema fork` no se sincronice con `openspec update`.
