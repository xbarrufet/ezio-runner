<!-- NOTA ILUSTRATIVA (UC-03). Acompaña a los ejemplos de specs; no es un artefacto del juego. -->
# Nota: SHALL en una spec en español

- OpenSpec valida que el texto de cada requisito contenga la palabra **SHALL** o **MUST** (en inglés). No acepta «DEBE» ni «deberá».
- Se mantiene la palabra inglesa dentro de una frase en español: «El juego SHALL arrancar cargando la escena principal sin errores.»
- Los marcadores `**WHEN**` y `**THEN**` de los escenarios también se escriben en inglés; el resto de la frase, en español.
- Los títulos (`### Requirement: ...`) identifican el requisito: un `MODIFIED` o `RENAMED` debe repetirlos exactamente, con acentos.
- Descripción de cada requisito: máximo 500 caracteres.
- Una capability nueva necesita `## Purpose` de 50 o más caracteres en el delta.
- Comprobar siempre con `openspec validate --specs --strict`.
