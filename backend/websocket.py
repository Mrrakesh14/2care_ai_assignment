from fastapi import APIRouter, WebSocket
import time

from services.stt import speech_to_text
from services.tts import text_to_speech
from services.lang_detect import detect_language
from agent.llm_agent import run_agent

router = APIRouter()

@router.websocket("/ws")
async def websocket_endpoint(ws: WebSocket):
    await ws.accept()

    while True:
        audio_bytes = await ws.receive_bytes()

        start_time = time.time()

        text = speech_to_text(audio_bytes)
        lang = detect_language(text)

        response_text = await run_agent(text, lang)

        audio_response = text_to_speech(response_text, lang)

        latency = time.time() - start_time
        print("Latency:", latency)

        await ws.send_bytes(audio_response)

