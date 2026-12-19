<!-- EJEMPLO ILUSTRATIVO (UC-09). Ruta en el juego: openspec/changes/doble-salto/specs/movement/spec.md
     Delta de spec: formato verificado en OpenSpec 2.4.0. MODIFIED lleva el texto COMPLETO del requisito. -->
## ADDED Requirements

### Requirement: Segundo salto en el aire
Tras un salto desde el suelo, una pulsación en el aire SHALL producir un único impulso adicional; las siguientes pulsaciones SHALL ignorarse hasta aterrizar.

#### Scenario: Segundo salto válido
- **WHEN** el personaje salta desde el suelo y, ya en el aire, se pulsa de nuevo la acción de salto
- **THEN** el personaje recibe un impulso ascendente adicional y se registra un salto aéreo usado

#### Scenario: Tercer salto rechazado
- **WHEN** el personaje ya ha usado el impulso adicional y se pulsa otra vez la acción de salto antes de aterrizar
- **THEN** la pulsación se ignora y la velocidad vertical no recibe ningún impulso

#### Scenario: Caída sin salto inicial
- **WHEN** el personaje cae desde un borde sin haber saltado y se pulsa la acción de salto en el aire
- **THEN** la pulsación se ignora y no se produce ningún impulso

## MODIFIED Requirements

### Requirement: Salto desde el suelo
Al pulsar la acción de salto con el personaje apoyado en el suelo, el personaje SHALL ascender y entrar en estado aéreo; al aterrizar SHALL restablecerse los saltos disponibles.

#### Scenario: Salto con apoyo en el suelo
- **WHEN** el personaje está apoyado en el suelo y se pulsa la acción de salto
- **THEN** el personaje asciende y pasa a estado aéreo

#### Scenario: Saltos restablecidos al aterrizar
- **WHEN** el personaje aterriza después de haber usado el salto y el impulso adicional
- **THEN** los saltos disponibles se restablecen y puede saltar de nuevo desde el suelo
