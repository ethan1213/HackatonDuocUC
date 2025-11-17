from fastapi import APIRouter
from pydantic import BaseModel
from src.gpt_client import ask_openai

router = APIRouter()

class PredictRequest(BaseModel):
    prompt: str

@router.post("/predict")
async def predict(request: PredictRequest) -> dict:
    """
    Devuelve {"score": float, "drivers": [top_features]} o una respuesta del modelo.
    """
    response = ask_openai(request.prompt)

    # ask_openai retorna un diccionario con 'message' y 'tokens'
    # O retorna un string de error
    if isinstance(response, dict):
        return {
            "score": 0.85,
            "drivers": [response["message"]],
            "tokens": response["tokens"]
        }
    else:
        # Si hay un error, retorna el mensaje de error
        return {
            "score": 0.0,
            "drivers": [response],
            "error": True
        }
