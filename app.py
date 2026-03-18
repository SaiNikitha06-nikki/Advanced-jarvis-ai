import pyttsx3
import speech_recognition as sr
import webbrowser
import pyjokes
import datetime
import os
import time
import random
import winsound
from PIL import Image
import sys
import threading
import pywhatkit as kit  # Import pywhatkit for playing songs
import requests  # Import the requests module for API calls

# Initialize the speech engine
engine = pyttsx3.init()

# Set voices: male voice for general use, female voice for stories
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Male voice by default

def speak(text, female_voice=False):
    if female_voice:
        engine.setProperty('voice', voices[1].id)  # Female voice
    else:
        engine.setProperty('voice', voices[0].id)  # Male voice
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    
    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio)
        print(f"User said: {query}")
    except sr.UnknownValueError:
        speak("Sorry, I did not catch that.")
        return ""
    except sr.RequestError:
        speak("Sorry, the service is down.")
        return ""
    
    return query.lower()

def wish_user():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning!")
    elif hour < 18:
        speak("Good Afternoon!")
    else:
        speak("Good Evening!")
    
    speak("How can I assist you today?")

def tell_time():
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    speak(f"The current time is {current_time}")

def tell_jokes():
    jokes = [
        "Why don't skeletons fight each other? They don't have the guts.",
        "I told my wife she was drawing her eyebrows too high. She looked surprised.",
        "Why don’t scientists trust atoms? Because they make up everything.",
        "Why did the math book look sad? Because it had too many problems.",
        "I asked my dog what's two minus two. He said nothing.",
        "Why can't your nose be 12 inches long? Because then it would be a foot.",
        "What did one plate say to the other? Lunch is on me.",
        "I used to be a baker, but I couldn't make enough dough.",
        "I tried to catch some fog yesterday. I mist.",
        "I’m reading a book on anti-gravity. It’s impossible to put down."
    ]
    random_jokes = random.sample(jokes, 2)
    for joke in random_jokes:
        speak(joke)
def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def tell_story():
    speak("Would you like to hear a long story or a short story?")
    story_type = listen()

    if 'long' in story_type:
        long_stories = [
            """Once upon a time, in a small village, there was a young girl who wanted to explore the world.
            She found a magical compass that led her to great adventures. She traveled across many lands
            and encountered countless challenges, but the compass always guided her, showing her the way.
            One day, she came across a majestic mountain, where an old man told her that the compass
            was the key to finding a hidden treasure. After many trials, the girl succeeded in finding the treasure,
            which turned out to be not gold, but wisdom and peace. She returned to her village, sharing her knowledge
            and helping others to live harmoniously. And thus, she became the wisest leader the village ever had.""",
            """Long ago, in a kingdom ruled by a wise king, there was a beautiful garden filled with flowers
            of every color. The king loved his garden so much that he spent hours tending to it every day. One day,
            a traveler came to the kingdom and asked the king for a single flower as a token of kindness. The king,
            without hesitation, plucked the rarest flower from his garden and gave it to the traveler. The traveler smiled
            and said, 'Your kindness will be rewarded.' Years passed, and a famine struck the kingdom. The people were
            desperate, but the traveler returned, bringing with him a magical seed. He planted it in the royal garden,
            and it grew into a tree that bore fruit that could feed the entire kingdom. The king realized the importance
            of kindness and generosity, and he ruled with wisdom and love from that day on.""",
            """In a land far away, there was a grand castle where a young prince lived. The prince was known for his bravery,
            but he had a deep sadness in his heart. One day, an old woman appeared before him and told him that to find
            happiness, he must embark on a journey to the enchanted forest and discover the truth about himself. The prince
            set off on the journey, facing many dangers and trials. Along the way, he met animals, magical creatures, and
            wise sages who guided him. Eventually, he reached the heart of the forest, where he learned that true happiness
            comes from within, and he returned to his castle a wiser and happier man, ruling with kindness and compassion.""",
            """A long time ago, in a small town, there was a man known for his wisdom. He was always sought after for advice,
            and many came to him with their troubles. One day, a young boy came to him and asked, 'What is the secret to a
            peaceful life?' The wise man smiled and replied, 'The secret is to accept the world as it is, to forgive others,
            and to live each day with gratitude.' The boy took this lesson to heart, and as he grew older, he became a
            man of peace, helping others in his community and teaching them the same wisdom. He became known as the Peacekeeper,
            and his town flourished with harmony and understanding.""",
            """Many centuries ago, in a distant kingdom, a great battle was fought between two powerful armies. The warriors
            fought fiercely, and the battle seemed endless. However, the king of one of the armies, who was known for his
            courage, realized that victory would not come through force alone. He called upon his advisors and, with their
            help, devised a plan of diplomacy and peace. He invited the leaders of the opposing army to a meeting, and they
            agreed to a truce. Through dialogue and understanding, the two armies formed an alliance, and the kingdom prospered
            in peace and unity for generations to come."""
        ]
        selected_story = random.choice(long_stories)
        speak(f"Here is your long story: {selected_story}", female_voice=True)

    elif 'short' in story_type:
        short_stories = [
            "Once there was a young girl who loved to dance. One day, she danced so beautifully that the birds flew down from the trees to watch. She smiled, knowing that her joy was shared with all around her.",
            "A wise old man sat by a river, watching the water flow. He said, 'Life is like this river; it flows endlessly, sometimes calm, sometimes rough. But it always moves forward.'",
            "In a forest, a tiny bird sang every morning without fail. One day, it flew to the highest tree and said, 'I sing to spread happiness, for it costs nothing to make the world a little brighter.'",
            "A young boy found an injured dog by the road. He took it home, cared for it, and as the dog healed, they became the best of friends, teaching the boy the value of kindness.",
            "A poor man once found a coin on the ground and decided to give it to the beggar sitting nearby. The beggar smiled and said, 'Thank you for your generosity; you have made my day.'"
        ]
        selected_story = random.choice(short_stories)
        speak(f"Here is your short story: {selected_story}", female_voice=True)
    else:
        speak("Sorry, I didn't quite understand. Please say long story or short story.")

def open_application(query):
    if 'youtube' in query:
        webbrowser.open("https://www.youtube.com")
        speak("YouTube is now open. I will stop listening for now.")
        return False
    elif 'whatsapp' in query:
        os.system("start whatsapp")
    elif 'notepad' in query:
        os.system("notepad")
    elif 'calculator' in query:
        os.system("calc")
    elif 'chrome' in query:
        os.system("start chrome")
    elif 'edge' in query:
        os.system("start msedge")
    elif 'gmail' in query:
        webbrowser.open("https://mail.google.com")
    elif 'google' in query:
        webbrowser.open("https://www.google.com")
        speak("Google is now open. I will stop listening for now.")
        return False
    elif 'camera' in query:
        os.system("start microsoft.windows.camera:") 
    elif 'powerpoint' in query:
        os.system("start powerpnt")
    elif 'paint' in query:
        os.system("mspaint")
    elif 'clock' in query:
        os.system("start msclock")
    else:
        speak("Sorry, I cannot open this application.")
    return True

def play_song_on_youtube(song_name):
    # Use pywhatkit to play the song directly on YouTube
    speak(f"Playing {song_name} on YouTube.")
    kit.playonyt(song_name)

def get_top_news():
    api_key = 'ab0909836e374193bb423f428f4c5eeb'  # Replace with your NewsAPI key
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"
    response = requests.get(url)
    news_data = response.json()

    if news_data["status"] == "ok":
        articles = news_data["articles"][:3]  # Get the top 3 news articles
        news = "Here are the top 3 headlines today:"
        for i, article in enumerate(articles, 1):
            news += f"\n{i}. {article['title']}\n{article['description']}"
        speak(news)
    else:
        speak("Sorry, I couldn't fetch the news at the moment.")

def get_weather(city_name):
    api_key = 'f1c1d36005d9c522867de690f5d9d109'  # Replace with your OpenWeather API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric"
    response = requests.get(url)
    weather_data = response.json()

    if weather_data["cod"] == 200:
        main = weather_data["main"]
        weather_desc = weather_data["weather"][0]["description"]
        temperature = main["temp"]
        humidity = main["humidity"]
        speak(f"The weather in {city_name} is {weather_desc} with a temperature of {temperature}°C and humidity of {humidity}%.")
    else:
        speak("Sorry, I couldn't fetch the weather information.")

def schedule_meeting():
    speak("Please provide the date, month, and time for the meeting. For example, 12 December 14:30.")
    
    meeting_details = input("Enter the date, month, and time for the meeting: ")

    try:
        meeting_datetime = datetime.datetime.strptime(meeting_details, "%d %B %H:%M")
        current_year = datetime.datetime.now().year
        meeting_datetime = meeting_datetime.replace(year=current_year)

        speak(f"Your meeting is scheduled for {meeting_datetime.strftime('%d %B %H:%M')}. I will remind you when it's time.")
        
        threading.Thread(target=remind_meeting, args=(meeting_datetime,)).start()

    except ValueError:
        speak("Sorry, I could not understand the date, month, or time format. Please try again.")

def remind_meeting(meeting_datetime):
    while datetime.datetime.now() < meeting_datetime:
        time.sleep(10)

    # Buzzer for 3 seconds before reminding
    winsound.Beep(1000, 3000)

    speak(f"Your meeting is scheduled for {meeting_datetime.strftime('%d %B %H:%M')}")
    winsound.Beep(1000, 3000)

    # Start listening after the meeting reminder
    threading.Thread(target=resume_listening).start()

def resume_listening():
    speak("Now I will resume listening for your next command.")

def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")

def show_ironman_image():
    try:
        img = Image.open("C:\\Users\\Likhitha M\\Downloads\\ironman1.jpeg")
        img.show()
    except Exception as e:
        speak("Sorry, I couldn't load the image.")
        print(e)

def tell_recipe(recipe_name):
    recipes = {
        "lemon rice": """To make lemon rice:
1. Cook some rice and set it aside.
2. In a pan, heat some oil, add mustard seeds, and let them splutter.
3. Add chopped green chilies, curry leaves, and a pinch of turmeric.
4. Add the cooked rice to the pan and mix gently.
5. Squeeze fresh lemon juice, add salt to taste, and garnish with roasted peanuts.
6. Serve hot and enjoy!""",

        # More recipes...
    }
    
    recipe = recipes.get(recipe_name.lower())
    if recipe:
        speak(f"Here is how you can make {recipe_name}: {recipe}")
    else:
        speak("Sorry, I don't have the recipe for that dish.")

def tell_tasks():
    tasks = """
    I can perform the following tasks:
    1. Tell you the time.
    2. Tell you jokes.
    3. Tell you a short or long story.
    4. Open applications such as YouTube, WhatsApp, Notepad, Calculator, Chrome, etc.
    5. Play a song on YouTube.
    6. Search Google for a query.
    7. Get the top 3 news headlines.
    8. Get weather information for a city.
    9. Schedule a meeting and remind you.
    10. Provide recipes.
    """
    speak(tasks)

def main():
    password = input("Enter the password to access Jarvis AI: ")
    if password != "life":
        # Buzzer sound for 3 seconds
        winsound.Beep(1000, 3000)
        speak("Incorrect password! Exiting...")
        return

    show_ironman_image()
    wish_user()
    speak("I am your assistant Jarvis")

    while True:
        query = listen()

        if "exit" in query or "quit" in query:
            speak("Goodbye!")
            break
        elif "time" in query:
            tell_time()
        elif "joke" in query:
            tell_jokes()
        elif "search" in query:
            speak("What would you like to search for?")
            search_query = listen()  # Get the query from the user
            search_google(search_query)

        elif "story" in query:
            tell_story()
        elif "open" in query:
            should_listen = open_application(query)
            if not should_listen:
                input("Press Enter to resume listening after closing YouTube or Google...")  # User presses Enter to resume listening after closing YouTube/Google
        elif "play" in query and "song" in query:
            song_name = input("Enter the song name: ")  # User will input song name
            play_song_on_youtube(song_name)
        elif "news" in query:
            get_top_news()
        elif "weather" in query:
            speak("Which city do you want the weather for?")
            city = listen()
            get_weather(city)
        elif "schedule" in query:
            schedule_meeting()
        elif "recipe" in query:
            speak("Which recipe would you like to know?")
            recipe_name = listen()
            tell_recipe(recipe_name)
        elif "tasks" in query:
            tell_tasks()
        else:
            speak("Sorry, I didn't understand that command. Please try again.")

        # Option to resume listening after performing the task
        input("Press Enter to resume listening...")

if __name__ == "__main__":
    main()