# STATE.md

Estado del proyecto. Léalo al iniciar cada sesión de trabajo y actualícelo al cerrarla.

## Estado actual

MVP completo, versión 1.0.0 (taller 9). Las seis historias de specs/spec.md están implementadas e integradas en main mediante un pull request por actividad:

- Entrada del niño con código de clase, alias y avatar, y sesión con cookie firmada (SessionMiddleware y SECRET_KEY).
- Pantalla de juego en /juego y /juego/{id}: la revisión de cada respuesta la hace el servidor y cada intento se registra con la fecha de Colombia.
- Mecánica Estrellas en app/servicios/mecanica.py, con GET /api/progreso y las estrellas visibles en el juego.
- Acceso del docente con usuario y contraseña guardada como hash PBKDF2-SHA256; solo el docente crea, modifica o elimina actividades.
- Reporte de progreso en /api/reporte y /docente/reporte, con intentos, actividades completadas, tiempo de juego y filtro por alias.
- README.md con las ocho secciones de la versión 1.0.
- 74 pruebas en verde y Ruff sin errores.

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
| 2026-12-04 | Manejar la sesión con SessionMiddleware y SECRET_KEY leída de una variable de entorno | La cookie firmada impide que el niño modifique la sesión para obtener otros permisos |
| 2026-12-04 | Revisar cada respuesta en el servidor y no enviar la respuesta correcta en /jugar | El navegador está en manos del usuario y puede leer o modificar lo que recibe |
| 2026-12-04 | Guardar la fecha del intento en hora de Colombia con Column(DateTime) | Render usa UTC y SQLModel rechaza fechas sin zona horaria en otras columnas |
| 2026-12-04 | Aislar la regla de Estrellas en app/servicios/mecanica.py con la constante UMBRAL_DOS_ESTRELLAS | La regla se prueba y se modifica sin afectar el juego, la API ni el reporte |
| 2026-12-04 | Guardar la contraseña del docente como hash PBKDF2-SHA256 con sal aleatoria y leerla de DOCENTE_CONTRASENA | Si la base de datos se filtra no se exponen contraseñas, y los secretos quedan fuera del código |
| 2026-12-04 | Calcular los minutos del reporte en la plantilla y conservar los segundos en la API | La API entrega el dato exacto y la página lo presenta de forma legible para el docente |

## Siguiente paso

Recorrido de aceptación en Render y etiqueta v1.0. Después, actividades extra del taller 9: mostrar las estrellas de cada niño en el reporte del docente (extra 1) y exportar el reporte a CSV (extra 2).
