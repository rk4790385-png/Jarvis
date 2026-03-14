import speech_recognition as sr

recognizer = sr.Recognizer()


def listen():

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source, duration=0.5)

        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=5)
        except sr.WaitTimeoutError:
            print("No speech detected.")
            return ""

    try:
        command = recognizer.recognize_google(audio)

        command = command.lower()

        print("You said:", command)

        return command

    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return ""

    except sr.RequestError:
        print("Speech service unavailable.")
        return ""
    