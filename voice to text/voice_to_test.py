import speech_recognition as sr
import webbrowser
import os
import pyautogui
import keyboard
import ctypes
import time

recognizer = sr.Recognizer()

recognizer.energy_threshold = 100
recognizer.dynamic_energy_threshold = True
recognizer.pause_threshold = 1

print("====================================")
print("      AI Voice Assistant")
print("====================================")
print("Available Commands")
print("------------------------------")
print("Open Google")
print("Open YouTube")
print("Search Python on Google")
print("Search AI on YouTube")
print("Open Notepad")
print("Open Calculator")
print("Open Paint")
print("Open Command Prompt")
print("Open File Explorer")
print("Close Window")
print("Minimize Window")
print("Switch Window")
print("Take Screenshot")
print("Increase Volume")
print("Decrease Volume")
print("Mute Volume")
print("Lock Computer")
print("Exit")
print("------------------------------")

while True:

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source, duration=2)

        print("\n🎤 Listening...")

        audio = recognizer.listen(source)

    try:

        text = recognizer.recognize_google(audio).lower()

        print("🗣 You said:", text)

        # Google Search
        if "search" in text and "google" in text:

            query = text.replace("search", "")
            query = query.replace("on google", "")
            query = query.strip()

            print("Searching Google:", query)

            webbrowser.open(
                "https://www.google.com/search?q=" +
                query.replace(" ", "+")
            )

        # YouTube Search
        elif "search" in text and "youtube" in text:

            query = text.replace("search", "")
            query = query.replace("on youtube", "")
            query = query.strip()

            print("Searching YouTube:", query)

            webbrowser.open(
                "https://www.youtube.com/results?search_query=" +
                query.replace(" ", "+")
            )

        elif "open google" in text:
            print("Opening Google...")
            webbrowser.open("https://www.google.com")

        elif "open youtube" in text:
            print("Opening YouTube...")
            webbrowser.open("https://www.youtube.com")

        elif "open notepad" in text:
            print("Opening Notepad...")
            os.system("notepad")

        elif "open calculator" in text:
            print("Opening Calculator...")
            os.system("calc")

        elif "open paint" in text:
            print("Opening Paint...")
            os.system("mspaint")

        elif "open command prompt" in text:
            print("Opening Command Prompt...")
            os.system("start cmd")

        elif "open file explorer" in text:
            print("Opening File Explorer...")
            os.system("explorer")
        elif "close" in text:
            print("Closing current window...")
            time.sleep(1)
            keyboard.press_and_release("alt+f4")

        elif "minimize" in text:
            print("Minimizing current window...")
            keyboard.press_and_release("win+down")

        elif "switch window" in text:
            print("Switching window...")
            keyboard.press_and_release("alt+tab")

        elif "take screenshot" in text:
            print("Taking screenshot...")
            screenshot = pyautogui.screenshot()
            screenshot.save("screenshot.png")
            print("Screenshot saved successfully!")

        elif "increase volume" in text:
            print("Increasing volume...")
            for i in range(10):
                pyautogui.press("volumeup")

        elif "decrease volume" in text:
            print("Decreasing volume...")
            for i in range(10):
                pyautogui.press("volumedown")

        elif "mute volume" in text:
            print("Muting volume...")
            pyautogui.press("volumemute")

        elif "lock computer" in text:
            print("Locking computer...")
            ctypes.windll.user32.LockWorkStation()

        elif "exit" in text:
            print("Goodbye Partner!")
            break

        else:
            print("Command not found.")

    except sr.UnknownValueError:
        print("Sorry, I could not understand your voice.")

    except sr.RequestError:
        print("Internet connection problem.")