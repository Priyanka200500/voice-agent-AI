from fastapi import FastAPI, WebSocket
from fastapi.responses import FileResponse
from session import VoiceSession, SessionState, Turn
from providers.base import LLMProvider

app = FastAPI()



# MOCK LLM

class SimpleLLM(LLMProvider):

    async def generate(self, history, text: str) -> str:
        text_lower = text.lower()

        if "role name" in text_lower or "what is the role" in text_lower:
            return "The role name is AI Internship – Voice Agent Development."

        if text_lower.strip() in ["hi", "hello", "hey"]:
            return "Hello! Welcome to XYZ Company."

        if "i am ready" in text_lower:
            return "That's great! Please go ahead with your questions."

        if "role overview" in text_lower or "tell me about the role" in text_lower:
            return (
                "This AI Internship focuses on building and improving real-time voice agents. "
                "Interns will work on LLM integration, WebSocket communication, "
                "and optimizing conversational AI workflows."
            )

        if "experience" in text_lower or "skills" in text_lower:
            return (
                "We expect candidates to have basic Python knowledge, "
                "understanding of AI concepts, and interest in real-time AI systems."
            )

        if "company" in text_lower:
            return (
                "XYZ Company specializes in building scalable voice-based AI systems "
                "for real-time conversational applications."
            )

        if "technology" in text_lower or "tech stack" in text_lower:
            return (
                "The main technologies include Python, FastAPI, WebSockets, "
                "and Large Language Model integration."
            )

        if "interview process" in text_lower:
            return (
                "The interview process includes a technical discussion, "
                "project explanation, and evaluation of problem-solving skills."
            )

        return (
            "Nice question! This assistant is currently focused on the AI Internship overview. "
            "For more detailed information, please connect with the HR team. Thank you."
        )


llm = SimpleLLM()



# FRONTEND

@app.get("/")
async def home():
    return FileResponse("static/index.html")



# INTRO AUDIO

@app.get("/intro")
async def get_intro():
    return FileResponse("intro.wav", media_type="audio/wav")



# WEBSOCKET BACKEND

@app.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

    session = VoiceSession()

    msg = await ws.receive_text()
    if msg != "READY":
        return

    session.state = SessionState.LIVE
    await ws.send_text("SYSTEM: LIVE STARTED")

    while True:
        user_text = await ws.receive_text()
        response = await llm.generate(session.history, user_text)
        session.history.append(Turn(user_text, response))
        await ws.send_text(f"AI_TEXT: {response}")