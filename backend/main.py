import time
from fastapi import FastAPI
from agent.agent import process_user_request
from services.language_detection import detect_language
from fastapi import FastAPI, UploadFile, File
from services.voice_service import speech_to_text, text_to_speech

app = FastAPI()

@app.get("/")
def health_check():
    return {"status": "Voice AI Agent Running"}


@app.get("/chat")
def chat(user_input: str):

    start_time = time.time()
    language = detect_language(user_input)
    response = process_user_request(user_input, language)

    end_time = time.time()
    latency = (end_time - start_time) * 1000

    return {
        "detected_language": language,
        "response": response,
        "latency_ms": round(latency, 2)
        }


@app.post("/voice")
async def voice_agent(audio: UploadFile = File(...)):

    file_location = f"temp_{audio.filename}"

    with open(file_location, "wb") as f:
        f.write(await audio.read())

    text = speech_to_text(file_location)

    agent_response = process_user_input(text)

    audio_response = text_to_speech(agent_response["response"])

    return {
        "transcription": text,
        "response_text": agent_response["response"],
        "audio_file": audio_response
    }

@app.get("/campaign/reminders")
def run_campaign():
    from services.campaign_service import appointment_reminder

    reminders = appointment_reminder()

    return {"messages": reminders}