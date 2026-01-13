from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chain_service import get_general_chain

# Typical Router setup

router = APIRouter(
    prefix="/chat",
    tags=["chat"]
)

# Model
class ChatInputModel(BaseModel):
    input: str

# Import from chain-creation functions from the chain service
general_chain = get_general_chain()

# Generic chatbot esque endpoint
@router.post("/")
async def general_chat(chat: ChatInputModel):
    return general_chain.invoke(input= chat.input)
