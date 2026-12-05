"""Funciones criptográficas para las credenciales de acceso."""

import hashlib
import hmac
import secrets

ITERACIONES_PBKDF2 = 600_000
TAMANO_SAL = 16


def generar_hash(contrasena: str) -> str:
    """Genera un hash PBKDF2-SHA256 con una sal aleatoria."""
    sal = secrets.token_bytes(TAMANO_SAL)
    hash_bytes = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        ITERACIONES_PBKDF2,
    )
    return f"pbkdf2_sha256${ITERACIONES_PBKDF2}${sal.hex()}${hash_bytes.hex()}"


def verificar_contrasena(contrasena: str, hash_guardado: str) -> bool:
    """Verifica la contraseña frente al formato PBKDF2-SHA256 guardado."""
    partes = hash_guardado.split("$")
    if len(partes) != 4 or partes[0] != "pbkdf2_sha256":
        return False

    try:
        iteraciones = int(partes[1])
        sal = bytes.fromhex(partes[2])
        hash_esperado = bytes.fromhex(partes[3])
    except ValueError:
        return False

    if (
        iteraciones != ITERACIONES_PBKDF2
        or len(sal) != TAMANO_SAL
        or len(hash_esperado) != hashlib.sha256().digest_size
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256",
        contrasena.encode("utf-8"),
        sal,
        iteraciones,
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)
