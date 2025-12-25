import pyttsx3 as pt
import datetime
import speech_recognition as sr
import smtplib
from my_secrets import senderemail, epwd
from email.message import EmailMessage
import pyautogui
import webbrowser as web
import time
import wikipedia as wp
import pywhatkit as pw
import requests
from newsapi import NewsApiClient
import clipboard
import os
import pyjokes 
import string
import random
import sys
import google.generativeai as genai
from my_secrets import gemini_api_key,master_password

import psutil
from newvoices import speak
from master import run_secret_command
from translate import translate_text
from cleaner import auto_cleaer2,auto_cleaner
import pygetwindow as gw
from email_list import load_email_list,read_email_list,delete_email_voice,add_email_voice,show_all_emails
from difflib import get_close_matches






def check_password():
    
   
    try:
        with open("password.txt", "r") as f:
            correct_password = f.read().strip()
    except FileNotFoundError:
        correct_password = "i am boss"  # Default password if file not found

    speak("Please say your password so I can verify your identity.")
    
    a=0

    while a <= 3:
        entered_password = takeCommandMic().lower()
        if "shutdown" in entered_password :
            speak("Shutting down")
            sys.exit()

        elif entered_password == correct_password.lower() or entered_password == master_password.lower():
            speak("Access granted. Welcome Boss.")
            return  

        else:
            if a < 3:
                speak("Wrong password. Please try again.")
            a += 1 

    speak("Access denied. Shutting down.")
    sys.exit()


def change_password():
    # Step 1: Load current password from file (or set it initially)
    try:
        with open("password.txt", "r") as f:
            current_password = f.read().strip()
    except FileNotFoundError:
        current_password = "i am boss"  # Default password if file doesn't exist

    # Step 2: Ask user to confirm current password
    speak("Please say your current password.")
    entered = takeCommandMic().lower()

    if entered == current_password.lower() or entered == master_password.lower():
        speak("Access verified. Say your new password.")
        new_password = takeCommandMic().lower()

        speak("Please say your new password again to confirm.")
        confirm_password = takeCommandMic().lower()

        if new_password == confirm_password:
            
            speak("Do you want to set this as your new password? Say yes or no.")
            final_confirm = takeCommandMic().lower()

            if "yes" in final_confirm:
                with open("password.txt", "w") as f:
                    f.write(new_password)
                speak("Password has been changed successfully.")
            else:
                speak("Password change cancelled as per your choice.")
        else:
            speak("Passwords did not match. Password change cancelled.")
    else:
        speak("Incorrect current password. Access denied.")


def view_saved_password():
    speak("Say the master password to view saved password.")
    entered = takeCommandMic().lower()

    if entered == master_password.lower():
        try:
            with open("password.txt", "r") as f:
                saved = f.read().strip()
            speak(f"Your saved password is: {saved}")
        except FileNotFoundError:
            speak("No password file found.")
    else:
        speak("Incorrect master password. Access denied.")        




genai.configure(api_key=gemini_api_key)

def chat_with_gemini(prompt):
    try:
        model = genai.GenerativeModel(model_name="models/gemini-1.5-flash")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print("Gemini Error:", e)
        return "Sorry, I couldn't respond right now."

# def speak(audio):
    engine = pt.init()
    engine.setProperty('rate', 175)
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    """Speak the given audio string."""
    print(f"Speaking: {audio}")  # Debug: Log what is being spoken
    try:
        engine.say(audio)
        engine.runAndWait()
    except Exception as e:
        print(f"Speech error: {e}")

def getvoice(voice):
    engine = pt.init()
    """Set the voice based on the input."""
    voices = engine.getProperty('voices')
    if voice == 1:
        engine.setProperty('voice', voices[0].id)
        speak("Hello, this is Jarvis")
    elif voice == 2:
        engine.setProperty('voice', voices[1].id)
        speak("Hello, this is Friday")

def c_time():
    """Speak the current time."""
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    print(f"Time function called: {current_time}")  # Debug: Confirm time function is called
    speak(f"The current time is {current_time}")

def date():
    """Speak the current date."""
    year = datetime.datetime.now().year
    month = datetime.datetime.now().month
    day = datetime.datetime.now().day
    speak(f"The current date is {year}, {month}, {day}")

def greeting():
    """Greet based on the time of day."""
    hour = datetime.datetime.now().hour
    if 6 <= hour < 12:
        speak("Good morning sir")
    elif 12 <= hour < 18:
        speak("Good afternoon sir")
    else:
        speak("Good evening sir")

def wishing():
    """Welcome the user and provide time, date, and greeting."""
    speak("Welcome back sir")
    c_time()
    date()
    greeting()
    speak("Jarvis at your service, how may I help you sir")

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

def sendEmail(receiver, subject, content):
    """Send an email to the specified receiver."""
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(senderemail, epwd)
        email = EmailMessage()  # Instantiate EmailMessage
        email['From'] = senderemail
        email['To'] = receiver
        email['Subject'] = subject
        email.set_content(content)
        server.send_message(email)
        server.close()
        speak("Email has been sent successfully")
    except Exception as e:
        print(f"Email error: {e}")
        speak("Unable to send email. Please check the details and try again.")

def sendwhatsmsg(phone_no,message):
    Message= message
    web.open('https://web.whatsapp.com/send?phone='+phone_no+'&text='+message)
    time.sleep(10)
    pyautogui.press('enter')


def searchgoogle():
    speak("What do you want to search on google?")
    search=takeCommandMic()
    result=web.open("https://www.google.com/search?q="+search)
    speak(result)


def pause_video():
    found = False
    for window in gw.getAllTitles():
        if "YouTube" in window:
            try:
                win = gw.getWindowsWithTitle(window)[0]
                win.activate()
                time.sleep(1)  # wait for it to focus
                pyautogui.press('space')  # pause/play
                speak("YouTube video paused.")
                found = True
                break
            except:
                continue

    if not found:
        speak("YouTube tab not found. Please make sure it's open.")

def news():
    newsapi = NewsApiClient(api_key="Enter your News API key here") 

    speak("What topic should I search the news for?")
    title = takeCommandMic()

    if not title or title == "none":
        speak("Sorry, I didn't catch that. Try again later.")
        return

    # Normalize title
    title = title.lower().strip()

    try:
        data = newsapi.get_top_headlines(
            q=title,
            language='en',
            page_size=5
        )

        newsdata = data.get('articles', [])

        if not newsdata:
            speak(f"Sorry, I couldn't find news related to {title}.")
            return

        speak(f"Here are the top headlines about {title}:")
        for index, article in enumerate(newsdata, start=1):
            description = article.get('description', 'No description available')
            print(f"{index}. {description}")
            speak(f"{index}. {description}")

        speak("That's it for now. I'll update you later.")

    except Exception as e:
        print("Error:", e)
        speak("Something went wrong while fetching the news.")
    return


def text2speech():
    text= clipboard.paste()
    print(text)
    speak(text)



def screenshot():
    name_img=str(int(time.time()))+".jpg"
    name_img=f'D:\\py\\jarvis\\screenshot\\{name_img}'
    img = pyautogui.screenshot(name_img)
    img.show()


def passwordgen():
    s1=string.ascii_uppercase
    s2=string.ascii_lowercase
    s3=string.digits
    s4=string.punctuation

    passlen= 8
    s=[]
    s.extend(list(s1))
    s.extend(list(s2))
    s.extend(list(s3))
    s.extend( list(s4))
    random.shuffle(s)
    newpass=("".join(s[0:passlen]))
    print(newpass)
    speak("Your password is: " + newpass)


def flip():
    speak("okey sir, flipping a coin")
    coin=["heads","tails"]
    toss=random.choice(coin)
    speak("i flipped the coin and you got : " + toss)
    

def roll():
    speak("okey sir, rolling a dice for you")
    die=[1,2,3,4,5,6]
    roll=random.choice(die)
    speak("you got: " + str(roll))

def cpu():
    usage=str(psutil.cpu_percent())
    # speak(f"cpu usage: {usage}%")
    battery=psutil.sensors_battery()
    speak(f"cpu usage is {usage}% and battery is {battery.percent}%")




        
if __name__ == "__main__":
    # getvoice(2)  # Uncomment to set a specific voice
    # wishing()
    check_password()
    speak("  Jarvis at your service, how may I help you boss")
   
    while True:
        query = takeCommandMic().lower()
        print(f"Processing query: {query}")  # Debug: Log the query being processed
        
        if query == "none":
            continue
        elif any(word in query for word in ["hello","hey","hi"]):
            speak("Hello boss, how may I help you today")
        elif "name" in query:
            speak("My name is jarvis")
            
        elif "creator" in query:    
            speak("I was created by KUNDAN KUMAWAT")
        elif "time" in query.lower():  
            c_time()
        elif "date" in query.lower():
            date()
        elif "tell me about yourself" in query or "yourself" in query:
                speak("I dont have persmission to do this")  
        elif "send email" in query.lower():
            try:
                email_list = load_email_list()

                speak("To whom do you want to send the email?")
                name = takeCommandMic().lower().strip()

                matches = get_close_matches(name, email_list.keys(), n=1, cutoff=0.6)

                if matches:
                    matched_name = matches[0]
                    receiver = email_list[matched_name]
                    speak(f"Sending email to {matched_name}.")
                    
                    speak("What is the subject of the email?")
                    subject = takeCommandMic()

                    speak("What is the content of the email?")
                    content = takeCommandMic()

                    sendEmail(receiver, subject, content)
                else:
                    speak("Recipient not found in the email list.")
            except Exception as e:
                print(f"Email error: {e}")
                speak("An error occurred while sending the email.")


            
        elif 'message' in query or "whatsapp message" in query:
            
            try:
                user_name= {
                        'kundan':"9999999999",
                        'gunjan': "08888888888"
                       }
                speak("to whom you want to send the whatsapp message ")
                name=takeCommandMic()
                if name in user_name:
                    phone_no=user_name[name]  
                    speak("What is the  message?")
                    message=takeCommandMic()
                    sendwhatsmsg(phone_no,message)
                    speak("message  has been sent")
                else:
                    speak("Recipient not found")    
            except Exception as e:
                print(e)
                speak("enable to send message")
        elif "wikipedia" in query:
            query= query.replace("wikipedia","")
            result=wp.summary(query,sentences=2)
            print(result) 
            speak(result)  

        elif any (word in query.lower() for word in ["search on google","google"]):
            searchgoogle()


        elif "youtube" in query:
            speak("what do you want to search on youtube")
            search=takeCommandMic()
            pw.playonyt(search)
            speak("enjoy sir")

        elif "song" in query:
            speak("what do you want to listen")
            search=takeCommandMic()
            pw.playonyt(search)
            speak("enjoy sir")
    

        elif "weather"  in query: 
            time.sleep(1.8)
            speak("What is the city name for checking weather")
            city=takeCommandMic()
            if city=="":
                speak("city not found")
            else:    
                url= f"https://api.openweathermap.org/data/2.5/weather?q={city}&units=metric&appid={"Enter your weather API key here"}"
                res=requests.get(url)
                data=res.json()
                if data.get("cod") != 200:  # Check for error in API response
                    speak("Sorry, I couldn't find the weather for that city.")
                    print("Error:", data.get("message"))
                else:
                    weather = data['weather'][0]['main']
                    temp = data['main']['temp']
                    desp = data['weather'][0]['description']

                    print(weather)
                    speak(f"The weather in {city} is {weather}.")
                    print(temp)
                    speak(f"The temperature is {temp} degree Celsius.")
                    print(desp)
                    speak(f"Sky condition: {desp}")
                


        elif "news" in query:
            news() 

        elif "read" in query:
            text2speech() 

        elif "open code" in query:
            codepath='C:\\Users\\kunda\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe'
            os.startfile(codepath)

        elif "chrome" in query:
            codepath="C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" 
            os.startfile(codepath)

        elif "open" in query:
            os.system('explorer C:\\{}'.format (query.replace('open','')))

        elif 'joke' in query or 'jokes' in query:
         
           speak("Here's a joke for you: ")
           joke = pyjokes.get_joke()
           speak(joke)
        elif 'screenshot' in query:
            screenshot()

        elif "remember" in query:
            speak("What do you want me to remember?")
            data=takeCommandMic()
        
            speak("I have remembered that you want me to remember that is "+data)
            remember= open("data.txt","a")
            remember.write(data.strip()+"\n ")
            remember.close()
        
        elif "do you know anything" in query :
            try:
                with open("data.txt", "r") as remember:
                    memories = remember.readlines() 
                if memories:
                    speak("You asked me to remember the following:")
                    for i,memory in enumerate(memories):
                        clean_memory = memory.strip()
                        if clean_memory:  # avoid empty lines
                            speak(f"{i+1}: {clean_memory}")
                        
                else:
                    speak("I don't remember anything yet.")
            except FileNotFoundError:
                speak("I have no memories yet.")

        elif "forget everything" in query or "clear memory" in query:
            open("data.txt", "w").close()  # This clears the file
            speak("All your memories have been erased.")
        

        elif "generate" in query:
            passwordgen()
        elif "change password"in query:
            change_password()

        elif "show my password" in query:
            view_saved_password()



        elif "talk to me" in query or "chat with me" in query  or "talk"in query:
            speak("Sure! Let's chat. Ask me anything.")
            while True:
                user_input = takeCommandMic().lower()
                if "stop chat" in user_input or "exit" in user_input:
                    speak("Okay, ending chat.")
                    break
                elif "hello" in user_input or "hi" in user_input:
                    speak("Hello! How are you today?")
                elif "name" in user_input:
                    speak("my name is jarvis")
                elif "creator" in user_input:
                    speak("i was created by KUNDAN KUMAWAT")
                elif "tell me about your self" in user_input or "your self" in query:
                    speak("I dont have persmission to do this")           
                reply = chat_with_gemini(user_input)
                speak(reply)

        elif "flip" in query:
            flip()

        elif "dice"in query or "die" in query:
            roll() 

        elif "cpu" in query or "battery" in query:
            cpu()

        elif "master"  in query or "gost" in  query:
            run_secret_command()  

        elif "translate" in query:
            translate_text()

        elif "temp file" in query:
            auto_cleaner()

        elif "recycle" in query:
            auto_cleaer2()
        elif "pause" in query or "stop music" in query:
            pause_video()



        elif "add email" in query:
            
            add_email_voice()

        elif "delete email" in query:
            
            delete_email_voice()

        elif "show email" in query or "show emails" in query:
           
            show_all_emails()

        # elif"save email" in query:
                
            
        elif any(word in query.lower() for word in ["offline","shutdown","bye"]):
                speak("Going offline. Goodbye boss.")
                break