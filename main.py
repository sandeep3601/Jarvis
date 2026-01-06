import speech_recognition as sr
import pyttsx3
import webbrowser
import musicLibrary
import ollama

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening... Speak now!")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = recognizer.listen(source, timeout=5)
            print("Processing...")
            command = recognizer.recognize_google(audio, language='en-US')  
            command = command.lower()
            print(command)
            return command

        except Exception as e:
            print("say that again")

def run_jarvis():
    speak("Yes sir")
    cmd = command()
    if cmd.startswith("play"):
        song = cmd.split(" ")[1]
        try:
            speak(f"playing {song}")
            webbrowser.open(musicLibrary.music[song])
        except Exception as e :
            speak("This song is not in the library")
    elif cmd.startswith("open"):
        site = cmd.split(" ")[1]
        if (site.lower() == "youtube" or "facebook" or "instagram" or "linkedin") :
            try:
                speak(f"opening{site}")
                webbrowser.open(f"www.{site}.com")
            
            except Exception as e:
                speak("Sorry i am not able to open it")
        else : speak(f"Sorry i can open this {site}")

    else:

        response = ollama.chat(
            model="llama3",
            messages=[
                {
                    "role": "system", 
                    "content": "You are a voice assistant like JARVIS from Iron Man. give strait forward and a short response"
                },
                {
                    "role": "user", 
                    "content": cmd
                }
            ]
        )

        speak(response['message']['content'])

def wake_word():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:   
            audio = recognizer.listen(source, timeout=3)
            
            command = recognizer.recognize_google(audio, language='en-US')
            print(command)
              
            wake_words = ["jarvis", "hello", "hey jarvis"]
            if any(word in command.lower() for word in wake_words):
                return True
        except Exception as e :
             return False
    
if __name__ == "__main__":
    print("Waiting for wake word")
    while True:
        if wake_word():
            run_jarvis()