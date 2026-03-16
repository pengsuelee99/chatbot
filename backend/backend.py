import os
from openai import OpenAI
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import uvicorn

# 1. Load API Key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

class ChatRequest(BaseModel):
    message: str

@app.post("/chat")
async def chat_with_openai(request: ChatRequest):
    try:
        # ສົ່ງຫາ OpenAI (ໃຊ້ Model gpt-4o ຫຼື gpt-3.5-turbo)
        response = client.chat.completions.create(
            model="gpt-4o", # ຫຼືໃຊ້ "gpt-3.5-turbo"
            messages=[
                {"role": "user", "content": request.message}
            ]
        )
        
        bot_reply = response.choices[0].message.content
        return {"reply": bot_reply}

    except Exception as e:
        print(f"❌ OpenAI Error: {str(e)}")
        return {"reply": f"ເກີດຂໍ້ຜິດພາດຈາກ OpenAI: {str(e)}"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)