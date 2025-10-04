from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv
import google.generativeai as genai
import json

load_dotenv()

app = FastAPI(title="Voice Assistant API")

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Google Gemini API設定
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    messages: List[Message]

@app.get("/")
async def root():
    return {"message": "Voice Assistant API", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy"}

async def generate_stream(messages: List[dict]):
    """Google Gemini APIでストリーミング応答を生成"""
    try:
        # システムプロンプト
        system_prompt = """あなたは親切で丁寧な日本語の音声アシスタントです。

会話のガイドライン：
- 自然で親しみやすい話し方をする
- 簡潔で分かりやすく答える（音声で聞きやすいように）
- 長すぎる回答は避ける（2-3文程度が理想）
- ユーザーの質問に的確に答える
- 必要に応じて追加の質問を促す
- 日本語で丁寧に対応する"""
        
        # Gemini用に会話履歴を構築
        chat_history = []
        for msg in messages[:-1]:  # 最後のメッセージ以外
            role = "user" if msg["role"] == "user" else "model"
            chat_history.append({
                "role": role,
                "parts": [msg["content"]]
            })
        
        # モデル初期化
        model = genai.GenerativeModel(
            model_name="gemini-2.5-flash",
            system_instruction=system_prompt
        )
        
        # チャットセッション開始
        chat = model.start_chat(history=chat_history)
        
        # 最後のユーザーメッセージを取得
        last_message = messages[-1]["content"] if messages else ""
        
        # ストリーミング応答を生成
        response = chat.send_message(last_message, stream=True)
        
        for chunk in response:
            if chunk.text:
                yield f"data: {json.dumps({'content': chunk.text}, ensure_ascii=False)}\n\n"
        
        yield "data: [DONE]\n\n"
        
    except Exception as e:
        error_msg = f"エラーが発生しました: {str(e)}"
        yield f"data: {json.dumps({'error': error_msg}, ensure_ascii=False)}\n\n"

@app.post("/chat")
async def chat(request: ChatRequest):
    """チャットエンドポイント（ストリーミング対応）"""
    try:
        messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
        
        return StreamingResponse(
            generate_stream(messages),
            media_type="text/event-stream"
        )
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
