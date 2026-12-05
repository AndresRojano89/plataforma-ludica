"""Consultas del reporte de progreso de los niños."""

from sqlalchemy import func
from sqlmodel import Session, select

from app.modelos import Actividad, Intento, Nino
from app.servicios import mecanica


def obtener_reporte(sesion: Session, alias: str | None = None) -> list[dict]:
    """Resume intentos, actividades distintas y tiempo para cada niño."""
    consulta = (
        select(
            Nino.id.label("nino_id"),
            Nino.alias,
            Nino.avatar,
            func.count(Intento.id).label("intentos"),
            func.count(func.distinct(Intento.actividad_id)).label(
                "actividades_completadas"
            ),
            func.coalesce(func.sum(Intento.duracion_segundos), 0).label(
                "tiempo_juego_segundos"
            ),
        )
        .outerjoin(Intento, Intento.nino_id == Nino.id)
        .group_by(Nino.id, Nino.alias, Nino.avatar)
        .order_by(Nino.alias)
    )
    if alias:
        texto = (
            alias.replace("\\", "\\\\")
            .replace("%", "\\%")
            .replace("_", "\\_")
        )
        consulta = consulta.where(Nino.alias.ilike(f"%{texto}%", escape="\\"))

    filas = sesion.exec(consulta).all()
    return [
        {
            "nino_id": fila.nino_id,
            "alias": fila.alias,
            "avatar": fila.avatar,
            "intentos": fila.intentos,
            "actividades_completadas": fila.actividades_completadas,
            "tiempo_juego_segundos": fila.tiempo_juego_segundos,
        }
        for fila in filas
    ]


def actividades_mas_repetidas(sesion: Session, nino_id: int) -> list[str]:
    """Devuelve los títulos de las actividades con más intentos del niño."""
    filas = sesion.exec(
        select(
            Actividad.titulo.label("titulo"),
            func.count(Intento.id).label("cantidad"),
        )
        .join(Intento, Intento.actividad_id == Actividad.id)
        .where(Intento.nino_id == nino_id)
        .group_by(Actividad.id, Actividad.titulo)
    ).all()
    if not filas:
        return []

    maximo_intentos = max(fila.cantidad for fila in filas)
    return [fila.titulo for fila in filas if fila.cantidad == maximo_intentos]


def reporte_para_pagina(sesion: Session, alias: str | None = None) -> list[dict]:
    """Prepara las métricas de estrellas y práctica para la página del reporte."""
    filas = obtener_reporte(sesion, alias)
    actividades = sesion.exec(select(Actividad).order_by(Actividad.orden)).all()
    for fila in filas:
        progreso = mecanica.progreso(sesion, fila["nino_id"])
        estrellas = progreso["estrellas"]
        fila["estrellas_por_actividad"] = [
            {"titulo": actividad.titulo, "estrellas": estrellas[str(actividad.id)]}
            for actividad in actividades
            if str(actividad.id) in estrellas
        ]
        fila["total_estrellas"] = progreso["total"]
        fila["actividades_mas_repetidas"] = actividades_mas_repetidas(
            sesion,
            fila["nino_id"],
        )
    return filas
