from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from groq import Groq
import uvicorn

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_methods=["*"],
    allow_headers=["*"],
)

client = Groq(api_key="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")

# --- MEMORY STORAGE ---
# This list will hold our conversation history
chat_history = [
    {"role": "system", "content": "You are a professional business assistant."}
]

@app.post("/chat")
async def chat(request: Request):
    global chat_history # Tell Python we want to use the list above
    
    data = await request.json()
    user_message = data.get("message")

    # 1. Add the new user message to the history
    chat_history.append({"role": "user", "content": user_message})

    # 2. Send the ENTIRE history to the AI
    completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=chat_history, # We send the whole list, not just one message
    )

    bot_reply = completion.choices[0].message.content

    # 3. Add the AI's reply to the history so it remembers what it said
    chat_history.append({"role": "assistant", "content": bot_reply})

    return {"reply": bot_reply}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)