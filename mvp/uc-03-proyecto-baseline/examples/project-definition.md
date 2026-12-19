<!-- EJEMPLO ILUSTRATIVO (UC-03). Ruta en el juego: project-definition.md.
     Contrato de creación del proyecto; no implica construir una skill project_definition. -->
# Definición del proyecto · Pochili Runner

| Decisión | Valor |
| --- | --- |
| Motor | Godot 4 (versión exacta anotada al crear el proyecto: <4.x.y>) |
| Lenguaje | GDScript |
| Escena principal | `res://scenes/main.tscn` |
| Estructura de carpetas | `scenes/` (escenas y vista), `game/world/` (reglas, sin nodos de vista), `game/data/` (Resources `.tres`), `tests/` (GdUnit4), `docs/gdd/`, `openspec/`, `templates/`, `tools/` |
| Datos | Valores de ajuste en `game/data/*.tres`; nada de cifras sueltas en el código |
| Principio de arquitectura | El mundo calcula, la vista representa |
| Ejecutar el juego | `godot --path . res://scenes/main.tscn` (variable `GODOT_BIN`) |
| Ejecutar tests | `addons/gdUnit4/runtest.sh -a tests -c` (sin verificar en modo headless) |
| Repositorio | Git, rama `main`, etiqueta `baseline` al cerrar UC-03 |

## Pendiente
- TODO(resolución): resolución y relación de aspecto objetivo.
- TODO(plataformas): plataformas de exportación.
