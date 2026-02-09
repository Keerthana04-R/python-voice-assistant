import sounddevice as sd
import numpy as np

DEVICE = 5       # Realtek Microphone (DirectSound)
RATE = 16000
DURATION = 5

print("Speak now...")

audio = sd.rec(
    int(DURATION * RATE),
    samplerate=RATE,
    channels=1,
    dtype='int16',
    device=DEVICE
)
sd.wait()

volume = np.abs(audio).mean()
print("Average volume:", volume)

if volume < 200:
    print("❌ Mic too quiet or not working")
else:
    print("✅ Mic is working correctly")
