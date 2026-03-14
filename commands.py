import os
import datetime
import wikipedia
import pywhatkit

from voice import speak
from brain import ask_ai

wikipedia.set_lang("en")


def execute(command):

    if not command:
        return

    command = command.lower()

    # PLAY MUSIC
    if "play music" in command:
        speak("Playing music")
        pywhatkit.playonyt("top songs")

    # TIME
    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        speak("The time is " + current_time)

    # WIKIPEDIA SEARCH
    elif "who is" in command:

        person = command.replace("who is", "").strip()

        if person == "":
            speak("Please tell me the name.")
            return

        try:
            results = wikipedia.search(person)

            if not results:
                speak("I could not find information about " + person)
                return

            # Try results until one works
            for title in results:
                try:
                    summary = wikipedia.summary(title, sentences=2)
                    speak(summary)
                    return
                except wikipedia.exceptions.DisambiguationError:
                    continue
                except wikipedia.exceptions.PageError:
                    continue

            speak("I could not find clear information.")

        except Exception as e:
            print("Wikipedia error:", e)

            # Fallback to AI if Wikipedia fails
            answer = ask_ai("Who is " + person)
            speak(answer)

    # OPEN CHROME
    elif "open chrome" in command:
        speak("Opening Chrome")
        os.system("start chrome")

    # STOP JARVIS
    elif "stop jarvis" in command or "exit" in command:
        speak("Shutting down. Goodbye.")
        os._exit(0)

    # AI FALLBACK (GENERAL QUESTIONS)
    else:
        answer = ask_ai(command)
        speak(answer)