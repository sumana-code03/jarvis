import os
import eel
import subprocess

# Try to initialize pyttsx3 with graceful fallback
tts_engine = None
try:
    import pyttsx3
    tts_engine = pyttsx3.init()
    tts_engine.setProperty('rate', 174)
    tts_engine.setProperty('volume', 1.0)
    voices = tts_engine.getProperty('voices')
    if voices:
        tts_engine.setProperty('voice', voices[0].id)
    print("[Jarvis] TTS engine initialized successfully.")
except Exception as e:
    print(f"[Jarvis] WARNING: pyttsx3 failed to initialize: {e}")
    print("[Jarvis] Voice output disabled. Install espeak: sudo apt-get install -y espeak-ng libespeak1")
    tts_engine = None

@eel.expose
def speak(text):
    """Speak text aloud and display it in the UI."""
    print(f"Jarvis: {text}")
    try:
        eel.DisplayMessage(text)
    except Exception:
        pass
    if tts_engine is not None:
        try:
            tts_engine.say(text)
            tts_engine.runAndWait()
        except Exception as e:
            print(f"[Jarvis] TTS error: {e}")
    else:
        print(f"[Jarvis] (TTS disabled) Would say: {text}")

@eel.expose
def PlayAssistantsound():
    """Play the startup sound."""
    music_dir = "www/assets/audio/start_sound.mp3"
    if os.path.exists(music_dir):
        try:
            subprocess.Popen(
                ['ffplay', '-nodisp', '-autoexit', music_dir],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            print("[Jarvis] ffplay not found. Skipping startup sound.")
    else:
        print(f"[Jarvis] Startup sound not found at: {music_dir}")
