import pyttsx3 
import speech_recognition as sr

# Initialize voice engine
engine = pyttsx3.init("sapi5")

voices = engine.getProperty("voices")

if len(voices) > 1:
    engine.setProperty("voice", voices[1].id)  # Set to female voice if available

engine.setProperty("rate", 180)  # Set speaking rate
engine.setProperty("volume", 1.0)  # Set volume level (0.0 to 1.0)

recognizer = sr.Recognizer()

def speak(text):
    print(f"Alpha: {text}")
    engine.say(text)
    engine.runAndWait()

def listen():
    try:
        with sr.Microphone() as source:

            print("Listening...")

            recognizer.adjust_for_ambient_noise(
                source, duration=0.5
            )

            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)

        print("Recognizing...")

        command = recognizer.recognize_google(audio, language="en-IN")

        print(f"You: {command}")

        return command.lower().strip()

    except sr.WaitTimeoutError:
        return ""

    except sr.UnknownValueError:
        speak("Could not understand your voice.")
        return ""

    except sr.RequestError:
        speak("Speech recognition service is unavailable.")
        return ""

    except OSError:
        speak("please check your microphone.")
        raise
    