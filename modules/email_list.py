import json
import os
from newvoices import speak
from takecammand import takeCommandMic
import re

EMAIL_FILE = os.path.join(os.getcwd(), "email_map.json")

def load_email_list():
    if not os.path.exists(EMAIL_FILE):
        return {}
    with open(EMAIL_FILE, "r") as f:
        return json.load(f)

def save_email_list(data):
    with open(EMAIL_FILE, "w") as f:
        json.dump(data, f, indent=2)




def add_email_voice():
    speak("Whom should I add?")
    name = takeCommandMic().lower().strip()

    speak(f"What is the email for {name}? Say it like 'abc at gmail dot com'.")
    raw_email = takeCommandMic().lower().strip()

    # Convert speech format to email
    email = raw_email.replace(" at ", "@").replace(" dot ", ".")
    email = email.replace(" underscore ", "_")  # optional
    email = re.sub(r"[^\w\.\@\-\_]+", "", email)  # clean extra symbols

    # Confirm email back to user
    speak(f"You said: {email}. Should I save it?")
    confirmation = takeCommandMic().lower()

    if "yes" not in confirmation:
        speak("Email not saved.")
        return

    # Save to file
    data = load_email_list()
    data[name] = email
    save_email_list(data)

    speak(f"{name} with email {email} added successfully.")

def delete_email_voice():
    data = load_email_list()

    if not data:
        speak("Your email list is empty.")
        return

    # Read and show all contacts
    speak("Here are your saved contacts:")
    for name in data:
        print(name)
        speak(name)
        

    speak("Whom do you want to delete? Say the name, or say 'delete all' to remove everything.")
    response = takeCommandMic().lower().strip()

    if "delete all" in response:
        speak("Are you sure you want to delete all saved emails? Say yes to confirm.")
        confirm = takeCommandMic().lower().strip()
        if "yes" in confirm:
            save_email_list({})
            speak("All contacts have been deleted.")
        else:
            speak("Deletion cancelled.")
        return

    # Match and delete individual
    if response in data:
        speak(f"Are you sure you want to delete {response}? Say yes to confirm.")
        confirm = takeCommandMic().lower().strip()
        if "yes" in confirm:
            del data[response]
            save_email_list(data)
            speak(f"{response} has been deleted.")
        else:
            speak("Deletion cancelled.")
    else:
        speak("This contact was not found in your list.")

def read_email_list():
    data = load_email_list()
    if not data:
        speak("No email contacts found.")
    else:
        for name, email in data.items():
            speak(f"{name} : {email}")

def show_all_emails():
    data = load_email_list()
    if not data:
        print(" Your email list is empty.")
    else:
        print("\n📧 Saved Email List:")
        for name, email in data.items():
            print(f"👤 {name.title()} → {email}")
