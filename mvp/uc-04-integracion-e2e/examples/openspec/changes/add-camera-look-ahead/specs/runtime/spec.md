<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/add-camera-look-ahead/specs/runtime/spec.md
     Delta spec con formato verificado en OpenSpec 2.4.0. `runtime` ya existe: no lleva ## Purpose.
     Los escenarios son invenciones razonables del ejemplo. -->
## ADDED Requirements

### Requirement: Anticipación de la cámara
La cámara SHALL desplazar el encuadre hacia delante en proporción a la velocidad del personaje.

#### Scenario: Personaje en movimiento
- **WHEN** el personaje avanza a su velocidad de avance automático
- **THEN** el encuadre de la cámara queda desplazado hacia delante respecto al personaje

#### Scenario: Personaje detenido
- **WHEN** la velocidad horizontal del personaje es cero
- **THEN** el desplazamiento hacia delante de la cámara es cero

## MODIFIED Requirements

### Requirement: Encuadre de la cámara
La cámara SHALL encuadrar el plano y la entidad jugable y anticipar el avance del personaje sin perderla de vista.

#### Scenario: Encuadre inicial
- **WHEN** la escena principal arranca
- **THEN** el plano y la entidad jugable son visibles en el encuadre de la cámara

#### Scenario: Personaje siempre visible
- **WHEN** el personaje avanza durante una partida
- **THEN** la entidad jugable permanece dentro del encuadre de la cámara
