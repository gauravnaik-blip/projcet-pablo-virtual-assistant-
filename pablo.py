import speech_recognition as sr
import datetime
import webbrowser
import os
import pyjokes
import requests
import subprocess
import threading
import sys
import pablo_ui

# -------------------------
# CONTROL FLAG
# -------------------------
RUNNING = True
WAKE_WORD = "pablo"

# -------------------------
# SPEAK
# -------------------------
def speak(text):
    print(f"Pablo: {text}")

    safe_text = text[:220].replace("'", "").replace('"', "")

    cmd = f"""
    Add-Type -AssemblyName System.Speech;
    $speak = New-Object System.Speech.Synthesis.SpeechSynthesizer;
    $speak.Rate = 0;
    $speak.Volume = 100;
    $speak.Speak('{safe_text}');
    """

    subprocess.run(["powershell", "-Command", cmd],
                   stdout=subprocess.DEVNULL,
                   stderr=subprocess.DEVNULL)

# -------------------------
# LISTEN
# -------------------------
def listen():
    r = sr.Recognizer()

    with sr.Microphone(device_index=1) as source:
        r.adjust_for_ambient_noise(source, duration=0.4)

        try:
            audio = r.listen(source, timeout=None, phrase_time_limit=5)
            cmd = r.recognize_google(audio)
            print(f"You: {cmd}")
            return cmd.lower()
        except:
            return ""

# -------------------------
# UI STATE
# -------------------------
def set_state(state):
    try:
        pablo_ui.set_state(state)
    except:
        pass

# -------------------------
# SAFE SHUTDOWN (FIXED)
# -------------------------
def shutdown():
    global RUNNING
    RUNNING = False

    speak("Shutting down Pablo. Goodbye sir.")

    try:
        pablo_ui.orb.root.destroy()
    except:
        pass

    sys.exit(0)

# -------------------------
# GLOBAL COMMAND CHECK
# -------------------------
def check_global_commands(cmd):
    if "shutdown" in cmd or "sleep" in cmd:
        shutdown()

# -------------------------
# SEARCH
# -------------------------
def search_youtube(query):
    speak(f"Searching YouTube for {query}")
    webbrowser.open(f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}")

def search_google(query):
    speak(f"Searching Google for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query.replace(' ', '+')}")

# -------------------------
# CLOSE APPS
# -------------------------
def close_app(app):
    apps = {
        "chrome": "chrome.exe",
        "notepad": "notepad.exe",
        "calculator": "calc.exe",
        "whatsapp": "WhatsApp.exe"
    }

    for key in apps:
        if key in app:
            speak(f"Closing {key}")
            os.system(f"taskkill /f /im {apps[key]}")
            return

    speak("App not found")

# -------------------------
# COMMAND CHECK
# -------------------------
def is_command(cmd):
    return any(w in cmd for w in ["open", "close", "search", "youtube", "google", "shutdown"])

# -------------------------
# COMMAND HANDLER
# -------------------------
def handle_commands(cmd):

    if "youtube" in cmd:
        query = cmd.replace("youtube", "").replace("search", "").replace("play", "").strip()
        if query == "":
            query = "trending"
        search_youtube(query)
        return True

    if "google" in cmd:
        query = cmd.replace("google", "").replace("search", "").strip()
        search_google(query)
        return True

    if "open notepad" in cmd:
        speak("Opening Notepad")
        os.system("notepad")
        return True

    if "open chrome" in cmd:
        speak("Opening Chrome")
        os.system("start chrome")
        return True

    if cmd.startswith("close"):
        close_app(cmd.replace("close", ""))
        return True

    if "time" in cmd:
        t = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"It is {t}")
        return True

    if "joke" in cmd:
        speak(pyjokes.get_joke())
        return True

    return False

# -------------------------
# ACTIVE MODE
# -------------------------
def active_mode():
    set_state("listening")
    speak("Yes?")

    cmd = listen()

    check_global_commands(cmd)

    if cmd == "":
        return

    if is_command(cmd):
        set_state("thinking")
        handle_commands(cmd)
        set_state("idle")
    else:
        set_state("thinking")
        speak("I am ready for AI upgrade module.")
        set_state("idle")

# -------------------------
# PASSIVE MODE
# -------------------------
def passive_mode():
    print("Pablo is sleeping...")

    while RUNNING:
        cmd = listen()

        check_global_commands(cmd)

        if WAKE_WORD in cmd:
            active_mode()

# -------------------------
# START
# -------------------------
if __name__ == "__main__":

    threading.Thread(target=passive_mode, daemon=True).start()

    pablo_ui.start_ui()