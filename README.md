# Plataforma lúdica para el aprendizaje del inglés

## Descripción

Plataforma web lúdica para apoyar la enseñanza y la práctica de vocabulario en el curso de Inglés. La mecánica de Estrellas reconoce los resultados de los niños en las actividades. El producto está dirigido a docentes que gestionan el contenido y consultan el progreso, y a niños que participan mediante un código de clase, un alias y un avatar, sin correo electrónico. Los datos de ejemplo son ficticios.

## Funcionalidades

- **H1. Gestión de actividades:** el docente crea, consulta, actualiza y elimina actividades con preguntas de opción múltiple.
- **H2. Contenido inicial:** al iniciar con una base vacía, se cargan una clase de ejemplo, tres actividades y tres niños ficticios.
- **H3. Entrada del niño:** el niño ingresa el código de clase, elige su alias y selecciona un avatar, sin proporcionar correo.
- **H4. Resolución de actividades:** el niño responde preguntas y recibe de inmediato el resultado de cada respuesta; al completar una actividad se registra un intento.
- **H5. Mecánica de Estrellas:** cada intento obtiene de una a tres estrellas según los aciertos y se conserva el mejor resultado por actividad.
- **H6. Progreso:** el docente consulta las mejores estrellas, el total, las actividades más repetidas, el tiempo de juego y las actividades completadas de cada niño.

## Requisitos

- Python 3.11 o posterior y pip.
- PowerShell en Windows para seguir los comandos de ejecución local de esta guía.
- Las dependencias de desarrollo se instalan desde `requirements-dev.txt`; incluyen las dependencias de la aplicación, pytest, httpx y Ruff.

## Ejecución local

Desde la carpeta del proyecto, cree y active un entorno virtual, e instale las dependencias:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
```

Defina las variables de entorno en la misma ventana de PowerShell. Sustituya los textos entre corchetes por valores propios; estas variables se mantienen durante la sesión actual de PowerShell:

```powershell
$env:SECRET_KEY = "[clave secreta de ejemplo]"
$env:DOCENTE_CONTRASENA = "[contraseña del docente]"
```

Inicie el servidor de desarrollo:

```powershell
python -m uvicorn app.main:app --reload
```

La aplicación estará disponible en `http://127.0.0.1:8000`; la documentación interactiva de la API, en `http://127.0.0.1:8000/docs`.

## Pruebas

Ejecute las pruebas automatizadas:

```powershell
python -m pytest -v
```

Revise el estilo con Ruff:

```powershell
ruff check .
```

## Despliegue

El despliegue está configurado para Render mediante `render.yaml`. Conecte el repositorio a Render y utilice la configuración del servicio definida allí. Render genera `SECRET_KEY` automáticamente. Antes de iniciar el servicio, configure `DOCENTE_CONTRASENA` en las variables de entorno del servicio; esta contraseña se utiliza para crear el usuario docente inicial.

GitHub Actions ejecuta el flujo de integración continua en cada pull request y en cada push a `main`. El flujo instala las dependencias de desarrollo, ejecuta Ruff y pytest, y comprueba que la aplicación responda en `/salud`.

## Dirección pública

La aplicación publicada está en [https://plataforma-ludica-ort4.onrender.com](https://plataforma-ludica-ort4.onrender.com), según el valor de `URL_PUBLICA` en `app/proyecto.py`.

## Limitaciones conocidas

- En Render, la base de datos utiliza SQLite en un disco temporal. En el plan gratuito, ese disco se borra con cada despliegue y cuando el servicio se reactiva después de una suspensión por inactividad.
- Al borrarse el disco se pierden los intentos registrados. Al iniciar de nuevo, se crean otra vez el contenido inicial y el usuario docente.
- `GET /api/actividades` es público y muestra las respuestas correctas de las preguntas.
- El navegador envía los aciertos de cada intento; por tanto, el servidor no determina por sí solo si las respuestas reportadas son correctas.
