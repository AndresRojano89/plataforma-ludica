import re

import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from app.db import obtener_sesion
from app.main import app
from app.modelos import Actividad, Clase, Intento, Nino
from app.servicios.docentes import crear_docente


@pytest.fixture
def sesion():
    motor = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    SQLModel.metadata.create_all(motor)
    with Session(motor) as sesion:
        yield sesion
    motor.dispose()


@pytest.fixture
def cliente(sesion):
    app.dependency_overrides[obtener_sesion] = lambda: sesion
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def cliente_docente_con_intentos(cliente, sesion):
    clase = Clase(nombre="Clase de prueba", codigo="ABC123")
    sesion.add(clase)
    sesion.flush()
    nino = Nino(alias="Colibrí", avatar="colibri", clase_id=clase.id)
    actividad = Actividad(titulo="Animales", orden=1)
    sesion.add(nino)
    sesion.add(actividad)
    sesion.flush()
    sesion.add_all(
        [
            Intento(
                nino_id=nino.id,
                actividad_id=actividad.id,
                aciertos=4,
                total=5,
                duracion_segundos=30,
            ),
            Intento(
                nino_id=nino.id,
                actividad_id=actividad.id,
                aciertos=5,
                total=5,
                duracion_segundos=25,
            ),
        ]
    )
    sesion.commit()

    crear_docente(sesion, "docente", "clave-de-prueba")
    respuesta = cliente.post(
        "/api/docente/ingreso",
        json={"usuario": "docente", "contrasena": "clave-de-prueba"},
    )
    assert respuesta.status_code == 200
    return cliente


def test_reporte_muestra_estrellas_y_actividad_mas_repetida(
    cliente_docente_con_intentos,
):
    respuesta = cliente_docente_con_intentos.get("/docente/reporte")

    assert respuesta.status_code == 200
    assert "Total: 3 ★" in respuesta.text
    assert re.search(r"Más repetidas:</strong>\s*Animales", respuesta.text)
