"""Endpoints de la API para administrar actividades."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlmodel import Session

from app.db import obtener_sesion
from app.esquemas import ActividadEntrada, ActividadRespuesta
from app.servicios import actividades

router = APIRouter(prefix="/api/actividades", tags=["Actividades"])


@router.get("", response_model=list[ActividadRespuesta])
def listar_actividades(
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    return actividades.listar_actividades(sesion)


@router.post("", response_model=ActividadRespuesta, status_code=status.HTTP_201_CREATED)
def crear_actividad(
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    return actividades.crear_actividad(sesion, datos)


@router.get("/{actividad_id}", response_model=ActividadRespuesta)
def obtener_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    actividad = actividades.obtener_actividad(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return actividad


@router.put("/{actividad_id}", response_model=ActividadRespuesta)
def actualizar_actividad(
    actividad_id: int,
    datos: ActividadEntrada,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    actividad = actividades.actualizar_actividad(sesion, actividad_id, datos)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return actividad


@router.delete("/{actividad_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_actividad(
    actividad_id: int,
    sesion: Annotated[Session, Depends(obtener_sesion)],
):
    if not actividades.eliminar_actividad(sesion, actividad_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
