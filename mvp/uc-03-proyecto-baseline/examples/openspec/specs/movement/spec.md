<!-- EJEMPLO ILUSTRATIVO (UC-03). Escrita A MANO como contrato retroactivo: no pasa por un Change.
     Describe comportamiento que se implementa a continuación (UC-03 pasos 7 a 9).
     Validar con `openspec validate --specs --strict`. -->
## Purpose
Definir el movimiento del personaje: avance automático a velocidad constante y salto desde el suelo, con valores en datos.

## Requirements

### Requirement: Avance automático
El personaje SHALL avanzar automáticamente a velocidad constante definida en datos.

#### Scenario: Avance sin entrada
- **WHEN** el juego está en marcha y el jugador no pulsa ninguna acción
- **THEN** el personaje avanza a la velocidad definida en `game/data` y no se detiene ni acelera

### Requirement: Salto desde el suelo
Al pulsar la acción de salto con el personaje apoyado en el suelo, el personaje SHALL ascender y entrar en estado aéreo; al aterrizar SHALL poder saltar de nuevo.

#### Scenario: Salto desde el suelo
- **WHEN** el personaje está apoyado en el suelo y se pulsa la acción de salto
- **THEN** el personaje asciende y entra en estado aéreo

#### Scenario: Nuevo salto tras aterrizar
- **WHEN** el personaje aterriza tras un salto
- **THEN** el personaje vuelve al estado de suelo y una nueva pulsación de salto produce otro salto
