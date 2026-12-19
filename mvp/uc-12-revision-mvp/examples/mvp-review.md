<!-- PLANTILLA ILUSTRATIVA (UC-12). Ruta en el repositorio de Ezio: mvp-review.md (raiz o docs/).
     Las tablas de cada seccion llevan filas de EJEMPLO con datos inventados; sustituirlas por los datos reales del piloto.
     Los criterios y umbrales de la seccion 6 son una propuesta, no figuran en el plan. -->
# Revisión del MVP · Ezio sobre OpenSpec

- **Fecha:** 2027-03-01
- **Responsable:** Ana (tutora), con Leo (alumno)
- **Versiones:** OpenSpec 2.4.0 · Godot 4.3 · GdUnit4 `<versión fijada>` · CLI de Ezio `<versión>`
- **Fuentes:** `integration-report.md` (UC-04), `spikes/v2-godot-cli/REPORT.md` (UC-05), Changes archivados, registro de ejecuciones (UC-11)

## 1. Changes, decisiones, evidencias y problemas observados

| Change | Workflow | Decisión | Evidencias | Problemas observados |
| --- | --- | --- | --- | --- |
| smoke-test (UC-02) | prototype | discard | rama y esquema correctos | S7a: el hook solo redirigió en `auto` (2 de 3) |
| create-minimal-world (UC-03) | product | accept | V1 manual, escenarios a mano | `movement` escrito a mano; validación estricta falló una vez por formato |
| try-camera (UC-04) | prototype | promote | V3-playtest-001 | GDD no cambió, como se esperaba |
| add-camera-look-ahead (UC-04) | product | accept | V1 manual, V3 | el agente no aplicó el delta del GDD hasta que se pidió (S4) |
| smoke-v2 (UC-05) | product | discard | traza del salto simple | la cadena V2 solo funcionó en `auto` |
| correccion-lateral (UC-07) | prototype | discard | V3 comparativo | motivo recuperable solo con el archivo |
| doble-impulso (UC-08) | prototype | promote | V3, traspaso | dos campos del traspaso se olvidaron |
| doble-salto (UC-09) | product | accept | V1, V3 | V2 pendiente aceptado como riesgo |

## 2. Control: ¿qué aportó el esquema propio frente a OpenSpec estándar con reglas?

Referencia: UC-04 usó `spec-driven` más reglas, plantillas y hooks (sin esquema propio).

| Aspecto | Estándar + reglas (UC-04) | Esquema propio (UC-06 en adelante) | Veredicto |
| --- | --- | --- | --- |
| Los artefactos `validation`, `decision`, `gdd-delta` se generan | Hay que recordarlos con `rules` colgadas de `tasks` | El esquema los declara con plantilla e instrucción | Aporta |
| Un Prototype sin specs | `skip_specs: true` a mano | Esquema sin `specs` | Aporta poco |
| Reglas distintas por workflow | No posible en `config.yaml` | Dentro de cada `instruction` | Aporta |
| El agente aplica `gdd-delta` al archivar | A veces (S4) | Igual, con tarea final | Sin diferencia |
| Coste de mantener el fork | — | Revisar diff en cada actualización | Coste |

**Respuesta (2 a 5 líneas):** `<qué aportó realmente, qué se habría conseguido solo con reglas>`.

## 3. Coste frente a beneficio de cada artefacto añadido

Coste en horas de creación y mantenimiento durante el piloto. Beneficio: qué detectó o evitó, con referencia a un Change.

| Artefacto | Coste | Qué detectó o evitó | Veredicto |
| --- | --- | --- | --- |
| `ezio change start` / `check` | 6 h + 0,5 h de mantenimiento | Evitó un Change con esquema equivocado (doble-impulso, intento 1) y trabajo en `main` | Mantener |
| Hooks `lifecycle` | 2 h | En `auto` llevó al agente a `ezio change check` 5 de 6 veces; en `suggest` 2 de 6 | Simplificar (solo `auto`) |
| `AGENTS.md` y reglas de `config.yaml` | 3 h | La sesión nueva retomó `add-camera-look-ahead` sin ayuda | Mantener |
| `validation.md` | 1 h por Change | Hizo visible el V2 pendiente de doble-salto | Mantener |
| `decision.md` | 0,3 h por Change | Permitió reconstruir el motivo del descarte de correccion-lateral | Mantener |
| «Traspaso a Product» | 1 h | Evitó reabrir la pregunta de la caída sin salto inicial | Mantener |
| `gdd-delta.md` | 0,5 h por Change | Mantuvo el GDD sin texto de un solo salto | Mantener, con tarea final |
| Verificador V1 (UC-10) | 12 h | Bloqueó 3 de 3 casos negativos; 1 falso fallo por `GODOT_BIN` | Mantener |
| Escenario V2 (UC-11) | 10 h | Detectó la regresión; 10 de 10 ejecuciones | Mantener si headless funciona |
| Esquema `ezio-prototype` | 4 h + revisión de diff | Poco más que las plantillas | Simplificar a plantillas |

## 4. Change Product completo desde una sesión nueva

- **Change usado:** `add-coyote-time` (propuesto, no canónico; hereda `TODO(caida-sin-salto)`).
- **Sesión:** nueva, sin contexto previo. Instrucción única: «continúa» tras `ezio change start`.

| Etapa | ¿La sesión nueva lo hizo sin ayuda? | Intervenciones humanas | Notas |
| --- | --- | --- | --- |
| Arranque: identifica reglas y Change | sí / no | `<n>` | `<qué le faltó>` |
| Propuesta, delta de spec, `gdd-delta`, `validation`, `tasks` | | | |
| `apply` una tarea cada vez, commit por tarea | | | |
| V1 con `ezio validate` y V2 con escenario | | | |
| `decision.md` firmado por una persona | | | |
| `ezio verify`, archivo y GDD consolidado | | | |

## 5. Hallazgos por spike

| Spike | Resultado | Contingencia aplicada |
| --- | --- | --- |
| S1, S3, S4, S5, S6, S7a, S7b, S2, S8 | `<resumen de cada uno>` | `<regla / esquema / verificador>` |

## 6. Decisión: continuar, simplificar o configuración ligera

Criterios propuestos (ajustar antes de decidir):

| Opción | Cuándo | Señales |
| --- | --- | --- |
| Continuar | El flujo completo aporta valor sobre OpenSpec estándar | V2 10 de 10 y regresión detectada; el verificador bloquea los tres casos con pocos falsos fallos; la sesión nueva completa un Product con pocas intervenciones; el esquema propio cubre huecos que las reglas no |
| Simplificar | Parte del trabajo no se paga | El esquema propio aporta sobre todo plantillas; hooks poco fiables fuera de `auto`; V2 inestable (queda manual) |
| Configuración ligera | El coste supera el beneficio | Estándar + reglas + plantillas + CLI mínima hacen casi lo mismo; el mantenimiento del fork pesa más que los huecos que cubre |

- **Decisión:** `<continuar | simplificar | configuración ligera>`
- **Responsable:** `<persona que firma>`
- **Fecha:** `<AAAA-MM-DD>`
- **Justificación:** `<2 a 5 líneas con referencias a las secciones 2 a 4>`
- **Consecuencias:** `<qué se hace en el siguiente ciclo y qué se abandona>`

## 7. Exportación a este repositorio

- [ ] Ejemplos depurados (rutas del juego, hashes ilustrativos, sin datos personales) en `examples/pochili-runner/`
- [ ] Esquemas `ezio-product` y `ezio-prototype` con la versión de OpenSpec usada
- [ ] `openspec/config.yaml`, `AGENTS.md`, `CLAUDE.md` y `templates/` depurados
- [ ] CLI y verificador en `tools/ezio-cli/`
- [ ] Escenario V2, suite y `run.sh` como ejemplo de `tests/v2/`
- [ ] ADR de la decisión de basarse en OpenSpec y actualización de la documentación (sección 9 del plan) si la decisión es continuar

Índice y procedencia: ver `export/examples/pochili-runner/MANIFEST.md`.
