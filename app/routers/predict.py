"""POST /predict: riesgo de retraso de un envio (C3)."""

from fastapi import APIRouter, Depends

from app.dependencies import ModeloDep
from app.security import verificar_api_key
from envios.inference import predecir
from envios.schemas import EnvioEntrada, PrediccionSalida

router = APIRouter(tags=["prediccion"], dependencies=[Depends(verificar_api_key)])


@router.post(
    "/predict",
    response_model=PrediccionSalida,
    responses={
        401: {"description": "API key incorrecta o ausente"},
        503: {"description": "Modelo no disponible"},
    },
)
def predict(envio: EnvioEntrada, modelo: ModeloDep) -> PrediccionSalida:
    return predecir(envio, modelo)
