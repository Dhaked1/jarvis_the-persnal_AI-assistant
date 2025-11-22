import json
import requests
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init('sapi5')
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def speak(audio):
    """Function to speak the given text."""
    engine.say(audio)
    engine.runAndWait()

def latestnews():
    apidict = {
        "business": "https://newsapi.org/v2/top-headlines?country=in&category=business&apiKey=4a899a3a2fe84293b40e62ba33970b46",
        "entertainment": "https://newsapi.org/v2/top-headlines?country=in&category=entertainment&apiKey=4a899a3a2fe84293b40e62ba33970b46",
        "health": "https://newsapi.org/v2/top-headlines?country=in&category=health&apiKey=4a899a3a2fe84293b40e62ba33970b46",
        "science": "https://newsapi.org/v2/top-headlines?country=in&category=science&apiKey=4a899a3a2fe84293b40e62ba33970b46",
        "sports": "https://newsapi.org/v2/top-headlines?country=in&category=sports&apiKey=4a899a3a2fe84293b40e62ba33970b46",
        "technology": "https://newsapi.org/v2/top-headlines?country=in&category=technology&apiKey=4a899a3a2fe84293b40e62ba33970b46"
    }

    speak("Which field news do you want: [business], [health], [entertainment], [science], [sports], [technology]?")
    field = input("Type the field of news that you want: ").lower()

    url = None
    for key, value in apidict.items():
        if key in field:
            url = value
            print(f"URL found: {url}")
            break

    if url is None:
        print("URL not found")
        speak("Sorry, I couldn't find the news category you mentioned.")
        return

    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise an error for bad responses
        news = response.json()

        if not news["articles"]:
            speak("No articles found.")
            print("No articles found.")
            return

        speak("Here is the first news")
        for article in news["articles"]:
            title = article["title"]
            print(title)
            speak(title)
            news_url = article["url"]
            print(f"For more info, visit: {news_url}")

            a = input("Press 1 to continue and press 2 to stop: ")
            if a == "2":
                break
    except requests.RequestException as e:
        print(f"An error occurred: {e}")
        speak("Sorry, an error occurred while fetching the news.")

    speak("That's all")

# Call the function
latestnews()
