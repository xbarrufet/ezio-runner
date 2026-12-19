<!-- PLANTILLA ILUSTRATIVA (UC-05). Ruta en el juego: spikes/v2-godot-cli/REPORT.md
     Los marcadores <...> se rellenan con lo observado. No hay resultados reales aquí. -->
# Informe del spike V2 en Godot · UC-05

- **Fecha:** <AAAA-MM-DD> · **Godot:** <versión> · **GdUnit4:** <versión fijada> · **Sistema:** <macOS/Linux/Windows>
- **Veredicto:** viable | con condiciones | riesgo pendiente
- **Condiciones (si las hay):** <p. ej. requiere ventana; requiere delta fijo y esperar por señal>

## Parte técnica (Godot, GdUnit4)

| Pregunta | Respuesta | Evidencia |
| --- | --- | --- |
| ¿Funciona en modo headless con entradas simuladas? (la documentación del CLI no lo describe) | <sí / no / solo con ventana> | <comando y salida> |
| ¿Basta `await_input_processed()` para que la acción llegue a `_physics_process`? | <sí / no, hace falta ...> | <traza> |
| ¿Un `delta_ms` fijo da física estable en 10 de 10 ejecuciones? | <n de 10; variación observada> | <tabla de ejecuciones> |
| ¿Cuánto dura cada ejecución? | <media y máximo en segundos> | <tabla de ejecuciones> |
| ¿Se leen estados (`get_state()`) y se esperan señales (`landed`)? | <sí / no> | `trace.jsonl` |

## Parte de integración (cadena desde OpenSpec)

| Pregunta | Respuesta | Evidencia |
| --- | --- | --- |
| ¿La cadena `validation.md` -> hook -> Godot -> evidencia funciona? | <sí / no> | registro de ejecuciones |
| ¿En qué modo (`suggest`, `auto`)? | <n de 3 por modo> | registro de ejecuciones |
| ¿Falla bien en el caso negativo (salto roto)? | <entrada V2 en «fallo» y Change no archivable: sí / no> | `evidence/V2-002/` |
| ¿Se distinguen el segundo y el tercer salto? (parte 3, E1) | <sí / no / pendiente de E1> | escenario `salto, salto, salto, aterrizaje, salto` |
| ¿Es reproducible? | <n de 10> | tabla de 10 ejecuciones |

Separar siempre lo que es soporte de la herramienta de lo que es obediencia del agente: con 3 ejecuciones por modo, lo segundo es una prueba de humo.

## Riesgos y siguientes pasos
- <riesgo y qué hacer en E3; si no hay headless, V2 con ventana>
