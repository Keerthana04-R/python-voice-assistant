import os
import json
import queue
import sounddevice as sd
import numpy as np
import pyttsx3
from vosk import Model, KaldiRecognizer
import webbrowser
import datetime

# ================= CONFIG =================
MODEL_PATH = "vosk-model-small-en-us-0.15"
SAMPLE_RATE = 16000
DEVICE_INDEX = 1          # ✅ Realtek Mic (working)
CHANNELS = 1
BLOCKSIZE = 8000
VOLUME_GAIN = 16.0        # 🔊 mic boost
SILENCE_THRESHOLD = 300   # 🛑 ignore noise
# =========================================

if not os.path.exists(MODEL_PATH):
    print("❌ Vosk model not found")
    exit(1)

# ---------------- TTS ----------------
engine = pyttsx3.init()
engine.setProperty("rate", 160)

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# ---------------- VOSK ----------------
model = Model(MODEL_PATH)
recognizer = KaldiRecognizer(model, SAMPLE_RATE)

audio_queue = queue.Queue()

# ---------------- AUDIO CALLBACK ----------------
def audio_callback(indata, frames, time, status):
    if status:
        print(status)

    # Raw bytes → numpy int16
    audio = np.frombuffer(indata, dtype=np.int16)

    # Boost volume
    audio = audio * VOLUME_GAIN
    audio = np.clip(audio, -32768, 32767).astype(np.int16)

    # Ignore silence
    if np.abs(audio).mean() > SILENCE_THRESHOLD:
        audio_queue.put(audio.tobytes())

# ---------------- LISTEN ----------------
def listen_command():
    recognizer.Reset()
    print("🎤 Listening...")

    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "").strip()
            if text:
                print("You said:", text)
                return text.lower()

# ---------------- MAIN ----------------
def run_assistant():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good morning")
    elif hour < 18:
        speak("Good afternoon")
    else:
        speak("Good evening")

    speak("I am your voice assistant. Please speak clearly.")

    with sd.RawInputStream(
        samplerate=SAMPLE_RATE,
        blocksize=BLOCKSIZE,
        device=DEVICE_INDEX,
        dtype="int16",
        channels=CHANNELS,
        callback=audio_callback
    ):
        while True:
            command = listen_command()

            if "open google" in command:
                speak("Opening Google")
                webbrowser.open("https://www.google.com")

            elif "time" in command:
                now = datetime.datetime.now().strftime("%I:%M %p")
                speak(f"The time is {now}")

            elif "date" in command:
                today = datetime.datetime.now().strftime("%d %B %Y")
                speak(f"Today's date is {today}")

            elif "exit" in command or "stop" in command:
                speak("Goodbye")
                break

            else:
                speak("Sorry, I did not understand that command")

# ---------------- RUN ----------------
if __name__ == "__main__":
    print("🎙 Using mic device index:", DEVICE_INDEX)
    print("🎧 Sample rate:", SAMPLE_RATE)
    run_assistant()
