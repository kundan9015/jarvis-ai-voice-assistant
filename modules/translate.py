from googletrans import Translator
from newvoices import speak
from takecammand import takeCommandMic

def translate_text():
    translator = Translator()

    speak("What sentence do you want to translate?")
    text = takeCommandMic()

    speak("Which language do you want to translate into?")
    lang = takeCommandMic().lower()

    lang_dict = {
        "hindi": "hi",
        "english": "en",
        "spanish": "es",
        "french": "fr",
        "german": "de",
        "gujarati": "gu",
        "marathi": "mr",
        "punjabi": "pa",
        "tamil": "ta",
        "telugu": "te"
    }

    if lang in lang_dict:
        result = translator.translate(text, dest=lang_dict[lang])
        speak(f"The translation of '{text}' in {lang} is: {result.text}")
    else:
        speak("Sorry, I don't support that language yet.")
