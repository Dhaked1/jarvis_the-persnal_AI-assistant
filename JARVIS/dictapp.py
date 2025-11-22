import os
import pyautogui
import webbrowser
import pyttsx3
from time import sleep

# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    """Function to speak the given text."""
    engine.say(audio)
    engine.runAndWait()

dictapp = {"command prompt":"cmd", "paint":"paint", "word":"winword", "excel":"excel", "chrome":"chrome", "powerpoint":"powerpnt"}

def openappweb(query):
    speak("Launching application")
    if ".com" in query or ".co.in" in query or ".org" in query:
        query = query.replace("open", "")
        query = query.replace("jarvis", "")
        query = query.replace("launch", "")
        query = query.replace(" ", "")
        webbrowser.open(f"https://www.{query}")
    else:
        for app in dictapp.keys():
            if app in query:
                os.system(f"start {dictapp[app]}")

def closeappweb(query):
    speak("Closing application")
    tabs_to_close = {
        "one tab": 1, "1 tab": 1,
        "two tab": 2, "2 tab": 2,
        "three tab": 3, "3 tab": 3,
        "four tab": 4, "4 tab": 4,
        "five tab": 5, "5 tab": 5
    }
    num_tabs = tabs_to_close.get(query, 0)
    
    for _ in range(num_tabs):
        pyautogui.hotkey("ctrl", "w")# tab closing key ctrl+w
        sleep(0.5)
    if num_tabs:
        speak("Tabs closed")
    else:
        # If no specific tab instruction, attempt to close applications
        for app in dictapp.keys():
            if app in query:
                os.system(f"taskkill /f /im {dictapp[app]}.exe")
