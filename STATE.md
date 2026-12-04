# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

Taller 8 terminado en la rama taller-8/actividades:

- Especificación del MVP en specs/spec.md, con las seis historias y sus criterios Dado/Cuando/Entonces, y respuestas del cliente de la mecánica Estrellas en specs/respuestas-cliente.md.
- Modelo de datos con las tablas Clase, Nino, Actividad, Pregunta e Intento en app/modelos/__init__.py, conexión en app/db.py y diagrama entidad-relación en specs/plan.md.
- API de actividades (crear, listar, consultar, actualizar y eliminar) en /api/actividades, con las 12 pruebas de aceptación en verde.
- Carga inicial idempotente del curso de Inglés en app/datos_iniciales.py: 1 clase, 3 niños y 3 actividades de 5 preguntas, revisadas pregunta por pregunta.
- 21 pruebas en verde y Ruff sin errores.

## Decisiones

| Fecha | Decisión | Motivo |
| --- | --- | --- |
| 2026-11-13 | Usar la plantilla del curso con FastAPI | Es el stack definido para el proyecto |
| 2026-11-14 | Exponer GET /api/version usando proyecto.VERSION | Mantener una sola fuente de versión y verificar el contrato con una prueba |
| 2026-12-04 | Las respuestas del cliente prevalecen sobre los supuestos de dudas-encargo.md | Son la fuente oficial; por ejemplo, 2 estrellas se ganan desde 70 % y no desde 50 % |
| 2026-12-04 | Guardar opciones en una columna JSON | Una columna relacional guarda valores simples y las opciones son una lista |
| 2026-12-04 | Separar esquemas (app/esquemas.py), servicio y rutas | Las rutas quedan sin lógica de negocio y cada parte se prueba y cambia por separado |
| 2026-12-04 | Carga inicial idempotente, solo si no hay ninguna clase | Render borra la base de datos en cada despliegue y reiniciar no debe duplicar el contenido |
| 2026-12-04 | Variar la posición de la respuesta correcta y escribir los enunciados como «¿Cómo se dice … en inglés?» | Evita que el niño acierte eligiendo siempre la primera opción y deja clara la pregunta |

## Siguiente paso

Taller 9: entrada del niño con código de clase, alias y avatar; pantalla de juego; y regla de la mecánica Estrellas (3 estrellas con 100 %, 2 de 70 % a 99 % y 1 con menos de 70 %, conservando el mejor resultado).
