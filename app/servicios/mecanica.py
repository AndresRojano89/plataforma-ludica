"""Reglas de la mecánica Estrellas."""

from sqlmodel import Session, select

from app.modelos import Intento

UMBRAL_DOS_ESTRELLAS = 70


def estrellas_por_intento(aciertos: int, total: int) -> int:
    """Calcula las estrellas ganadas en un intento."""
    if aciertos == total:
        return 3
    if aciertos * 100 >= total * UMBRAL_DOS_ESTRELLAS:
        return 2
    return 1


def estrellas_por_actividad(sesion: Session, nino_id: int) -> dict[int, int]:
    """Devuelve las mejores estrellas del niño por cada actividad jugada."""
    intentos = sesion.exec(
        select(Intento).where(Intento.nino_id == nino_id)
    ).all()
    mejores: dict[int, int] = {}
    for intento in intentos:
        estrellas = estrellas_por_intento(intento.aciertos, intento.total)
        mejores[intento.actividad_id] = max(
            mejores.get(intento.actividad_id, 0),
            estrellas,
        )
    return mejores


def total_estrellas(sesion: Session, nino_id: int) -> int:
    """Suma las mejores estrellas del niño en cada actividad."""
    return sum(estrellas_por_actividad(sesion, nino_id).values())


def al_registrar_intento(sesion: Session, nino_id: int) -> None:
    """Punto de extensión ejecutado después de guardar un intento."""
    return None


def progreso(sesion: Session, nino_id: int) -> dict:
    """Devuelve las mejores estrellas por actividad y el total del niño."""
    estrellas = estrellas_por_actividad(sesion, nino_id)
    return {
        "estrellas": {str(actividad_id): valor for actividad_id, valor in estrellas.items()},
        "total": sum(estrellas.values()),
    }
