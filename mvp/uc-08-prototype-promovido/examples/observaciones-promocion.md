<!-- ILUSTRATIVO. Lista de observaciones de UC-08 (paso 7). Son OBSERVACIONES, no implementacion. -->
# Que deberia comprobar Ezio en una promocion

Para cada punto, anotar si se repite o se olvida durante el piloto (decide que se automatiza).

| # | Comprobacion | Como se observa hoy | Se repitio / se olvido |
| --- | --- | --- | --- |
| 1 | `origin` apunta a un Prototype archivado con decision `promote` | A mano: leer `archive/.../decision.md` | <anotar> |
| 2 | La seccion «Traspaso a Product» esta completa (cinco apartados rellenos) | A mano | <anotar> |
| 3 | El Product parte de `main`, no de la rama del prototipo | `x-ezio.base_revision` y `git merge-base` | <anotar> |
| 4 | `main` no contiene codigo experimental (`git grep max_air_jumps` fuera de datos validados) | `git diff baseline..main` | <anotar> |
| 5 | Existe la etiqueta `proto/<nombre>` y apunta a la punta de la rama | `git rev-parse proto/doble-impulso` | <anotar> |
| 6 | El archivo del Prototype tiene `promoted_to` anotado | Leer `.openspec.yaml` | <anotar> |
| 7 | El `proposal.md` del Product cita el Prototype y su traspaso | A mano | <anotar> |
