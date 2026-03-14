import pyttsx3

engine = pyttsx3.init('sapi5')

voices = engine.getProperty('voices')

# choose voice (0 = male, 1 = female)
engine.setProperty('voice', voices[1].id)

engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)


def speak(text):

    if not text:
        return

    print("Jarvis:", text)

    engine.say(text)
    engine.runAndWait()