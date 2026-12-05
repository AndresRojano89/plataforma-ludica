"""Endpoints de ingreso y salida del docente."""

from pathlib import Path
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException, Request, Response, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app.esquemas import DocenteRespuesta, IngresoDocente
from app.modelos import Docente
from app.rutas.dependencias import SesionDep
from app.servicios import docentes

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
