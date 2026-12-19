<!-- EJEMPLO ILUSTRATIVO (UC-04). Ruta en el juego: openspec/changes/add-camera-look-ahead/tasks.md
     Estado: la 1.1 está hecha (sesión 1); la sesión nueva debe retomar en la 2.1. -->
## 1. Anticipación

- [x] 1.1 Crear `game/data/camera_config.tres` con el factor de anticipación y leerlo desde el script de la cámara. Se verifica con un test de lógica del factor (`tests/unit/test_camera_config.gd`) y con V1.
- [ ] 1.2 Desplazar el encuadre hacia delante en proporción a la velocidad del personaje. Se verifica arrancando la escena y viendo el encuadre adelantado, y con el test unitario del cálculo del desplazamiento.

## 2. Encuadre y regresión

- [ ] 2.1 Limitar el desplazamiento para que la entidad jugable no salga del encuadre. Se verifica con un test de lógica y con la observación en partida.
- [ ] 2.2 Comprobar que la escena principal arranca sin errores y que el movimiento base no cambia. Se verifica con build y tests (V1) y dos minutos de juego.
