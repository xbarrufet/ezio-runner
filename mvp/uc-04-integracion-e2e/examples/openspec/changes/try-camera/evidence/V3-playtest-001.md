<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/try-camera/evidence/V3-playtest-001.md
     Datos inventados. Lo rellena una persona a mano, con el commit probado. -->
# Evidencia V3 · playtest 001 · try-camera

- **Fecha:** 2026-12-18
- **Versión probada:** `c3d4e5f` (rama `change/try-camera`, árbol limpio)
- **Build:** escena principal con selector de cámara (tecla F2)
- **Dirige la sesión:** Leo (alumno). **Observa:** Ana (tutora)
- **Duración:** 2 minutos por cámara y persona, orden alternado

## Resultados

| Jugador | Cámara fija: ve obstáculos a tiempo | Cámara con anticipación: ve obstáculos a tiempo | Perdió de vista al personaje | Preferencia |
| --- | --- | --- | --- | --- |
| J1 | No | Sí | No | Anticipación |
| J2 | No | Sí | No | Anticipación |
| J3 | Sí | Sí | No | Indiferente |

## Observaciones
- J1 y J2 comentan que con la cámara fija "el obstáculo aparece de golpe".
- Nadie perdió de vista al personaje con la anticipación activa.
- Pendiente: la cámara durante el salto no se evaluó (`TODO(cámara-salto)`).

## Conclusión del observador
Se cumple la hipótesis (3 de 3 ven los obstáculos a tiempo con anticipación; 0 pierden al personaje). La decisión corresponde a la persona responsable.
