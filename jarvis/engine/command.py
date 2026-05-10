import speech_recognition as sr
import eel
import time
import os
import webbrowser
import wikipedia
from datetime import datetime
from engine.features import speak

# Website mappings
WEBSITES = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com",
    "instagram": "https://instagram.com",
    "facebook": "https://facebook.com",
    "twitter": "https://twitter.com",
    "x": "https://x.com",
    "linkedin": "https://linkedin.com",
    "whatsapp": "https://web.whatsapp.com",
    "chatgpt": "https://chatgpt.com",
    "reddit": "https://reddit.com",
    "amazon": "https://amazon.in",
    "flipkart": "https://flipkart.com",
    "netflix": "https://netflix.com",
    "spotify": "https://open.spotify.com",
    "gmail": "https://mail.google.com",
    "maps": "https://maps.google.com",
    "google maps": "https://maps.google.com",
    "drive": "https://drive.google.com",
    "google drive": "https://drive.google.com",
    "stackoverflow": "https://stackoverflow.com",
    "stack overflow": "https://stackoverflow.com",
    "pinterest": "https://pinterest.com",
    "telegram": "https://web.telegram.org",
    "snapchat": "https://web.snapchat.com",
    "quora": "https://quora.com",
    "medium": "https://medium.com",
}

# Linux app mappings
APPS = {
    "terminal": "gnome-terminal",
    "calculator": "gnome-calculator",
    "file manager": "nautilus",
    "files": "nautilus",
    "text editor": "gedit",
    "notepad": "gedit",
    "settings": "gnome-control-center",
    "firefox": "firefox",
    "chrome": "google-chrome",
    "chromium": "chromium-browser",
    "vs code": "code",
    "visual studio code": "code",
}


@eel.expose
def takecommand():
    """Listen for a voice command and return it as text."""
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        try:
            eel.DisplayMessage("Listening...")
        except Exception:
            pass
        r.pause_threshold = 1
        r.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            print("Timeout, no speech detected.")
            return "none"

    try:
        print("Recognizing...")
        try:
            eel.DisplayMessage("Recognizing...")
        except Exception:
            pass
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}")
        try:
            eel.DisplayMessage(query)
        except Exception:
            pass
        time.sleep(0.5)
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return "none"
    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        return "none"
    except Exception as e:
        print(f"Recognition error: {e}")
        return "none"

    return query.lower()


@eel.expose
def allCommands():
    """Process all voice commands like a smart assistant."""
    try:
        query = takecommand()
        print(f"Command: {query}")

        if query == "none":
            eel.ShowHood()
            return

        # --- EXIT / GOODBYE ---
        if any(word in query for word in ["goodbye", "bye bye", "exit", "quit", "stop listening", "shut down", "shutdown"]):
            speak("Goodbye! Have a great day.")
            eel.ShowHood()
            return

        # --- PLAY on YouTube ---
        elif "play" in query:
            song = query.replace("play", "").strip()
            if song:
                speak(f"Playing {song} on YouTube")
                webbrowser.open(f"https://www.youtube.com/results?search_query={song}")
            else:
                speak("What would you like me to play?")

        # --- OPEN commands ---
        elif "open" in query:
            opened = False

            # Check websites first (longest match first)
            for site_name in sorted(WEBSITES.keys(), key=len, reverse=True):
                if site_name in query:
                    speak(f"Opening {site_name.title()}")
                    webbrowser.open(WEBSITES[site_name])
                    opened = True
                    break

            # Check apps if no website matched
            if not opened:
                for app_name in sorted(APPS.keys(), key=len, reverse=True):
                    if app_name in query:
                        speak(f"Opening {app_name.title()}")
                        os.system(f"{APPS[app_name]} &")
                        opened = True
                        break

            # Generic fallback
            if not opened:
                target = query.replace("open", "").strip()
                if target:
                    speak(f"Opening {target}")
                    if "." in target:
                        webbrowser.open(f"https://{target}")
                    else:
                        # Try as website first, then as app
                        webbrowser.open(f"https://www.{target}.com")

        # --- SEARCH Wikipedia ---
        elif any(word in query for word in ["wikipedia", "who is", "what is", "tell me about", "define"]):
            search_query = query
            for remove_word in ["wikipedia", "search", "who is", "what is", "tell me about", "define", "on"]:
                search_query = search_query.replace(remove_word, "")
            search_query = search_query.strip()

            if search_query:
                speak(f"Searching for {search_query}")
                try:
                    results = wikipedia.summary(search_query, sentences=2)
                    speak(results)
                except wikipedia.exceptions.DisambiguationError:
                    speak("Too many results. Let me Google that for you.")
                    webbrowser.open(f"https://www.google.com/search?q={search_query}")
                except wikipedia.exceptions.PageError:
                    speak("Let me Google that for you.")
                    webbrowser.open(f"https://www.google.com/search?q={search_query}")
                except Exception:
                    speak("Let me search that on Google.")
                    webbrowser.open(f"https://www.google.com/search?q={search_query}")
            else:
                speak("What would you like me to search?")

        # --- GOOGLE SEARCH ---
        elif "search" in query or "google" in query:
            search_query = query
            for remove_word in ["search", "google", "for", "on google", "on"]:
                search_query = search_query.replace(remove_word, "")
            search_query = search_query.strip()

            if search_query:
                speak(f"Searching for {search_query}")
                webbrowser.open(f"https://www.google.com/search?q={search_query}")
            else:
                speak("What would you like me to search?")

        # --- TIME ---
        elif "time" in query:
            current_time = datetime.now().strftime("%I:%M %p")
            speak(f"The time is {current_time}")

        # --- DATE ---
        elif "date" in query or "today" in query:
            today = datetime.now().strftime("%A, %B %d, %Y")
            speak(f"Today is {today}")

        # --- WEATHER (opens Google weather) ---
        elif "weather" in query:
            speak("Showing weather information")
            webbrowser.open("https://www.google.com/search?q=weather+today")

        # --- NEWS ---
        elif "news" in query:
            speak("Opening latest news")
            webbrowser.open("https://news.google.com")

        # --- GREETING ---
        elif any(word in query for word in ["hello", "hi jarvis", "hey jarvis", "hi"]):
            hour = datetime.now().hour
            if hour < 12:
                speak("Good morning! How can I help you?")
            elif hour < 17:
                speak("Good afternoon! How can I help you?")
            else:
                speak("Good evening! How can I help you?")

        # --- HOW ARE YOU ---
        elif "how are you" in query:
            speak("I'm doing great! How can I help you today?")

        # --- YOUR NAME ---
        elif "your name" in query or "who are you" in query:
            speak("I am Jarvis, your personal virtual assistant.")

        # --- THANK YOU ---
        elif "thank" in query:
            speak("You're welcome! Happy to help.")

        # --- JOKES ---
        elif "joke" in query:
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "Why was the JavaScript developer sad? Because he didn't Node how to Express himself.",
                "There are only 10 types of people in the world. Those who understand binary and those who don't.",
            ]
            import random
            speak(random.choice(jokes))

        # --- VOLUME CONTROL ---
        elif "mute" in query or "volume" in query:
            if "mute" in query:
                speak("Muting audio")
                os.system("amixer set Master mute")
            elif "unmute" in query or "full" in query:
                speak("Unmuting audio")
                os.system("amixer set Master unmute")
            elif "up" in query:
                speak("Increasing volume")
                os.system("amixer set Master 10%+")
            elif "down" in query:
                speak("Decreasing volume")
                os.system("amixer set Master 10%-")

        # --- SCREENSHOT ---
        elif "screenshot" in query:
            speak("Taking a screenshot")
            os.system("gnome-screenshot &")

        # --- FALLBACK: Search Google for anything unknown ---
        else:
            speak(f"Let me search that for you")
            webbrowser.open(f"https://www.google.com/search?q={query}")

    except Exception as e:
        print(f"Error in allCommands: {e}")
        speak("Something went wrong. Please try again.")

    # Always return back to the UI state
    try:
        eel.ShowHood()
    except Exception:
        pass
