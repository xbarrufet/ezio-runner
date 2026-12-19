<!-- EJEMPLO ILUSTRATIVO (UC-12). Ruta en el repositorio de Ezio: examples/pochili-runner/MANIFEST.md
     Indice de la exportacion depurada. Las rutas son una propuesta de organizacion. -->
# Manifiesto de la exportación

Exportado de Pochili Runner el 2027-03-02. Versión de OpenSpec: 2.4.0. Todo es ILUSTRATIVO y se ha depurado: hashes sustituidos por ejemplos, sin nombres reales fuera de los roles "Ana (tutora)" y "Leo (alumno)".

| Ruta exportada (en el repositorio de Ezio) | Origen | UC |
| --- | --- | --- |
| `examples/pochili-runner/config/openspec/config.yaml` | `openspec/config.yaml` | UC-01, UC-04, UC-10 |
| `examples/pochili-runner/config/AGENTS.md`, `CLAUDE.md` | raíz del juego | UC-01 |
| `examples/pochili-runner/config/templates/` | `templates/` | UC-01 |
| `examples/pochili-runner/schemas/ezio-product/` | `openspec/schemas/ezio-product/` | UC-06 |
| `examples/pochili-runner/schemas/ezio-prototype/` | `openspec/schemas/ezio-prototype/` | UC-06 |
| `examples/pochili-runner/changes/try-camera/` | archivo de OpenSpec | UC-04 |
| `examples/pochili-runner/changes/add-camera-look-ahead/` | archivo de OpenSpec | UC-04 |
| `examples/pochili-runner/changes/correccion-lateral/` | archivo de OpenSpec (descartado) | UC-07 |
| `examples/pochili-runner/changes/doble-impulso/` | archivo de OpenSpec (promovido) | UC-08 |
| `examples/pochili-runner/changes/doble-salto/` | archivo de OpenSpec | UC-09 |
| `examples/pochili-runner/v2/` | `tests/v2/` y `spikes/v2-godot-cli/` | UC-05, UC-11 |
| `tools/ezio-cli/` | CLI y verificador | UC-02, UC-10 |

Estructura resultante:

```text
ezio/
├── examples/pochili-runner/
│   ├── MANIFEST.md
│   ├── config/{openspec/config.yaml, AGENTS.md, CLAUDE.md, templates/}
│   ├── schemas/{ezio-product/, ezio-prototype/}
│   ├── changes/{try-camera/, add-camera-look-ahead/, correccion-lateral/, doble-impulso/, doble-salto/}
│   └── v2/{scenarios/, test_jump_three_inputs_and_land.gd, run.sh}
└── tools/ezio-cli/
```

Esquemas exportados de muestra (en `schemas/`): `schemas/ezio-prototype/schema.yaml` y su plantilla `decision.md`.
