"""يحوّل نص السكريبت لملف صوتي (TTS)"""
import json
from gtts import gTTS

def generate_audio():
    with open("output/script.json", encoding="utf-8") as f:
        data = json.load(f)

    tts = gTTS(text=data["script"], lang="ar")
    tts.save("output/audio.mp3")
    print("تم توليد الصوت")

if __name__ == "__main__":
    generate_audio()
