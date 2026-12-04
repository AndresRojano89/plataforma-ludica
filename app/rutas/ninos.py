"""Endpoints de la API para la entrada de los niños."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, Response, status

from app.esquemas import IngresoNino, NinoRespuesta
from app.rutas.dependencias import SesionDep, nino_actual
from app.servicios import ninos

router = APIRouter(tags=["Niños"])


@router.get(
    "/api/clases/{codigo}/ninos",
    response_model=list[NinoRespuesta],
)
def listar_ninos(codigo: str, sesion: SesionDep):
    resultado = ninos.listar_ninos_de_clase(sesion, codigo)
    if resultado is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return resultado


@router.post("/api/ingreso", response_model=NinoRespuesta)
def ingresar(datos: IngresoNino, request: Request, sesion: SesionDep):
    nino = ninos.ingresar_nino(sesion, datos.codigo, datos.nino_id, datos.avatar)
    if nino is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    request.session["nino_id"] = nino.id
    return nino


@router.get("/api/yo", response_model=NinoRespuesta)
def obtener_nino_actual(
    nino: Annotated[NinoRespuesta, Depends(nino_actual)],
):
    return nino


@router.post("/api/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    request.session.pop("nino_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)
