<!-- EJEMPLO ILUSTRATIVO (UC-09), estado ANTES de archivar. Ruta en el juego: openspec/specs/movement/spec.md
     Textos canon tras UC-03. Los escenarios son de ejemplo. -->
# movement Specification

## Purpose
Define el movimiento del personaje jugable de Pochili Runner: avance automático y salto desde el suelo.

## Requirements

### Requirement: Avance automático
El personaje SHALL avanzar automáticamente a velocidad constante definida en datos.

#### Scenario: Velocidad constante
- **WHEN** el juego está en marcha y no se pulsa ninguna acción
- **THEN** el personaje avanza a la velocidad definida en los datos sin variar

### Requirement: Salto desde el suelo
Al pulsar la acción de salto con el personaje apoyado en el suelo, el personaje SHALL ascender y entrar en estado aéreo; al aterrizar SHALL poder saltar de nuevo.

#### Scenario: Salto con apoyo en el suelo
- **WHEN** el personaje está apoyado en el suelo y se pulsa la acción de salto
- **THEN** el personaje asciende y pasa a estado aéreo

#### Scenario: Nuevo salto tras aterrizar
- **WHEN** el personaje aterriza después de un salto
- **THEN** el personaje puede saltar de nuevo
