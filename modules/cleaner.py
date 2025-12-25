import os
import shutil
import tempfile
import ctypes
from send2trash import send2trash
from takecammand import takeCommandMic
from newvoices import speak

def clean_temp_files():
    temp = tempfile.gettempdir()
    files = os.listdir(temp)
    deleted = 0
    for file in files:
        try:
            path = os.path.join(temp, file)
            if os.path.isfile(path) or os.path.islink(path):
                os.unlink(path)
                deleted += 1
            elif os.path.isdir(path):
                shutil.rmtree(path)
                deleted += 1
        except Exception as e:
            pass
    speak(f"Temporary files cleaned: {deleted} items removed.")

def clean_recycle_bin():
    try:
        result = ctypes.windll.shell32.SHEmptyRecycleBinW(None, None, 0x00000001)
        if result == 0:
            speak("Recycle Bin has been emptied.")
        else:
            speak("Recycle Bin is already empty.")
    except:
        speak("Failed to empty Recycle Bin.")


def auto_cleaner():
    speak("Starting system cleaning temp files. Please wait.")
    clean_temp_files()
    
    
    speak("System cleanup complete. You're all set, Boss.")

def auto_cleaer2():
    speak("starting system cleaning recycle bin")
    clean_recycle_bin()
    speak("System cleanup complete. you're all set, Boss")   
