"""Esquemas de validación y respuesta de la API."""

from pydantic import BaseModel, Field, model_validator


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
