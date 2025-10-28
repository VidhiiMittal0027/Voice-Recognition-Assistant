import webbrowser
import wikipedia
from text_to_speech import speak
from utils.helper_functions import get_current_time, get_current_date, clean_query


def execute_command(query):
    """
    Executes a command based on the user query.
    Returns 'exit' if the user wants to quit.
    """
    if not query:
        speak("I didn't catch that. Please say something.")
        return

    # Normalize the query for matching
    query = query.lower().strip().replace("'", "").replace("?", "")

    # ---------- TIME ----------
    if any(word in query for word in ["time", "current time", "what time", "tell me the time"]):
        current_time = get_current_time()
        speak(f"The current time is {current_time}")

    # ---------- DATE ----------
    elif any(word in query for word in ["date", "today", "day", "what's today's date", "tell me the date"]):
        today = get_current_date()
        speak(f"Today's date is {today}")

    # ---------- OPEN GOOGLE ----------
    elif "open google" in query:
        speak("Opening Google.")
        webbrowser.open("https://www.google.com")

    # ---------- OPEN YOUTUBE ----------
    elif "open youtube" in query:
        speak("Opening YouTube.")
        webbrowser.open("https://www.youtube.com")

    # ---------- WIKIPEDIA / SEARCH / WHO IS ----------
    elif any(word in query for word in ["wikipedia", "who is", "what is", "search"]):
        speak("Searching Wikipedia...")
        topic = clean_query(query)

        # Handle generic "who is" / "what is" / "search" phrases
        if not topic:
            topic = (query.replace("who is", "")
                          .replace("what is", "")
                          .replace("search", "")
                          .replace("wikipedia", "")
                          .strip())

        if not topic:
            speak("Please tell me what you want to search on Wikipedia.")
        else:
            try:
                result = wikipedia.summary(topic, sentences=2)
                speak("According to Wikipedia")
                print(f"\n📘 Wikipedia Summary for '{topic}':\n{result}\n")
                speak(result)
            except wikipedia.exceptions.DisambiguationError as e:
                speak(f"That topic is ambiguous. Here are some related options: {', '.join(e.options[:3])}")
            except wikipedia.exceptions.PageError:
                speak("Sorry, I could not find any page matching that topic.")
            except Exception as e:
                speak("An error occurred while searching Wikipedia.")
                print(f"Wikipedia Error: {e}")

    # ---------- EXIT ----------
    elif any(word in query for word in ["exit", "quit", "stop", "close"]):
        speak("Goodbye! Have a nice day.")
        return "exit"

    # ---------- UNKNOWN COMMAND ----------
    else:
        speak("Sorry, I did not understand the command. Please try again.")
