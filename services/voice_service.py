from faster_whisper import WhisperModel
from gtts import gTTS
import uuid

model = WhisperModel("base")

def speech_to_text(audio_path):
    segments, _ = model.transcribe(audio_path)

    text = ""
    for segment in segments:
        text += segment.text

    return text.strip()


def text_to_speech(text, lang="en"):
    file_name = f"response_{uuid.uuid4()}.mp3"

    tts = gTTS(text=text, lang=lang)
    tts.save(file_name)

    return file_name