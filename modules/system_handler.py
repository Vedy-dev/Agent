import datetime
import webbrowser
import subprocess

from modules.voice_handler import speak

def process_command(command):

    if command in ("hello", "hi", "hello alpha"):
        speak("Hello Boss! How can I help you?")

    elif "your name" in command:
        speak("I am Alpha, your personal AI assistant.")

    elif "who created you" in command:
        speak("I was created by Ved Patel.")    

    elif "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak(f"The current time is {time}")

    elif "date" in command:
        date = datetime.datetime.now().strftime("%d %B %Y")
        speak(f"Today is {date}")

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")

    elif "open chatgpt" in command:
        webbrowser.open("https://chatgpt.com")
        speak("Opening ChatGPT")

    elif "open github" in command:
        webbrowser.open("https://github.com/vedpatel-dev8")
        speak("Opening GitHub")

    elif "open notepad" in command:
        subprocess.Popen(["notepad.exe"])
        speak("Opening Notepad")

    elif "open calculator" in command:
        subprocess.Popen(["calc.exe"])
        speak("Opening Calculator")

    else:
        speak("Sorry, I don't understand this command yet.")