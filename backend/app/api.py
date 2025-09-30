from fastapi import APIRouter
from pydantic import BaseModel
from app.memory.redis_client import RedisMemory
from app.storage.logger import ConversationLogger
import google.generativeai as genai
import os

router = APIRouter()
redis = RedisMemory()
logger = ConversationLogger()

GENAI_KEY = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not GENAI_KEY:
    raise RuntimeError("Gemini API key not found. Set the GOOGLE_API_KEY or GEMINI_API_KEY environment variable.")

# Configure Gemini API
genai.configure(api_key=GENAI_KEY)

class MessageIn(BaseModel):
    session_id: str
    text: str

@router.post("/message")
async def message(msg: MessageIn):
    # Save user message in memory
    redis.append_message(msg.session_id, "user", msg.text)

    # Get context (previous conversation)
    context = redis.get_context(msg.session_id)

    # Convert memory context into Gemini format
    history = []
    for m in context:
        history.append({"role": m["role"], "parts": [m["content"]]})

    # Add the current user message
    history.append({"role": "user", "parts": [msg.text]})

    # Create chat with Gemini
    model = genai.GenerativeModel("gemini-2.5-flash")
    chat = model.start_chat(history=history)
    response = chat.send_message(msg.text)

    reply = response.text

    # Save bot response in memory
    redis.append_message(msg.session_id, "model", reply)

    # Log conversation
    logger.log_message(msg.session_id, "user", msg.text)
    logger.log_message(msg.session_id, "bot", reply, meta={"model": "gemini-2.5-flash"})

    return {"reply": reply}
