# Ezio · YAML samples

Estos ficheros son ejemplos de los artefactos que Ezio puede generar o necesitar en un proyecto de videojuego. No representan un proyecto ejecutable ni sustituyen un schema definitivo.

Los ejemplos usan el piloto `Pochili Runner` y mantienen IDs coherentes entre sí:

```text
Game Profile + Development Profile
        ↓
CAP-MOVEMENT + Requirements
        ↓
CHG-003 Prototype ──promote──> CHG-004 Product
                                      ↓
                              Tasks + Validation
                                      ↓
                              Evidence + Decision
```

## Ficheros

| Fichero | Uso |
| --- | --- |
| `config.yaml` | Rutas, comandos e integración local de Ezio |
| `game-profile.yaml` | Qué juego se construye |
| `development-profile.yaml` | Cómo trabaja el equipo |
| `capability-movement.yaml` | Capability y Requirements vigentes |
| `atlas-metadata.yaml` | Metadata semántica adicional al inventario del motor |
| `change-prototype-air-control.yaml` | Hipótesis y experimento aislado |
| `change-product-double-jump.yaml` | Delta de producto que puede consolidarse |
| `tasks-double-jump.yaml` | Tareas secuenciales del Product |
| `validation-double-jump.yaml` | Criterios V1, V2 y V3 |
| `evidence-double-jump.yaml` | Resultado de una comprobación |
| `decision-double-jump.yaml` | Decisión de cierre |

Los valores con `<...>` son marcadores que debe completar el proyecto. Los valores de balance del juego deben vivir en los recursos o datos del motor; estos ejemplos solo describen la trazabilidad de Ezio.
