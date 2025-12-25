from newvoices  import speak
import speech_recognition as sr
def takeCommandMic():
    """Listen for voice input and return the recognized command."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1.5
        r.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-IN").lower()  # Convert to lowercase
            print(f"You said: {query}")
            return query
        except sr.WaitTimeoutError:
            print("No speech detected.")
            speak("No speech detected. Please try again.")
            return "none"
        except sr.UnknownValueError:
            print("Speech not understood.")
            speak("Sorry, I didn't understand. Please say that again.")
            return "none"
        except sr.RequestError as e:
            print(f"Request error: {e}")
            speak("Speech recognition service is unavailable. Please try again later.")
            return "none"
        except Exception as e:
            print(f"Unexpected error: {e}")
            speak("An error occurred. Please try again.")
            return "none"
