import requests
import pyttsx3 
import speech_recognition as sr
# import wikipedia
import datetime 
# import webbrowser
# import random
# import os
# from bs4 import BeautifulSoup
# import pyautogui


# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    """Function to speak the given text."""
    engine.say(audio)
    engine.runAndWait()

def wishme():
    """Function to greet the user based on the time of day."""
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good Morning!")
    elif 12 <= hour < 17:
        speak("Good Afternoon!")    
    else:
        speak("Good Evening!")
    speak("I am Jarvis, ma'am. Please tell me how I may help you.") 
   


def takecommand():
    """Function to take command from the user and return the recognized text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        r.energy_threshold = 300
        audio = r.listen(source,0,4)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except sr.UnknownValueError:
        print("Sorry, I did not understand that.")
        return "None"
    except sr.RequestError:
        print("Sorry, there was an error with the speech recognition service.")
        return "None"
    return query
    
def alarm(query):
    timehere = open("alarmtext.txt","a")
    timehere.write(query)
    timehere.close()
    os.startfile("alarm.py")


if __name__ == "__main__":
    wishme()
    while True:
    #if 1:    
        query = takecommand().lower()
        #logic for executing tasks based on query
        if 'wikipedia' in query:
            speak("Searching wikipedia....")
            query = query.replace('wikipedia', "")
            results = wikipedia.summary(query,sentences=2)
            speak("According to wikipedia")
            print(results)
            speak(results)
        elif 'open youtube' in query:
            webbrowser.open('youtube.com')
        elif 'open google' in query:
            webbrowser.open('google.com')
        elif 'open stackoverflow' in query:
            webbrowser.open('stackoverflow.com')    
        elif 'music'  in query:
            music_dir = "C:\\Users\\HP\\Music\\songs"    
            songs = os.listdir(music_dir)
            s = random.randint(0,15)
            print(songs)
            os.startfile(os.path.join(music_dir,songs[s]))
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(strTime)
            speak(strTime)
        elif 'open code' in query:
            codepath = "a\\Local\\Programs\\Microsoft VS Code\\Code.exe"  
            os.startfile(codepath)
        elif 'temperature' in query:
            search ="temperature in bhilai"
            url =f"https://www.google.com/search?q={search}"
            r = requests.get(url)    
            data = BeautifulSoup(r.text,"html.parser")
            temp = data.find("div", class_ = "BNeawe").text
            speak(f"current{search} is {temp}")
        elif 'weather' in query:
            search ="temperature in bhilai"
            url =f"https://www.google.com/search?q={search}"
            r = requests.get(url)    
            data = BeautifulSoup(r.text,"html.parser")
            temp = data.find("div", class_ = "BNeawe").text
            speak(f"current{search} is {temp}")
        elif "open" in query:
                  from dictapp import openappweb
                  openappweb(query)
        elif "close" in query:
            from dictapp import closeappweb
            closeappweb(query)
        elif "alarm" in query:
            print("input time example: 10 and 10 and 10")
            speak("set the time")
            a = input("please tell the time:")
            alarm(a)
            speak("Going to sleep,maam")
            exit()              
        # fully automate youtube
        elif 'pause' in query:
            pyautogui.press("k") #k is a pause key and play key
            speak("video paused")
        elif "mute" in query:
            pyautogui.press("m")
            speak("video muted")
        elif 'play' in query:
            pyautogui.press("k")
            speak("video played")
        elif 'volume up' in query:
            from keyboard import volumeup
            speak("Turning volume up, maam")
            volumeup()
        elif 'volume down' in query:
            from keyboard import volumedown
            speak("Turning volume down,maam")
            volumedown()
        elif "remember that" in query:
            rememberMessage = query.replace("remember that","")
            rememberMessage = query.replace("jarvis","")
            speak("you told me to remember that"+rememberMessage)
            remember = open("remember.txt","a")
            remember.write(rememberMessage)
            remember.close()
        elif "what do you remember" in query:
            remember = open("remember.txt","r")
            speak("you told me to remember that"+ remember.read())         
        #news function
        elif "news" in query:
             from newsRead import latestnews
             latestnews()
        
            
