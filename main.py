import speech_recognition as sr
import webbrowser
import pyttsx3
# we import pocket_sphinix
import musicLibrary
import datetime

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()

def get_time():
    now = datetime.datetime.now()
    current_time = now.strftime("%I:%M %p")
    speak("The current time is " + current_time)

def get_day():
    now = datetime.datetime.now()
    current_day = now.strftime("%A")
    speak("The Current Day is" + current_day)


def get_date():
    now = datetime.datetime.now()
    cureent_date = now.strftime("%d %B %Y")
    speak("The Current date is " + cureent_date)


def calculate(a,b,operation):
    if operation == "+":
         result = a + b
    elif operation == "-":
         result = a - b
    elif operation == "x":
         result = a * b
    elif operation == "/":
        if b != 0:
            result = a / b
        else:
            speak("Can't divide by 0")
    elif operation == "modulus":
         result = a % b
    else:
         speak("invalid operation")
         return
    speak("The Answer is"+str(result))


def processCommand(c):
    c = c.lower()
    print("Processing:", c)
    if "google" in c:
         webbrowser.open("https://google.com")
    elif "facebook" in c:
         webbrowser.open("https://facebook.com")
    elif "youtube" in c:
         webbrowser.open("https://youtube.com")
    elif "chatgpt" in c or "chatgbt" in c or "chatgpd" in c:
         webbrowser.open("https://chatgpt.com")
    elif "claude" in c or "cloude" in c or "plot" in c:
         webbrowser.open("https://claude.com")
    elif "whatsapp" in c:
        webbrowser.open("https://whatsapp.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ",1)[1]
        link = musicLibrary.music[song]
        webbrowser.open(link)
    elif "time" in c.lower():
        get_time()
    elif "date" in c.lower():
        get_date()
    elif "day" in c.lower():
        get_day()
    elif "calculate" in c.lower():
        words = c.split()

        a = int(words[1])
        operation = words[2]
        b = int(words[3])

        calculate(a, b, operation)
    else:
        print("Command not recognized")
    

if __name__ == "__main__":
    speak("Initializing Jarvis....")

    r = sr.Recognizer()

    while True:
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=10)

            print("Recognizing...")
            word = r.recognize_google(audio)
            print(word)

            if "jarvis" in word.lower():
                speak("Yes Azan")

                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=10)

                command = r.recognize_google(audio)
                print("You said:", command)
                processCommand(command)


        except Exception as e:
            print("Error:{0}", format(e))