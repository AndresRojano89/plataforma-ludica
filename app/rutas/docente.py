"""Endpoints de ingreso y salida del docente."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Depends, Form, HTTPException, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.esquemas import DocenteRespuesta, FilaReporte, IngresoDocente
from app.modelos import Docente
from app.rutas.dependencias import SesionDep, docente_actual
from app.servicios import docentes, reporte

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")
router = APIRouter(tags=["Docente"])


@router.post("/api/docente/ingreso", response_model=DocenteRespuesta)
def ingresar(datos: IngresoDocente, request: Request, sesion: SesionDep):
    docente = docentes.autenticar(sesion, datos.usuario, datos.contrasena)
    if docente is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    request.session["docente_id"] = docente.id
    return docente


@router.post("/api/docente/salida", status_code=status.HTTP_204_NO_CONTENT)
def salir(request: Request):
    request.session.pop("docente_id", None)
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.get("/api/reporte", response_model=list[FilaReporte])
def obtener_reporte(
    docente: Annotated[Docente, Depends(docente_actual)],
    sesion: SesionDep,
    alias: str | None = None,
):
    if docente.id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)
    return reporte.obtener_reporte(sesion, alias)


@router.get("/docente/ingreso", response_class=HTMLResponse, include_in_schema=False)
def pagina_ingreso(request: Request):
    return plantillas.TemplateResponse(
        request,
        "ingreso_docente.html",
        {"aviso": None, "usuario": ""},
    )


@router.post("/docente/ingreso", response_class=HTMLResponse, include_in_schema=False)
def procesar_ingreso(
    request: Request,
    sesion: SesionDep,
    usuario: Annotated[str, Form()],
    contrasena: Annotated[str, Form()],
):
    docente: Docente | None = docentes.autenticar(sesion, usuario, contrasena)
    if docente is None:
        return plantillas.TemplateResponse(
            request,
            "ingreso_docente.html",
            {"aviso": "El usuario o la contraseña no son correctos.", "usuario": usuario},
        )

    request.session["docente_id"] = docente.id
    return RedirectResponse(
        url="/docente/reporte",
        status_code=status.HTTP_303_SEE_OTHER,
    )


def _docente_para_pagina(
    request: Request,
    sesion: SesionDep,
) -> Docente | RedirectResponse:
    try:
        return docente_actual(request, sesion)
    except HTTPException as error:
        if error.status_code != status.HTTP_401_UNAUTHORIZED:
            raise
        return RedirectResponse(
            url="/docente/ingreso",
            status_code=status.HTTP_303_SEE_OTHER,
        )


@router.get("/docente/reporte", response_class=HTMLResponse, include_in_schema=False)
def pagina_reporte(
    request: Request,
    sesion: SesionDep,
    alias: str | None = None,
):
    docente = _docente_para_pagina(request, sesion)
    if isinstance(docente, RedirectResponse):
        return docente

    return plantillas.TemplateResponse(
        request,
        "reporte.html",
        {
            "filas": reporte.reporte_para_pagina(sesion, alias),
            "alias": alias or "",
        },
    )


@router.post("/docente/salir", include_in_schema=False)
def salir_pagina(request: Request):
    request.session.pop("docente_id", None)
    return RedirectResponse(
        url="/docente/ingreso",
        status_code=status.HTTP_303_SEE_OTHER,
    )
