"""Operaciones de negocio para el juego de actividades."""

from sqlmodel import Session, select

from app.esquemas import IntentoEntrada
from app.modelos import Actividad, Intento, Nino, Pregunta
from app.servicios.fechas import ahora_colombia


def listar_actividades(sesion: Session) -> list[dict]:
    """Lista las actividades en el orden configurado para el curso."""
    actividades = sesion.exec(
        select(Actividad).order_by(Actividad.orden, Actividad.id)
    ).all()
    return [
        {
            "id": actividad.id,
            "titulo": actividad.titulo,
            "descripcion": actividad.descripcion,
        }
        for actividad in actividades
    ]


def obtener_actividad_para_jugar(
    sesion: Session, actividad_id: int
) -> dict | None:
    """Obtiene las preguntas y opciones de una actividad sin sus respuestas."""
    actividad = sesion.get(Actividad, actividad_id)
    if actividad is None:
        return None

    preguntas = sesion.exec(
        select(Pregunta)
        .where(Pregunta.actividad_id == actividad_id)
        .order_by(Pregunta.id)
    ).all()
    return {
        "id": actividad.id,
        "titulo": actividad.titulo,
        "descripcion": actividad.descripcion,
        "preguntas": [
            {
                "id": pregunta.id,
                "enunciado": pregunta.enunciado,
                "opciones": pregunta.opciones,
            }
            for pregunta in preguntas
        ],
    }


def revisar_respuesta(
    sesion: Session, actividad_id: int, pregunta_id: int, respuesta: str
) -> dict | None:
    """Revisa una respuesta si la pregunta pertenece a la actividad indicada."""
    pregunta = sesion.exec(
        select(Pregunta).where(
            Pregunta.id == pregunta_id,
            Pregunta.actividad_id == actividad_id,
        )
    ).first()
    if pregunta is None:
        return None

    return {
        "correcta": respuesta == pregunta.respuesta_correcta,
        "respuesta_correcta": pregunta.respuesta_correcta,
    }


def registrar_intento(
    sesion: Session, nino: Nino, datos: IntentoEntrada
) -> dict | None:
    """Guarda el intento del niño si la actividad existe."""
    actividad = sesion.get(Actividad, datos.actividad_id)
    if actividad is None:
        return None

    intento = Intento(
        nino_id=nino.id,
        actividad_id=datos.actividad_id,
        aciertos=datos.aciertos,
        total=datos.total,
        duracion_segundos=datos.duracion_segundos,
        fecha=ahora_colombia(),
    )
    sesion.add(intento)
    sesion.commit()
    sesion.refresh(intento)
    return {
        "id": intento.id,
        "actividad_id": intento.actividad_id,
        "aciertos": intento.aciertos,
        "total": intento.total,
        "porcentaje": intento.aciertos * 100 / intento.total,
        "fecha": intento.fecha,
    }
