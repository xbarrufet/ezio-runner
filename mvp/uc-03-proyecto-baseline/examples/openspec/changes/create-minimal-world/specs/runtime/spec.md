<!-- EJEMPLO ILUSTRATIVO (UC-03). Delta de una capability nueva: lleva `## Purpose` (50+ caracteres).
     SHALL va en inglés dentro de frases en español; es la palabra que OpenSpec exige. -->
## Purpose
Definir el comportamiento de ejecución del juego: carga de la escena, mundo mínimo con su plano, entidad jugable y cámara.

## ADDED Requirements

### Requirement: Carga de la escena principal
El juego SHALL arrancar cargando la escena principal sin errores.

#### Scenario: Arranque limpio
- **WHEN** se lanza el juego
- **THEN** la escena principal se carga y la consola no muestra errores

### Requirement: Plano con colisión
El mundo SHALL contener un plano con colisión sobre el que se apoya la entidad.

#### Scenario: El plano sostiene a la entidad
- **WHEN** la entidad jugable está situada sobre el plano
- **THEN** el plano colisiona con ella y no la deja atravesarlo

### Requirement: Entidad jugable sobre el plano
La entidad jugable SHALL aparecer colocada sobre el plano y permanecer apoyada en él en condiciones iniciales reproducibles.

#### Scenario: Posición inicial reproducible
- **WHEN** se carga la escena principal en dos ejecuciones distintas
- **THEN** la entidad aparece en la misma posición sobre el plano y permanece apoyada en él

### Requirement: Encuadre de la cámara
La cámara SHALL ser fija y encuadrar el plano y la entidad jugable.

#### Scenario: Plano y entidad visibles
- **WHEN** se carga la escena principal
- **THEN** el plano y la entidad quedan dentro del encuadre y la cámara no se mueve
