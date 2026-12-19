<!-- ILUSTRATIVO. Comandos GIT/OPENSPEC de bocetos sin ejecutar. Ruta sugerida: informe del UC (no es un artefacto del juego). -->
# Comprobaciones tras el descarte

```bash
# 1. Etiquetar la punta de la rama y no fusionar
git tag proto/correccion-lateral change/correccion-lateral
git branch --merged main | grep correccion-lateral      # esperado: sin salida

# 2. Archivar
openspec archive correccion-lateral                     # esperado: acepta un Change sin specs (se anota)

# 3. Specs y GDD no cambian (baseline = estado previo al Change)
git diff --stat baseline..main -- openspec/specs docs/gdd    # esperado: sin salida

# 4. main sin codigo del experimento
git diff --stat baseline..main -- game tests                  # esperado: sin salida
git log main --oneline | grep -i "correccion-lateral/"        # esperado: sin salida
git grep -n "air_lateral_speed" main -- game                  # esperado: sin coincidencias
git rev-parse proto/correccion-lateral                        # esperado: e5f6a7b...
```

Nota: el archivado puede dejar en `main` los cambios de `openspec/changes/` (mover el Change a `archive/`). Si el Change vive en la rama del Prototype que no se fusiona, hay que decidir como llega el archivo a `main` (p. ej. un commit solo de `openspec/changes/archive/`). El plan no lo detalla: anotarlo. La comprobacion 3 se limita a `openspec/specs` y `docs/gdd`.
