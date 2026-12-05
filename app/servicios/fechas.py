"""Funciones de fecha y hora de la aplicación."""

from datetime import datetime, timedelta, timezone


def ahora_colombia() -> datetime:
    """Devuelve la hora de Colombia sin información de zona horaria."""
    zona_colombia = timezone(timedelta(hours=-5))
    return datetime.now(zona_colombia).replace(tzinfo=None)
