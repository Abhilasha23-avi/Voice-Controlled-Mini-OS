import speech_recognition as sr

def recognize_speech():
    r = sr.Recognizer()
    try:
        with sr.Microphone(device_index=0) as source:   # change index if needed
            print("🎙️ Speak now...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=10, phrase_time_limit=8)
        text = r.recognize_google(audio)
        return text.lower()
    except sr.WaitTimeoutError:
        print("⚠️ No speech detected. Stopping listener.")
        return ""           # stops loop if nothing said
    except Exception as e:
        print("⚠️ Error:", e)
        return ""

