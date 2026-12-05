"""Contenido ficticio para iniciar el curso de Inglés."""

import os

from sqlmodel import Session, select

from app.modelos import Actividad, Clase, Docente, Nino, Pregunta
from app.servicios.docentes import crear_docente

ACTIVIDADES_INICIALES = [
    {
        "titulo": "Animales",
        "descripcion": "Reconocer en inglés nombres de animales comunes.",
        "orden": 1,
        "preguntas": [
            ("¿Cómo se dice perro en inglés?", ["dog", "cat", "bird"], "dog"),
            ("¿Cómo se dice gato en inglés?", ["dog", "cat", "fish"], "cat"),
            ("¿Cómo se dice pájaro en inglés?", ["rabbit", "fish", "bird"], "bird"),
            ("¿Cómo se dice tortuga en inglés?", ["turtle", "frog", "snake"], "turtle"),
            ("¿Cómo se dice rana en inglés?", ["duck", "frog", "horse"], "frog"),
        ],
    },
    {
        "titulo": "Colores y números",
        "descripcion": "Practicar palabras básicas para colores y números.",
        "orden": 2,
        "preguntas": [
            ("¿Cómo se dice rojo en inglés?", ["red", "blue", "green"], "red"),
            ("¿Cómo se dice azul en inglés?", ["yellow", "blue", "pink"], "blue"),
            ("¿Cómo se dice tres en inglés?", ["two", "four", "three"], "three"),
            ("¿Cómo se dice cinco en inglés?", ["six", "five", "seven"], "five"),
            ("¿Cómo se dice diez en inglés?", ["ten", "eight", "twelve"], "ten"),
        ],
    },
    {
        "titulo": "Mi mundo en inglés",
        "descripcion": "Aprender vocabulario de comida, familia, casa y objetos del salón.",
        "orden": 3,
        "preguntas": [
            ("¿Cómo se dice pan en inglés?", ["milk", "rice", "bread"], "bread"),
            ("¿Cómo se dice madre en inglés?", ["mother", "sister", "father"], "mother"),
            ("¿Cómo se dice cocina en inglés?", ["bedroom", "kitchen", "garden"], "kitchen"),
            ("¿Cómo se dice libro en inglés?", ["pencil", "window", "book"], "book"),
            ("¿Cómo se dice silla en inglés?", ["table", "chair", "door"], "chair"),
        ],
    },
]

NINOS_INICIALES = [
    ("Colibrí", "colibri"),
    ("Tortuga", "tortuga"),
    ("Delfín", "delfin"),
]


def cargar_datos_iniciales(sesion: Session) -> None:
    """Carga el contenido del curso solo cuando todavía no hay clases."""
    clase_existente = sesion.exec(select(Clase).limit(1)).first()
    if clase_existente is not None:
        return

    clase = Clase(nombre="Aula de Inglés", codigo="INGLES")
    sesion.add(clase)
    sesion.flush()

    for alias, avatar in NINOS_INICIALES:
        sesion.add(Nino(alias=alias, avatar=avatar, clase_id=clase.id))

    for datos_actividad in ACTIVIDADES_INICIALES:
        preguntas = datos_actividad["preguntas"]
        actividad = Actividad(
            titulo=datos_actividad["titulo"],
            descripcion=datos_actividad["descripcion"],
            orden=datos_actividad["orden"],
        )
        sesion.add(actividad)
        sesion.flush()
        for enunciado, opciones, respuesta_correcta in preguntas:
            sesion.add(
                Pregunta(
                    enunciado=enunciado,
                    opciones=opciones,
                    respuesta_correcta=respuesta_correcta,
                    actividad_id=actividad.id,
                )
            )

    sesion.commit()


def crear_docente_inicial(sesion: Session) -> None:
    """Crea el docente configurado si existe una contraseña y no hay docentes."""
    contrasena = os.getenv("DOCENTE_CONTRASENA")
    if not contrasena:
        return

    docente_existente = sesion.exec(select(Docente).limit(1)).first()
    if docente_existente is None:
        crear_docente(sesion, "docente", contrasena)
