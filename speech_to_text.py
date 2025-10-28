from utils.audio_processing import listen_from_microphone

def listen():
    """
    Wrapper function to call audio processing and return recognized text.
    Skips unrecognized or empty results.
    """
    query = listen_from_microphone()

    if not query or "could not understand" in query.lower() or "speech recognition error" in query.lower():
        return ""  # return empty so commands.py ignores it

    return query.strip()


# Optional: test this file independently
if __name__ == "__main__":
    text = listen()
    if text:
        print(f"Recognized text: {text}")
    else:
        print("No valid speech detected.")
