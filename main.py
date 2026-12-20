import datetime
import time

from modules.voice_handler import speak, listen
from modules.system_handler import process_command


def greet():
    hour = datetime.datetime.now().hour

    if hour < 12:
        greeting = "Good Morning"

    elif hour < 17:
        greeting = "Good Afternoon"

    else:
        greeting = "Good Evening"

    speak(f"{greeting} Boss!")
    speak("Alpha is online. How can I help you?")


def main():

    greet()

    while True:

        command = listen()

        if not command:
            time.sleep(0.5)
            continue

        if command in (
            "exit",
            "quit",
            "stop",
            "goodbye",
            "stop alpha"
        ):
            speak("Goodbye Boss. Alpha is going offline.")
            break

        try:
            response = process_command(command)
            speak(response)

        except Exception as error:
            print(f"Error: {error}")
            speak("Something went wrong.")


if __name__ == "__main__":
    main()