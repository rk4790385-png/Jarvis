from listener import listen
from voice import speak
from commands import execute


def main():

    speak("Hello. Jarvis system started.")

    while True:

        command = listen()

        if command:
            execute(command)


if __name__ == "__main__":
    main()