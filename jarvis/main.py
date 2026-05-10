import os
import sys
import eel

from engine.features import *
from engine.command import *

# Check that the www directory exists
if not os.path.exists("www"):
    print("[Jarvis] ERROR: 'www' directory not found!")
    print("[Jarvis] Make sure you run this from the jarvis/ directory:")
    print("         cd ~/Jarvis/jarvis && python3 main.py")
    sys.exit(1)

eel.init("www")

print("[Jarvis] Starting Jarvis Assistant...")
PlayAssistantsound()

# Start the app using Eel's default browser launch
try:
    eel.start('index.html', host='localhost', port=8000, block=True)
except OSError as e:
    if "Address already in use" in str(e):
        print("[Jarvis] Port 8000 is in use, trying port 8080...")
        eel.start('index.html', host='localhost', port=8080, block=True)
    else:
        raise
