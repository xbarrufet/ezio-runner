<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/decision.md
     La firma es el campo Responsable, rellenado por una persona; el agente no lo escribe. -->
# Decisión · doble-salto

- **Decisión:** accept
- **Responsable:** Ana (tutora)
- **Fecha:** 2027-01-14
- **Versión probada:** `e5f6a7b`
- **Justificación:** El segundo salto, el rechazo del tercero y la recuperación al aterrizar funcionan en playtest y en V1; el movimiento base no regresa. El impulso adicional se percibe como control sin trivializar los obstáculos, como predijo el Prototype.
- **Evidencias:** `validation.md`; `evidence/V1-001.json` (correcto); `evidence/V3-playtest-002.md` (correcto).
- **Consecuencias:** Fusionar `change/doble-salto` en `main`, archivar el Change (consolida `movement` y aplica `gdd-delta.md`) y etiquetar `main`.

## Riesgos aceptados
- **V2 pendiente.** No existe aún el escenario `jump_three_inputs_and_land` (UC-11, E3). El comportamiento queda cubierto por V1 (lógica) y V3 (playtest), no por una ejecución en Godot. Se acepta hasta cerrar UC-11; entonces se aportará `evidence/V2-001.json`.
- Caída sin salto inicial sin margen de reacción: decisión de producto, vuelve a valorarse con `TODO(caida-sin-salto)`.
