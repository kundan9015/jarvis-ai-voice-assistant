import os
import sys
from newvoices import speak # replace with actual import if needed
from takecammand import takeCommandMic # replace with actual import if needed
MASTER_KEY = "master"  # You can change this phrase

def verify_master_key():
    speak("Speak the master key to continue.")
    entered = takeCommandMic().lower()
    if MASTER_KEY in entered:
        speak("Access granted. Master mode activated.")
        return True
    else:
        speak("Access denied. You are not authorized.")
        return False

def run_secret_command():
    if verify_master_key():
        speak("What secret command would you like to run?")
        command = takeCommandMic().lower()

        if  "reset password" in command:
            speak("Say your new password.")
            new_pass = takeCommandMic().lower()
            with open("password.txt", "w") as f:
                f.write(new_pass)
            speak("Password has been successfully reset.")


        elif "show hidden files" in command:
            hidden_path = "D:\\Quick Share"
            if os.path.exists(hidden_path):
                speak("Opening hidden folder.")
                os.startfile(hidden_path)
            else:
                speak("Secret folder not found.")

        elif "shutdown everything" in command:
            speak("System shutdown initiated. Goodbye.")
            sys.exit()

        else:
            speak("Secret command not recognized.")
