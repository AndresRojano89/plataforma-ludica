"""Esquemas de validación y respuesta de la API."""

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

AvatarNino = Literal["colibri", "tortuga", "delfin", "jaguar", "buho", "rana"]
AVATARES_NINO = ("colibri", "tortuga", "delfin", "jaguar", "buho", "rana")


class PreguntaEntrada(BaseModel):
    enunciado: str
    opciones: list[str] = Field(min_length=3, max_length=4)
    respuesta_correcta: str

    @model_validator(mode="after")
    def validar_respuesta_correcta(self):
        if self.respuesta_correcta not in self.opciones:
            raise ValueError("La respuesta correcta debe estar entre las opciones")
        return self


class ActividadEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    descripcion: str | None = ""
    orden: int
    preguntas: list[PreguntaEntrada] = Field(min_length=5)

    @model_validator(mode="after")
    def validar_titulo_no_vacio(self):
        if not self.titulo.strip():
            raise ValueError("El título no puede estar vacío")
        return self


class PreguntaRespuesta(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]
    respuesta_correcta: str


class ActividadRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    orden: int
    preguntas: list[PreguntaRespuesta]


class IngresoNino(BaseModel):
    codigo: str
    nino_id: int
    avatar: AvatarNino


class NinoRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    alias: str
    avatar: str


class IngresoDocente(BaseModel):
    usuario: str
    contrasena: str


class DocenteRespuesta(BaseModel):
    usuario: str


class FilaReporte(BaseModel):
    nino_id: int
    alias: str
    avatar: str
    intentos: int
    actividades_completadas: int
    tiempo_juego_segundos: int


class PreguntaJuegoRespuesta(BaseModel):
    id: int
    enunciado: str
    opciones: list[str]


class ActividadJuegoRespuesta(BaseModel):
    id: int
    titulo: str
    descripcion: str | None
    preguntas: list[PreguntaJuegoRespuesta]


class RespuestaJuegoEntrada(BaseModel):
    pregunta_id: int
    respuesta: str


class RetroalimentacionRespuesta(BaseModel):
    correcta: bool
    respuesta_correcta: str


class IntentoEntrada(BaseModel):
    actividad_id: int
    aciertos: int = Field(ge=0)
    total: int = Field(ge=1)
    duracion_segundos: int = Field(ge=0)

    @model_validator(mode="after")
    def validar_aciertos_no_superen_total(self):
        if self.aciertos > self.total:
            raise ValueError("Los aciertos no pueden superar el total")
        return self


class IntentoRespuesta(BaseModel):
    id: int
    actividad_id: int
    aciertos: int
    total: int
    porcentaje: float
    estrellas: int
    fecha: datetime
