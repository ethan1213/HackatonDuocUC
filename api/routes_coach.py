from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from src.gpt_client import ask_openai
import asyncio

router = APIRouter()

class CoachRequest(BaseModel):
    prompt: str

@router.post("/coach")
async def coach(request: CoachRequest) -> dict:
    """
    Devuelve un plan textual basado en la base de conocimiento /kb.
    """
    try:
        # Ejecuta ask_openai en un hilo separado (no bloquea el event loop)
        response = await asyncio.to_thread(
            ask_openai, f"Genera un plan de coaching para: {request.prompt}"
        )

        # ask_openai retorna un diccionario con 'message' y 'tokens'
        # O retorna un string de error
        if isinstance(response, dict):
            return {
                "plan": response["message"],
                "tokens": response["tokens"]
            }
        else:
            # Si hay un error, lanza una excepción HTTP
            raise HTTPException(status_code=500, detail=response)

    except HTTPException:
        raise  # Re-lanza las excepciones HTTP
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al generar plan: {str(e)}")
