from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from chatbot_logic import get_chat_response

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/chat")
async def chat(request: Request):
    data = await request.json()
    user_input = data.get("message", "")
    response = get_chat_response(user_input)
    return {"response": response}
