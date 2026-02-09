import sounddevice as sd
import numpy as np

RATE = 16000
DURATION = 5

print("Default input device:", sd.default.device)
print("Speak LOUDLY now...")

audio = sd.rec(
    int(DURATION * RATE),
    samplerate=RATE,
    channels=1,
    dtype='int16'
)
sd.wait()

volume = np.abs(audio).mean()
print("Average volume:", volume)
