from fastapi import APIRouter
from app.schema import CompletionResponse, MessageInput
from app.services import generate_response

router = APIRouter(prefix="/api/v1")


@router.post("/completions", response_model=CompletionResponse)
def llm_completions(body: MessageInput):
    response = generate_response(body.message)

    return CompletionResponse(response=response)
