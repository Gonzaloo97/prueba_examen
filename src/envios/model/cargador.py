"""Carga del modelo: un joblib con el payload {"modelo", "variables", "version"} (B3)."""

from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any

import joblib

from envios.config import RUTA_MODELO
from envios.data.features import VARIABLES

CLAVES_PAYLOAD = {"modelo", "variables", "version"}


class ModeloIncompatible(ValueError):
    """El fichero existe pero no corresponde con el codigo actual (HECHO)."""


@dataclass(frozen=True)
class ModeloCargado:
    """Modelo listo para predecir (HECHO)."""

    modelo: Any
    version: str


@lru_cache(maxsize=None)
def cargar_modelo(ruta: Path = RUTA_MODELO) -> ModeloCargado:
    """Carga el payload una sola vez y comprueba que es compatible."""
    try:
        payload = joblib.load(ruta)
    except FileNotFoundError as exc:
        raise FileNotFoundError(
            f"No existe el modelo en {ruta}. Genera el modelo con: uv run entrenar"
        ) from exc

    if not isinstance(payload, dict) or set(payload) != CLAVES_PAYLOAD:
        raise ModeloIncompatible(
            "El payload debe ser un dict con las claves modelo, variables y version."
        )
    if payload["variables"] != VARIABLES:
        raise ModeloIncompatible("Las variables del modelo no coinciden con VARIABLES.")

    return ModeloCargado(modelo=payload["modelo"], version=payload["version"])
