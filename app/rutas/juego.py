"""Endpoints de la API para jugar y registrar intentos."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status

from app.esquemas import (
    ActividadJuegoRespuesta,
    IntentoEntrada,
    IntentoRespuesta,
    RespuestaJuegoEntrada,
    RetroalimentacionRespuesta,
)
from app.modelos import Nino
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import juego, mecanica

router = APIRouter(tags=["Juego"])
NinoActualDep = Annotated[Nino, Depends(nino_actual)]


@router.get(
    "/api/actividades/{actividad_id}/jugar",
    response_model=ActividadJuegoRespuesta,
)
def obtener_actividad(
    actividad_id: int,
    sesion: SesionDep,
    _: NinoActualDep,
):
    actividad = juego.obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return actividad


@router.post(
    "/api/actividades/{actividad_id}/respuestas",
    response_model=RetroalimentacionRespuesta,
)
def responder_pregunta(
    actividad_id: int,
    datos: RespuestaJuegoEntrada,
    sesion: SesionDep,
    _: NinoActualDep,
):
    resultado = juego.revisar_respuesta(
        sesion, actividad_id, datos.pregunta_id, datos.respuesta
    )
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return resultado


@router.post(
    "/api/intentos",
    response_model=IntentoRespuesta,
    status_code=status.HTTP_201_CREATED,
)
def guardar_intento(
    datos: IntentoEntrada,
    sesion: SesionDep,
    nino: NinoActualDep,
):
    intento = juego.registrar_intento(sesion, nino, datos)
    if intento is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    mecanica.al_registrar_intento(sesion, nino.id)
    intento["estrellas"] = mecanica.estrellas_por_intento(datos.aciertos, datos.total)
    return intento


@router.get("/api/progreso")
def obtener_progreso(sesion: SesionDep, nino: NinoActualDep):
    return mecanica.progreso(sesion, nino.id)
