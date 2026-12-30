import datetime
import webbrowser

import pyttsx3
import speech_recognition as sr
import sounddevice as sd

engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    print("Say something... you have 5 seconds")
    audio = sd.rec(int(5 * 16000), samplerate=16000, channels=1, dtype="int16")
    sd.wait()
    data = sr.AudioData(audio.tobytes(), 16000, 2)
    try:
        return sr.Recognizer().recognize_google(data)
    except:
        return ""

speak("Hello Jainil, I am your assistant. Talk to me.")

while True:
    words = listen().lower()
    if not words:
        continue
    print("You said:", words)

    if "stop" in words or "goodbye" in words:
        speak("Goodbye Jainil")
        break
    elif "time" in words:
        now = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + now)
    elif "open youtube" in words:
        webbrowser.open("https://youtube.com")
        speak("Opening YouTube")
    elif "open google" in words:
        webbrowser.open("https://google.com")
        speak("Opening Google")
    elif "open netflix" in words:
        webbrowser.open("https://netflix.com")
        speak("Opening Netflix")
    elif "your name" in words:
        speak("I am your voice assistant, built by Jainil")
    else:
        speak("I heard you say " + words)
