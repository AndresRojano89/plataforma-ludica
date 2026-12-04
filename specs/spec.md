# Especificación

## Contexto

El cliente es un instituto de inglés para niños que ofrece una plataforma de vocabulario a colegios con pocos docentes especializados en inglés. La plataforma ayuda a los niños a reconocer vocabulario del curso de Inglés y permite que el docente gestione actividades y consulte el progreso sin necesitar dominar el idioma. Los roles del MVP son docente y niño; el niño entra con un código de clase, un alias y un avatar, sin correo. Durante el curso solo se usan datos ficticios.

## Historias de usuario

### H1. El docente gestiona las actividades del curso.

Como docente, quiero crear, listar, actualizar y eliminar actividades con sus preguntas, para administrar el contenido del curso.

**Criterios de aceptación**

- Dado que el docente envía una actividad con título, orden y 5 preguntas de 3 o 4 opciones con la respuesta correcta entre ellas, cuando la crea, entonces queda guardada con su id y el id de cada pregunta.
- Dado que el docente envía una actividad con menos de 5 preguntas, con título vacío o con una respuesta correcta que no está entre las opciones, cuando intenta crearla, entonces la plataforma la rechaza y no la guarda.
- Dado que existe una actividad con sus preguntas, cuando el docente la elimina, entonces se eliminan también sus preguntas.

### H2. La plataforma inicia con contenido del curso.

Como docente, quiero que la plataforma incluya contenido inicial, para comenzar con una clase, actividades y niños de ejemplo.

**Criterios de aceptación**

- Dada una base de datos vacía, cuando inicia la aplicación, entonces carga una clase de ejemplo, 3 actividades de 5 preguntas y 3 niños ficticios.
- Dada una base de datos con contenido, cuando inicia la aplicación, entonces no vuelve a cargar el contenido inicial.

### H3. El niño entra con el código de la clase, su alias y un avatar.

Como niño, quiero entrar con el código de la clase, mi alias y un avatar, para identificarme sin usar correo.

**Criterios de aceptación**

- Dado un código de clase válido, cuando el niño elige su alias entre los niños de esa clase y uno de los avatares `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`, entonces entra con esa identidad.
- Dado un código de clase válido, cuando el niño lo escribe, entonces ve la lista de alias de los niños de esa clase.

### H4. El niño resuelve una actividad y sabe de inmediato si acertó.

Como niño, quiero responder las preguntas de una actividad y recibir el resultado de cada respuesta, para saber si acerté.

**Criterios de aceptación**

- Dada una actividad con al menos 5 preguntas, cada una con 3 o 4 opciones y una respuesta correcta, cuando el niño selecciona una opción, entonces ve de inmediato si acertó.
- Dado un niño que responde todas las preguntas, cuando termina la actividad, entonces se registra un intento con aciertos, total de preguntas, duración en segundos y fecha.

### H5. La plataforma aplica la regla de la mecánica.

Como niño, quiero ganar estrellas de acuerdo con mis aciertos y conservar mi mejor resultado, para conocer mi progreso en las actividades.

**Criterios de aceptación**

- Dado que el niño acierta 5 de 5 preguntas, cuando termina la actividad, entonces gana 3 estrellas.
- Dado que el niño acierta 4 de 5 preguntas (80 %), cuando termina la actividad, entonces gana 2 estrellas.
- Dado que el niño acierta 3 de 5 preguntas (60 %), cuando termina la actividad, entonces gana 1 estrella.
- Dado que el niño repite una actividad, cuando obtiene menos estrellas que antes, entonces se conserva su mejor resultado y el total de estrellas es la suma de las mejores estrellas de cada actividad.

### H6. El docente consulta el progreso de cada niño.

Como docente, quiero consultar el progreso de cada niño, para conocer sus resultados y práctica.

**Criterios de aceptación**

- Dado un niño con intentos, cuando el docente consulta su progreso, entonces ve las mejores estrellas de cada actividad, el total de estrellas y las actividades más repetidas.
- Dado un niño con intentos, cuando el docente consulta su tiempo y actividad completada, entonces el tiempo es la suma de las duraciones de intentos y las actividades completadas se cuentan sin repetir.

## Requisitos funcionales

| Código | Requisito | Historia |
| --- | --- | --- |
| RF1 | El docente puede crear, listar, actualizar y eliminar actividades con sus preguntas. Una actividad tiene título y orden, y al menos 5 preguntas; cada pregunta tiene 3 o 4 opciones y una respuesta correcta que forma parte de ellas. La actividad y cada pregunta guardadas tienen su id. Al eliminar una actividad también se eliminan sus preguntas. | H1 |
| RF2 | Si la base de datos está vacía, la aplicación carga una clase de ejemplo, 3 actividades de 5 preguntas del curso y 3 niños ficticios. Si ya hay contenido, no vuelve a cargar esos datos iniciales. | H2 |
| RF3 | El niño escribe el código de la clase, elige su alias de la lista de niños de esa clase y selecciona uno de los avatares `colibri`, `tortuga`, `delfin`, `jaguar`, `buho` o `rana`. El acceso del niño no requiere correo. | H3 |
| RF4 | Las actividades consisten en preguntas con 3 o 4 opciones y una respuesta correcta. Al seleccionar una opción, el niño recibe de inmediato el resultado de si acertó. Al completar todas las preguntas se registra un intento con aciertos, total de preguntas, duración en segundos y fecha. | H4 |
| RF5 | Un intento con 100 % de aciertos da 3 estrellas; de 70 % a 99 %, 2 estrellas; y menos de 70 %, 1 estrella. Al repetir una actividad se conserva el mejor resultado; el total es la suma de las mejores estrellas de cada actividad. | H5 |
| RF6 | El docente consulta por niño las mejores estrellas de cada actividad, el total de estrellas, las actividades más repetidas, el tiempo de juego y las actividades completadas. El tiempo de juego suma la duración de los intentos y las actividades completadas se cuentan sin repetir. | H6 |

## Requisitos no funcionales

| Código | Requisito | Cómo se verifica |
| --- | --- | --- |
| RNF1 | Durante el curso solo se usan datos ficticios. | Revisar los datos de ejemplo y los datos usados en las pruebas y demostraciones. |
| RNF2 | El niño puede entrar sin correo. | Verificar el flujo de entrada con código de clase, alias y avatar, sin solicitar correo. |

## Casos límite

- La creación de una actividad se rechaza si el título está vacío, tiene menos de 5 preguntas o una respuesta correcta no está entre las opciones.
- Cada pregunta debe tener 3 o 4 opciones y una respuesta correcta.
- Si la base de datos no está vacía, no se vuelven a cargar los datos iniciales.
- Si el niño abandona una actividad antes de responder todas las preguntas, no se registra un intento ni se ganan estrellas.
- Terminar una actividad siempre da al menos 1 estrella, incluso si el porcentaje de aciertos es menor que 70 %.
- El cálculo de estrellas se basa en el porcentaje de aciertos: 100 % da 3 estrellas; de 70 % a 99 %, 2; menos de 70 %, 1.

## Fuera de alcance

- Actividades que no sean preguntas con 3 o 4 opciones y una sola respuesta correcta, incluidas las de arrastrar y soltar.
- Actividades de escuchar una palabra y tocar el elemento correspondiente, por ejemplo escuchar red y tocar el color.
- Evaluar si el niño pronuncia correctamente las palabras.

## Criterios de terminado

- Están incluidas las seis historias de usuario y cada una tiene al menos dos criterios de aceptación verificables.
- Las actividades cumplen el formato y las reglas de validación descritas en esta especificación.
- El contenido inicial solo se carga cuando la base de datos está vacía.
- La regla de estrellas y las métricas del docente cumplen los requisitos funcionales especificados.
- Los datos utilizados en el curso son ficticios y la entrada del niño no solicita correo.

## Dudas abiertas

| Duda | Supuesto |
| --- | --- |
| ¿Qué criterio define que el niño pronuncia bien una palabra, y esa función es obligatoria u opcional? | La pronunciación queda fuera del MVP; el niño ve la imagen, escucha la palabra y la reconoce. |
| ¿Cuándo se considera que una palabra está "aprendida"? | Una palabra está aprendida cuando el niño la acierta en una actividad terminada con 3 estrellas. |
| ¿Para qué grados de primaria es el vocabulario de los estándares del Ministerio? | El MVP cubre un solo nivel, de 1.º a 3.º de primaria, con los 7 temas del encargo. |
| ¿Qué palabras específicas y cuántas incluye cada tema (animales, colores, números, comida, familia, casa, salón)? | Cada tema tiene 8 palabras con imagen y audio. |
| ¿Quién crea la clase y su código de acceso, y cómo lo obtiene el docente? | El docente crea la clase en la plataforma y el sistema genera un código de 6 caracteres. |
| Si dos niños de la misma clase eligen el mismo avatar, ¿cómo se distinguen sin correo ni datos personales? | En una misma clase, cada avatar solo lo puede tener un niño. |
| ¿Los temas tienen un orden fijo o el docente elige el orden de los temas que activa? | El docente activa los temas que quiera; el niño ve solo los activos, en el orden del encargo. |
