"""Configuración y dependencias de acceso a la base de datos."""

import os
from collections.abc import Generator

from sqlmodel import Session, SQLModel, create_engine

import app.modelos  # noqa: F401

URL_BASE_DE_DATOS = os.getenv("DATABASE_URL", "sqlite:///./plataforma.db")
argumentos_conexion = (
    {"check_same_thread": False} if URL_BASE_DE_DATOS.startswith("sqlite") else {}
)
motor = create_engine(URL_BASE_DE_DATOS, connect_args=argumentos_conexion)


def crear_tablas() -> None:
    """Crea las tablas declaradas en los modelos."""
    SQLModel.metadata.create_all(motor)


def obtener_sesion() -> Generator[Session, None, None]:
    """Entrega una sesión de base de datos y la cierra al terminar la petición."""
    with Session(motor) as sesion:
        yield sesion
