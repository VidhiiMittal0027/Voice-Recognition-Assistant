import sounddevice as sd
import numpy as np
from scipy.io.wavfile import write
import speech_recognition as sr
import tempfile
import time
import os

def listen_from_microphone(duration=5, fs=44100):
    """
    Records audio from the microphone and returns recognized text using Google Speech Recognition.
    Handles low volume, silence, and errors gracefully.
    """
    print("🎙️ Listening... Speak now!")
    try:
        # Small delay to let mic settle (prevents clipping first words)
        time.sleep(0.3)

        # Record audio
        recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype='int16')
        sd.wait()
        print("✅ Recording finished.")

        # Normalize volume safely
        max_val = np.max(np.abs(recording))
        if max_val > 0:
            recording = np.int16(recording / max_val * 32767)

        # Save to temporary WAV
        with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as tmpfile:
            write(tmpfile.name, fs, recording)
            audio_file = tmpfile.name

        # Recognize speech
        r = sr.Recognizer()
        with sr.AudioFile(audio_file) as source:
            audio_data = r.record(source)

        try:
            text = r.recognize_google(audio_data)
            print(f"🗣️ You said: {text}")
            return text

        except sr.UnknownValueError:
            print("⚠️ Could not understand audio.")
            return ""
        except sr.RequestError as e:
            print(f"❌ Speech recognition error: {e}")
            return ""

        finally:
            # Clean up temp file
            if os.path.exists(audio_file):
                os.remove(audio_file)

    except Exception as e:
        print(f"❌ Audio processing error: {e}")
        return ""
