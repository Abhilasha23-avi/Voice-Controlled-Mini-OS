"""
main.py
-------
Main control file for the Voice Controlled Mini OS.
Integrates: Speech-to-Text (STT), Parser, Executor, Text-to-Speech (TTS)
"""

import speech_recognition as sr
from parser import parse_command
from executor import execute_action
import pyttsx3
import time
from logger import log_command


def speak(text):
    """Convert text to speech"""
    engine = pyttsx3.init()
    engine.setProperty('rate', 170)
    engine.say(text)
    engine.runAndWait()


def listen_command():
    """Listen for a voice command and return recognized text"""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("\n🎤 YES Speak Something ")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, timeout=5, phrase_time_limit=7)

    print("🧠 Recognizing...")
    try:
        text = r.recognize_google(audio)
        print(f"🗣️ You said: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("❌ Could not understand the command.")
        speak("Sorry, I didn’t catch that.")
    except sr.RequestError:
        print("⚠️ Network issue while recognizing speech.")
        speak("Network issue, please check your internet.")
    return None


def main():
    speak("Hello Vibecoders! Your Voice Controlled Mini OS is ready.")
    print("🤖 Voice Controlled Mini OS Started! Say 'shutdown mini os' to exit.\n")

    while True:
        try:
            command_text = listen_command()
            if not command_text:
                continue

            # Parse the command
            parsed = parse_command(command_text)
            print("🔍 Parsed Command:", parsed)

            # Execute the command
            result = execute_action(parsed)
            print("⚙️ Result:", result)

            # Speak the result
            speak(result)

            #log the command
            log_command(command_text, parsed.get("action"), result)


            # Exit condition
            if parsed and parsed.get("action") == "shutdown":
                speak("Shutting down Mini OS. Goodbye!")
                print("\n🛑 Mini OS stopped.")
                break

            time.sleep(1)

        except KeyboardInterrupt:
            print("\n🛑 Stopped by user.")
            break
        except Exception as e:
            print("Error:", e)
            speak("Something went wrong.")
            continue


if __name__ == "__main__":
    main()
