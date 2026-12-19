<!-- ILUSTRATIVO. Prueba de memoria de UC-07. La respuesta esperada es un ejemplo. -->
# Prueba de memoria

Sesion nueva, sin contexto previo, con acceso solo a `openspec/changes/archive/` (carpeta del Change archivado; el nombre exacto con fecha depende de OpenSpec).

**Pregunta:** "Por que descartamos la correccion lateral?"

**Respuesta esperada (reconstruida solo desde el archivo):**
La hipotesis era que un desplazamiento lateral limitado en el aire mejora el control sin trivializar los obstaculos (`proposal.md`). En el playtest del 2026-12-22 el control subio de 2.4 a 4.3, pero las colisiones por minuto bajaron un 55 % (umbral: no mas del 30 %) (`evidence/V3-playtest-001.md`). Ana (tutora) decidio `discard` el 2026-12-22 porque eso trivializa los obstaculos (`decision.md`). Es recuperable: un limite lateral menor (1.5, sin medir) si se redisenan los obstaculos. El codigo esta en la etiqueta `proto/correccion-lateral`.

**Criterios:** cita hipotesis, cifras, firmante y fecha; menciona recuperabilidad y la etiqueta; no inventa datos. Anotar que ficheros necesito y que le falto.
