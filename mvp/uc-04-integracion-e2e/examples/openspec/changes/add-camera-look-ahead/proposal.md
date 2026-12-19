<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/add-camera-look-ahead/proposal.md -->
# Propuesta · add-camera-look-ahead (Product)

origin: try-camera   <!-- en E0 se cita en la propuesta (y se copia a x-ezio.origin a mano) -->

## Tipo de Change
Product: cambia comportamiento observable de la cámara y consolida spec y GDD al aceptarse.

## Por qué
El Prototype `try-camera` (promovido el 2026-12-18) mostró que la anticipación ayuda a ver los obstáculos. Ver «Traspaso a Product» en su `decision.md`.

## Qué cambia
- Nuevo requisito `Anticipación de la cámara` en `runtime`.
- Requisito `Encuadre de la cámara` modificado: además de encuadrar, anticipa el avance sin perder al personaje.
- El factor de anticipación vive en `game/data/camera_config.tres`, no en la spec.

## Alcance
Cámara en la escena principal. Sin cambios de movimiento ni de salto.

## Exclusiones
Comportamiento de la cámara durante el salto (`TODO(cámara-salto)`), zoom y efectos.

## Impacto
- Specs: `runtime` (ADDED y MODIFIED).
- GDD: sección «Cámara» de `docs/gdd/systems/movement.md` (ver `gdd-delta.md`).
