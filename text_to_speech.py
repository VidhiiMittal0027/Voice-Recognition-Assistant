import pyttsx3

def speak(text):
    """
    Converts text to speech using pyttsx3.
    Re-initializes engine each time to prevent voice lock.
    """
    if not text:
        return

    try:
        print(f"🗣️ Speaking: {text}")
        # Initialize engine for each call (prevents buffer lock issues)
        engine = pyttsx3.init()

        # Voice settings
        engine.setProperty('rate', 170)
        engine.setProperty('volume', 1.0)

        voices = engine.getProperty('voices')
        for voice in voices:
            if "female" in voice.name.lower():
                engine.setProperty('voice', voice.id)
                break

        # Speak text
        engine.say(text)
        engine.runAndWait()
        engine.stop()

        # Properly delete engine instance
        del engine

    except Exception as e:
        print(f"❌ Speech Error: {e}")


# ✅ Test independently
if __name__ == "__main__":
    speak("Hello! I am your voice assistant. How can I help you today?")
    speak("The current time is 10:45 AM.")
    speak("Today's date is October 28th, 2025.")
