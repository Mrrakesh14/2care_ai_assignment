import openai
import tempfile

def speech_to_text(audio_bytes):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as f:
        f.write(audio_bytes)
        filename = f.name

    transcript = openai.audio.transcriptions.create(
        model="whisper-1",
        file=open(filename, "rb")
    )

    return transcript.text.lower()
