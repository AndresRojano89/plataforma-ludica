"""Operaciones de negocio para administrar actividades y preguntas."""

from sqlmodel import Session, select

from app.esquemas import ActividadEntrada
from app.modelos import Actividad, Pregunta


def _representar_actividad(sesion: Session, actividad: Actividad) -> dict:
    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad.id)
        .order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "orden": actividad.orden,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
                "respuesta_correcta": pregunta.respuesta_correcta,
            }
            for pregunta in preguntas
        ],
    }


def listar_actividades(sesion: Session) -> list[dict]:
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    return [_representar_actividad(sesion, actividad) for actividad in actividades]


def obtener_actividad(sesion: Session, actividad_id: int) -> dict | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None
    return _representar_actividad(sesion, actividad)


def crear_actividad(sesion: Session, datos: ActividadEntrada) -> dict:
    actividad = Actividad(
        titulo=datos.titulo,
        descripcion=datos.descripcion,
        orden=datos.orden,
    )
    sesion.add(actividad)
    sesion.flush()
    for datos_pregunta in datos.preguntas:
        sesion.add(
            Pregunta(
                **datos_pregunta.model_dump(),
                actividad_id=actividad.id,
            )
        )
    sesion.commit()
    sesion.refresh(actividad)
    return _representar_actividad(sesion, actividad)


def actualizar_actividad(
    sesion: Session, actividad_id: int, datos: ActividadEntrada
) -> dict | None:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    actividad.titulo = datos.titulo
    actividad.descripcion = datos.descripcion
    actividad.orden = datos.orden
    preguntas_existentes = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas_existentes:
        sesion.delete(pregunta)
    for datos_pregunta in datos.preguntas:
        sesion.add(
            Pregunta(
                **datos_pregunta.model_dump(),
                actividad_id=actividad_id,
            )
        )

    sesion.add(actividad)
    sesion.commit()
    sesion.refresh(actividad)
    return _representar_actividad(sesion, actividad)


def eliminar_actividad(sesion: Session, actividad_id: int) -> bool:
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return False

    preguntas = sesion.exec(
        select(Pregunta).where(Pregunta.actividad_id == actividad_id)
    ).all()
    for pregunta in preguntas:
        sesion.delete(pregunta)
    sesion.delete(actividad)
    sesion.commit()
    return True
