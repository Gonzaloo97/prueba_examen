"""Autenticacion con la cabecera X-API-Key (C2)."""

import secrets
from typing import Annotated

from fastapi import Header, HTTPException, status

from app.config import obtener_api_key

MENSAJE_NO_AUTORIZADO = "API key incorrecta o ausente"


def verificar_api_key(x_api_key: Annotated[str | None, Header()] = None) -> None:
    """401 si no hay clave configurada, si falta la cabecera o si no coincide."""
    clave_correcta = obtener_api_key()

    error_401 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=MENSAJE_NO_AUTORIZADO,
    )

    if clave_correcta is None or x_api_key is None:
        raise error_401

    if not secrets.compare_digest(x_api_key.encode(), clave_correcta.encode()):
        raise error_401
