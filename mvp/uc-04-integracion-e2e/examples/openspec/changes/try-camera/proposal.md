<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/try-camera/proposal.md
     Lo redacta la skill de propuesta sobre el Change ya creado por la CLI. -->
# Propuesta · try-camera (Prototype)

## Tipo de Change
Prototype: es un experimento sobre una sensación (cámara). No modifica requisitos vigentes
(`skip_specs: true`). Se descarta o se promueve a Product; nunca se integra en `main`.

## Petición
Probar una cámara que desplaza el encuadre hacia delante mientras el personaje avanza, frente a
la cámara fija de `baseline`.

## Hipótesis medible
Con la cámara que anticipa, en un playtest de 2 minutos con 3 personas, al menos 2 de 3 dicen que
"ven los obstáculos con tiempo suficiente" y ninguna pierde de vista al personaje en pantalla.

## Alcance
- Variante de cámara con desplazamiento proporcional a la velocidad, ajustable desde datos.
- Selector en la build de playtest para alternar cámara fija y cámara con anticipación.

## Exclusiones
- Cambios de movimiento, salto o niveles.
- Suavizados avanzados, zoom dinámico y efectos de pantalla.

## Criterio de decisión
- `promote` si se cumple la hipótesis y la persona responsable lo confirma.
- `discard` si alguna persona pierde de vista al personaje o la mayoría prefiere la cámara fija.
- Decide una persona; el agente propone, no decide.

## Plan B de presupuesto
Si el trabajo de Godot se desborda, las tareas pasan a ser solo de documentación (ver README del UC).
