"""Operaciones de negocio para la entrada de los niños."""

from sqlmodel import Session, select

from app.modelos import Clase, Nino


def listar_ninos_de_clase(sesion: Session, codigo: str) -> list[Nino] | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    return sesion.exec(
        select(Nino).where(Nino.clase_id == clase.id).order_by(Nino.id)
    ).all()


def ingresar_nino(
    sesion: Session, codigo: str, nino_id: int, avatar: str
) -> Nino | None:
    clase = sesion.exec(select(Clase).where(Clase.codigo == codigo)).first()
    if clase is None:
        return None

    nino = sesion.exec(
        select(Nino).where(
            Nino.id == nino_id,
            Nino.clase_id == clase.id,
        )
    ).first()
    if nino is None:
        return None

    nino.avatar = avatar
    sesion.add(nino)
    sesion.commit()
    sesion.refresh(nino)
    return nino
