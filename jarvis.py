"""
Jarvis Voice-Activated Virtual Assistant
=========================================
A voice assistant that responds to the wake word "Jarvis" and performs tasks like:
- Web browsing (ANY website)
- Playing ANY music via YouTube search
- Fetching and reading news headlines
- Answering questions using OpenAI GPT-4o

Author: Azim
Built exclusively for Azim
"""

import os
import subprocess
import speech_recognition as sr
import webbrowser
import pyttsx3
import requests
import urllib.parse
from openai import OpenAI
from gtts import gTTS
import pygame
from dotenv import load_dotenv

# Import personality and memory system
import personality

# Import system controls
import system_controls

# Load environment variables
load_dotenv()

# Load Jarvis's memory
jarvis_memory = personality.load_memory()

# Initialize the speech recognizer
recognizer = sr.Recognizer()

# Initialize pyttsx3 engine for offline TTS
engine = pyttsx3.init()

# Initialize pygame mixer for gTTS playback
pygame.mixer.init()

# OpenAI client initialization
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# NewsAPI key
NEWS_API_KEY = os.getenv("NEWSAPI_KEY")


def speak_pyttsx3(text):
    """
    Speak text using pyttsx3 (offline text-to-speech).
    Good for quick responses and works without internet.
    """
    engine.say(text)
    engine.runAndWait()


def speak_gtts(text):
    """
    Speak text using Google Text-to-Speech (gTTS).
    Provides more natural-sounding speech but requires internet.
    """
    try:
        # Create temporary audio file
        tts = gTTS(text=text, lang='en')
        tts.save("temp_audio.mp3")
        
        # Play the audio
        pygame.mixer.music.load("temp_audio.mp3")
        pygame.mixer.music.play()
        
        # Wait for playback to finish
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        
        # Clean up
        pygame.mixer.music.unload()
        os.remove("temp_audio.mp3")
    except Exception as e:
        print(f"gTTS error: {e}")
        # Fallback to pyttsx3
        speak_pyttsx3(text)


def speak(text, use_gtts=False):
    """
    Main speak function - wrapper for text-to-speech.
    Set use_gtts=True for more natural speech (requires internet).
    """
    print(f"Jarvis: {text}")
    if use_gtts:
        speak_gtts(text)
    else:
        speak_pyttsx3(text)


def listen():
    """
    Listen for voice input and return recognized text.
    """
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            print("Recognizing...")
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text.lower()
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            print("Could not understand audio")
            return None
        except sr.RequestError as e:
            print(f"Speech recognition error: {e}")
            return None


def open_website(site_name):
    """
    Open ANY website - either by known name or by constructing URL.
    """
    # Common websites with their URLs
    common_sites = {
        "google": "https://www.google.com",
        "youtube": "https://www.youtube.com",
        "facebook": "https://www.facebook.com",
        "linkedin": "https://www.linkedin.com",
        "twitter": "https://www.twitter.com",
        "x": "https://www.x.com",
        "github": "https://www.github.com",
        "instagram": "https://www.instagram.com",
        "reddit": "https://www.reddit.com",
        "amazon": "https://www.amazon.com",
        "netflix": "https://www.netflix.com",
        "spotify": "https://www.spotify.com",
        "whatsapp": "https://web.whatsapp.com",
        "gmail": "https://mail.google.com",
        "chatgpt": "https://chat.openai.com",
        "stackoverflow": "https://stackoverflow.com",
        "wikipedia": "https://www.wikipedia.org",
    }
    
    site_lower = site_name.lower().strip()
    
    # Check if it's a known site
    if site_lower in common_sites:
        url = common_sites[site_lower]
        speak(f"Opening {site_name} sir")
        webbrowser.open(url)
        return True
    
    # If it looks like a full URL
    if site_lower.startswith("http://") or site_lower.startswith("https://"):
        speak(f"Opening the website sir")
        webbrowser.open(site_lower)
        return True
    
    # Try to construct a URL (add www. and .com if needed)
    if "." in site_lower:
        # User said something like "github.io" or "example.org"
        url = f"https://{site_lower}"
    else:
        # Construct URL from site name
        url = f"https://www.{site_lower}.com"
    
    speak(f"Opening {site_name} sir")
    webbrowser.open(url)
    return True


def play_music(song_name):
    """
    Play ANY song by searching in the Spotify desktop app.
    """
    if not song_name:
        speak("Please tell me which song to play sir.")
        return False
    
    # Use Spotify URI protocol to open desktop app directly
    query = urllib.parse.quote(song_name)
    spotify_uri = f"spotify:search:{query}"
    
    speak(f"Searching for {song_name} in Spotify sir")
    webbrowser.open(spotify_uri)
    return True


def open_app(app_name):
    """
    Open ANY application on Windows.
    """
    if not app_name:
        speak("Which application would you like me to open sir?")
        return False
    
    app_name_lower = app_name.lower().strip()
    
    # Common Windows apps and their executable names/commands
    common_apps = {
        # Microsoft Apps
        "notepad": "notepad",
        "calculator": "calc",
        "paint": "mspaint",
        "word": "start winword",
        "excel": "start excel",
        "powerpoint": "start powerpnt",
        "outlook": "start outlook",
        "teams": "start ms-teams:",
        "onenote": "start onenote:",
        
        # System Apps
        "file explorer": "explorer",
        "explorer": "explorer",
        "settings": "start ms-settings:",
        "control panel": "control",
        "task manager": "taskmgr",
        "command prompt": "cmd",
        "cmd": "cmd",
        "powershell": "powershell",
        "terminal": "wt",
        
        # Browsers
        "chrome": "start chrome",
        "google chrome": "start chrome",
        "firefox": "start firefox",
        "edge": "start msedge",
        "brave": "start brave",
        
        # Development
        "vs code": "code",
        "visual studio code": "code",
        "vscode": "code",
        "visual studio": "start devenv",
        
        # Media
        "spotify": "start spotify:",
        "vlc": "start vlc",
        
        # Communication
        "discord": "start discord:",
        "slack": "start slack:",
        "zoom": "start zoommtg:",
        "skype": "start skype:",
        "whatsapp": "start whatsapp:",
        "telegram": "start tg:",
        
        # Gaming
        "steam": "start steam:",
        
        # Utilities
        "snipping tool": "snippingtool",
        "sticky notes": "start ms-stickynotes:",
        "clock": "start ms-clock:",
        "alarm": "start ms-clock:",
        "photos": "start ms-photos:",
        "camera": "start microsoft.windows.camera:",
        "store": "start ms-windows-store:",
        "xbox": "start xbox:",
    }
    
    try:
        # Check if it's a known app
        if app_name_lower in common_apps:
            cmd = common_apps[app_name_lower]
            speak(f"Opening {app_name} sir")
            subprocess.Popen(cmd, shell=True)
            return True
        
        # Try to run the app directly by name
        speak(f"Trying to open {app_name} sir")
        subprocess.Popen(f"start {app_name_lower}", shell=True)
        return True
        
    except Exception as e:
        print(f"Error opening app: {e}")
        speak(f"Sorry sir, I couldn't open {app_name}")
        return False


def fetch_news():
    """
    Fetch and read the latest news headlines using NewsAPI.
    """
    if not NEWS_API_KEY or NEWS_API_KEY == "your_newsapi_key_here":
        speak("News API key is not configured sir. Please add your NewsAPI key to the .env file.")
        return
    
    try:
        url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"
        response = requests.get(url)
        data = response.json()
        
        if data.get("status") == "ok" and data.get("articles"):
            articles = data["articles"][:5]  # Get top 5 headlines
            speak("Here are the top news headlines sir:")
            
            for i, article in enumerate(articles, 1):
                title = article.get("title", "No title")
                speak(f"Headline {i}: {title}")
        else:
            speak("Sorry sir, I couldn't fetch the news right now.")
    except Exception as e:
        print(f"News fetch error: {e}")
        speak("Sorry sir, there was an error fetching the news.")


def ask_openai(query):
    """
    Send a query to OpenAI GPT-4o with personality and conversation history.
    Jarvis learns from interactions and adapts responses over time.
    """
    global jarvis_memory
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        speak("OpenAI API key is not configured sir. Please add your API key to the .env file.")
        return
    
    try:
        # Get personality context with learned preferences
        system_prompt = personality.get_personality_context(jarvis_memory)
        
        # Build messages with recent conversation history
        messages = [{"role": "system", "content": system_prompt}]
        
        # Add recent conversation context
        recent_history = personality.get_recent_context(jarvis_memory, limit=5)
        for entry in recent_history:
            messages.append({
                "role": entry["role"],
                "content": entry["content"]
            })
        
        # Add current query
        messages.append({"role": "user", "content": query})
        
        response = client.chat.completions.create(
            model="gpt-4o",  # Latest GPT-4o model
            messages=messages,
            max_tokens=300
        )
        
        answer = response.choices[0].message.content
        
        # Save to conversation history for learning
        personality.add_to_history(jarvis_memory, "user", query)
        personality.add_to_history(jarvis_memory, "assistant", answer)
        personality.update_stats(jarvis_memory, "ai_queries")
        
        speak(answer)
    except Exception as e:
        print(f"OpenAI error: {e}")
        speak("Sorry sir, I encountered an error while processing your request.")


def process_command(command):
    """
    Process and execute voice commands.
    """
    if not command:
        return
    
    command = command.lower()
    
    # Web browsing commands - now opens ANY website
    if "open" in command:
        # Extract site name after "open"
        site_name = command.split("open", 1)[-1].strip()
        if site_name:
            open_website(site_name)
        else:
            speak("Which website would you like me to open sir?")
        return
    
    # Music playback - now plays ANY song via Spotify
    if command.startswith("play"):
        song_name = command.replace("play", "").strip()
        if song_name:
            play_music(song_name)
        else:
            speak("Please tell me which song to play sir.")
        return
    
    # Launch applications
    if "launch" in command or "start" in command:
        # Extract app name
        app_name = command.replace("launch", "").replace("start", "").strip()
        if app_name:
            open_app(app_name)
        else:
            speak("Which application would you like me to launch sir?")
        return
    
    # News
    if "news" in command:
        fetch_news()
        return
    
    # ============== SYSTEM CONTROLS ==============
    # Check for system control commands (volume, brightness, WiFi, etc.)
    system_cmd = system_controls.find_matching_command(command)
    if system_cmd:
        success, response = system_controls.execute_system_command(system_cmd)
        if response:
            speak(response)
        return
    
    # Time
    if "time" in command:
        from datetime import datetime
        current_time = datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {current_time} sir")
        return
    
    # Date
    if "date" in command:
        from datetime import datetime
        current_date = datetime.now().strftime("%B %d, %Y")
        speak(f"Today's date is {current_date} sir")
        return
    
    # Positive feedback - helps Jarvis learn
    if any(word in command for word in ["good job", "well done", "thank you", "thanks", "perfect", "excellent", "great"]):
        personality.record_feedback(jarvis_memory, "positive", command)
        responses = [
            "I'm delighted to be of service, sir.",
            "Your satisfaction is my primary objective, sir.",
            "Most kind of you to say, sir. I shall endeavor to maintain this standard.",
            "Thank you, sir. Your feedback helps me serve you better."
        ]
        import random
        speak(random.choice(responses))
        return
    
    # Negative feedback - helps Jarvis improve
    if any(word in command for word in ["wrong", "bad", "incorrect", "not right", "fix that"]):
        personality.record_feedback(jarvis_memory, "negative", command)
        speak("My apologies, sir. I shall make note of this and strive to improve.")
        return
    
    # Stop/Exit commands
    if any(word in command for word in ["stop", "exit", "quit", "i am off", "bye"]):
        stats = jarvis_memory["stats"]
        if stats["total_interactions"] > 20:
            speak("It's been a pleasure assisting you as always, sir. Until next time.")
        else:
            speak("As always, enjoy your day sir!")
        return "exit"
    
    # Track this interaction
    personality.update_stats(jarvis_memory, "total_interactions")
    personality.learn_from_interaction(jarvis_memory, command, "general")
    
    # For any other query, use OpenAI
    ask_openai(command)


def main():
    """
    Main function - Jarvis voice assistant entry point.
    """
    global jarvis_memory
    
    print("=" * 50)
    print("       JARVIS - Voice Activated Assistant")
    print("          Built exclusively for Azim")
    print("=" * 50)
    
    # Personalized greeting based on memory and time
    greeting = personality.get_personalized_greeting(jarvis_memory)
    speak(greeting)
    
    while True:
        print("\n" + "-" * 30)
        print("Listening for wake word 'Jarvis'...")
        
        # Listen for wake word
        wake_word = listen()
        
        if wake_word and "jarvis" in wake_word:
            # Acknowledge activation
            speak("At your service sir!")
            
            # Listen for command
            print("Waiting for command...")
            command = listen()
            
            if command:
                result = process_command(command)
                if result == "exit":
                    break
            else:
                speak("I didn't catch that sir. Please try again.")
        
        elif wake_word:
            # If heard something but not the wake word, check if it's a direct command
            # This handles cases where user says "Jarvis open Google" in one phrase
            if "jarvis" in wake_word:
                # Extract command after "jarvis"
                command = wake_word.split("jarvis", 1)[-1].strip()
                if command:
                    speak("At your service sir!")
                    result = process_command(command)
                    if result == "exit":
                        break


if __name__ == "__main__":
    main()
