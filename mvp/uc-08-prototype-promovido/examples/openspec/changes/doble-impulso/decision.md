<!-- ILUSTRATIVO. Ruta: openspec/changes/doble-impulso/decision.md. Firma de una persona. -->
# Decision · doble-impulso

- **Decision:** promote
- **Responsable:** Ana (tutora)
- **Fecha:** 2026-12-24
- **Version probada:** c9d0e1f
- **Justificacion:** Se cumplen ambos umbrales de la hipotesis (control 4.4; colisiones -26 %) y el playtest muestra que se mantiene la planificacion.
- **Evidencias:** validation.md, evidence/V3-playtest-001.md
- **Consecuencias:** Etiquetar `proto/doble-impulso`, no fusionar; archivar con `promoted_to: doble-salto`; abrir el Product `doble-salto` desde `main` con `--origin doble-impulso`.

## Traspaso a Product

### Variante y valores de datos
- Variante elegida: un impulso adicional en el aire (doble salto).
- `max_air_jumps = 1` funciono. `2` resulto demasiado facil. Valor como dato, no como codigo.

### Aprendizajes del playtest
- Sensacion: percibido como control, sin perder la planificacion.
- Problema: sin feedback no se sabe si el impulso esta gastado.
- Limite: mas de un impulso trivializa los obstaculos.
- Reflejo de doble pulsacion: la segunda pulsacion debe poder ser casi inmediata.

### Decisiones tomadas y preguntas abiertas
- Decidido: un solo impulso extra; el tercer salto se ignora hasta aterrizar; se restablece al aterrizar.
- Abierta: caida desde una plataforma sin salto inicial; cuenta como salto usado o no? (se resuelve en el Product antes de planificar).
- Abierta: forma del feedback visual (placeholder).

### Alcance, exclusiones y criterios de aceptacion candidatos
- Alcance: segundo salto, rechazo del tercero, recuperacion al aterrizar, feedback visual placeholder.
- Excluye: cambiar la altura del salto inicial.
- Criterios candidatos: tras un salto desde el suelo, una pulsacion en el aire produce un unico impulso; las siguientes se ignoran hasta aterrizar; al aterrizar se puede repetir; colisiones por minuto y control en el playtest de aceptacion como minimo iguales al de este prototipo.

### Que se reutiliza y que se reescribe
- Se reutiliza: el valor `max_air_jumps = 1` (dato) y las notas de playtest.
- Se reescribe desde `main`: la logica del impulso, con la regla separada de la vista y un estado consultable.
- Se descarta: selector de variantes, herramientas de depuracion del playtest, flags experimentales.
