# main file for the voice assistant  jarvis

import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
engine = pyttsx3.init()
import requests
from openai import OpenAI
from gtts import gTTS
import pygame
import os

def speak_old(text):
    engine.say(text)
    engine.runAndWait()

def speak(text):
    tts = gTTS(text)
    tts.save('temp.mp3')
    # Initialize pygame mixer
    pygame.mixer.init()

    # Load the mp3 file
    pygame.mixer.music.load("temp.mp3")   # replace with your file name

    # Play the audio
    pygame.mixer.music.play()

    # Keep program running until the audio finishes
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)

    pygame.mixer.music.unload()
    os.remove("temp.mp3")


def aiProcess(command):
    client=OpenAI( api_key="<your api key>")

        # Make a request
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # fast + cheap model
        messages=[
            {"role": "system", "content": "You are Jarvis, a helpful AI assistant.give short answers"},
            {"role": "user", "content": command}
        ]
    )

    # Return the reply (don't print here)
    return response.choices[0].message.content


def processCommand(c):
    print(f"Processing command: '{c}'")
    if "open google" in c.lower():
        speak('Opening Google')
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        speak('Opening YouTube')
        webbrowser.open("https://www.youtube.com")
    elif "open github" in c.lower():
        speak('Opening GitHub')
        webbrowser.open("https://www.github.com")
    elif c.lower().startswith('play'):
        speak('Playing Music')
        song=c.lower().split(" ")[1]
        link=musicLibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        speak("Here are the latest news headlines.")
        r = requests.get("https://newsapi.org/v2/top-headlines?country=in&apiKey=<your api key >")
        if r.status_code == 200:
            news_data = r.json()
            articles = news_data.get('articles', [])
            # print headlines
            for article in articles:
                speak(article['title'])
            
    else:
       # let open ai handle it 
       output=aiProcess(command)
       speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis")
    print("Jarvis is ready! Say 'jarvis' to wake me up.")
    
    while True:
        r = sr.Recognizer()
        print("Recognizing...")

        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                # Adjust for ambient noise to improve recognition
                r.adjust_for_ambient_noise(source, duration=1)
                audio = r.listen(source, timeout=5, phrase_time_limit=3)

            word = r.recognize_google(audio)
            print("Heard:", word)

            # Check if 'jarvis' is anywhere in the recognized speech
            if "jarvis" in word.lower():
                speak("Yes")
                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis active. Listening for command...")
                    r.adjust_for_ambient_noise(source, duration=1)
                    audio = r.listen(source, timeout=10, phrase_time_limit=10)
                    command = r.recognize_google(audio)
                    print("Command:", command)
                    processCommand(command)

        except sr.WaitTimeoutError:
            print("Listening timeout - no speech detected")
        except sr.UnknownValueError:
            print("Could not understand audio")
        except sr.RequestError as e:
            print(f"Request error: {e}")
        except Exception as e:
            print("Error:", e)
