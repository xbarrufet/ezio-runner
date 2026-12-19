<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/try-camera/decision.md
     Firmado por una persona, nunca por el agente. La sección «Traspaso a Product» es obligatoria solo con `promote`. -->
# Decisión · try-camera

- **Decisión:** promote
- **Responsable:** Ana (tutora)
- **Fecha:** 2026-12-18
- **Versión probada:** `c3d4e5f`
- **Justificación:** La cámara con anticipación cumple la hipótesis del playtest (3 de 3 ven los obstáculos a tiempo, nadie pierde al personaje) y la cámara fija no.
- **Evidencias:** `validation.md` (V3 correcto), `evidence/V3-playtest-001.md`
- **Consecuencias:** No se integra la rama del Prototype. Se etiqueta `proto/try-camera` sin fusionar y se abre el Product `add-camera-look-ahead` desde `main`. El GDD no cambia con este Change.

## Traspaso a Product

- **Variante y valores:** desplazamiento hacia delante proporcional a la velocidad; el factor probado vive en `game/data/camera_config.tres` de la rama `proto/try-camera` (se reescribe en el Product).
- **Aprendizajes:** la anticipación ayuda a ver obstáculos; con factor alto el personaje se acerca al borde izquierdo de la pantalla.
- **Decisiones y preguntas abiertas:** comportamiento de la cámara durante el salto (`TODO(cámara-salto)`).
- **Alcance y criterios candidatos:** un requisito nuevo (anticipación) y uno modificado (encuadre); V3 de aceptación con 3 personas.
- **Qué se reutiliza:** la idea y el factor como punto de partida; el código se rehace desde `main`.
