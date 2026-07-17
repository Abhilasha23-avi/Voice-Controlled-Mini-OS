"""
tts.py
------
Handles text-to-speech responses using pyttsx3.
Optimized for performance (engine reused).
"""

import pyttsx3

# Initialize engine globally for reuse
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

voices = engine.getProperty('voices')
if len(voices) > 1:
    engine.setProperty('voice', voices[1].id)  # Prefer female
else:
    engine.setProperty('voice', voices[0].id)

def speak(text):
    """Convert text to speech"""
    try:
        engine.say(text)
        engine.runAndWait()
    except Exception as e:
        print(f"[TTS Error] {e}")
