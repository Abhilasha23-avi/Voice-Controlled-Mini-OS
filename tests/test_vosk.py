from vosk import Model, KaldiRecognizer
import sounddevice as sd
import json

model = Model("models/vosk")
rec = KaldiRecognizer(model, 16000)

sd.default.samplerate = 16000
sd.default.channels = 1

print("Speak now...")

audio = sd.rec(int(16000 * 5), dtype='int16')
sd.wait()

rec.AcceptWaveform(audio.tobytes())
print(rec.Result())
