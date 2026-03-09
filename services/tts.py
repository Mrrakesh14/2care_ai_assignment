from gtts import gTTS
import io

def text_to_speech(text, lang="en"):

    tts = gTTS(text=text, lang=lang)

    audio_fp = io.BytesIO()
    tts.write_to_fp(audio_fp)

    return audio_fp.getvalue()


