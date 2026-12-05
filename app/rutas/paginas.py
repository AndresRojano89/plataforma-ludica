"""Páginas HTML de la aplicación."""

from pathlib import Path
from typing import Annotated
from urllib.parse import quote

from fastapi import APIRouter, Form, HTTPException, Request, status
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

from app import proyecto
from app.esquemas import AVATARES_NINO, AvatarNino
from app.modelos import Nino
from app.rutas.dependencias import SesionDep
from app.servicios import juego, mecanica, ninos

CARPETA_APP = Path(__file__).resolve().parent.parent
plantillas = Jinja2Templates(directory=CARPETA_APP / "templates")

router = APIRouter(include_in_schema=False)


def _pagina_codigo(request: Request, aviso: str | None = None):
    return plantillas.TemplateResponse(
        request,
        "entrar.html",
        {"aviso": aviso},
    )


def _nino_de_pagina(request: Request, sesion: SesionDep) -> Nino | RedirectResponse:
    nino_id = request.session.get("nino_id")
    nino = sesion.get(Nino, nino_id) if isinstance(nino_id, int) else None
    if nino is None:
        return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)
    return nino


@router.get("/", response_class=HTMLResponse)
def inicio(request: Request):
    return plantillas.TemplateResponse(
        request,
        "inicio.html",
        {
            "aprendiz": proyecto.APRENDIZ,
            "curso": proyecto.CURSO,
            "mecanica": proyecto.MECANICA,
            "version": proyecto.VERSION,
        },
    )


@router.get("/entrar", response_class=HTMLResponse)
def pagina_entrada(request: Request, codigo: str | None = None):
    if codigo:
        return RedirectResponse(
            url=f"/entrar/{quote(codigo.strip().upper(), safe='')}",
            status_code=status.HTTP_303_SEE_OTHER,
        )
    return _pagina_codigo(request)


@router.get("/entrar/{codigo}", response_class=HTMLResponse)
def pagina_seleccion_nino(request: Request, codigo: str, sesion: SesionDep):
    lista_ninos = ninos.listar_ninos_de_clase(sesion, codigo)
    if lista_ninos is None:
        return _pagina_codigo(request, "No encontramos una clase con ese código.")

    return plantillas.TemplateResponse(
        request,
        "seleccionar_nino.html",
        {
            "codigo": codigo,
            "ninos": lista_ninos,
            "avatares": AVATARES_NINO,
        },
    )


@router.post("/entrar/{codigo}")
def procesar_entrada_nino(
    codigo: str,
    request: Request,
    sesion: SesionDep,
    nino_id: Annotated[int, Form()],
    avatar: Annotated[AvatarNino, Form()],
):
    nino = ninos.ingresar_nino(sesion, codigo, nino_id, avatar)
    if nino is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    request.session["nino_id"] = nino.id
    return RedirectResponse(url="/juego", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/juego", response_class=HTMLResponse)
def pagina_juego(request: Request, sesion: SesionDep):
    nino = _nino_de_pagina(request, sesion)
    if isinstance(nino, RedirectResponse):
        return nino
    return plantillas.TemplateResponse(
        request,
        "juego.html",
        {
            "nino": nino,
            "actividades": juego.listar_actividades(sesion),
            "progreso": mecanica.progreso(sesion, nino.id),
        },
    )


@router.get("/juego/{actividad_id}", response_class=HTMLResponse)
def pagina_actividad(
    actividad_id: int,
    request: Request,
    sesion: SesionDep,
):
    nino = _nino_de_pagina(request, sesion)
    if isinstance(nino, RedirectResponse):
        return nino

    actividad = juego.obtener_actividad_para_jugar(sesion, actividad_id)
    if actividad is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return plantillas.TemplateResponse(
        request,
        "jugar.html",
        {"nino": nino, "actividad": actividad},
    )


@router.post("/salir")
def salir(request: Request):
    request.session.clear()
    return RedirectResponse(url="/entrar", status_code=status.HTTP_303_SEE_OTHER)


@router.get("/sw.js")
def service_worker():
    """El service worker se sirve desde la raíz para controlar todo el sitio."""
    return FileResponse(
        CARPETA_APP / "static" / "sw.js",
        media_type="application/javascript",
        headers={"Cache-Control": "no-cache"},
    )
