import pyttsx3

engine = pyttsx3.init()
voices = engine.getProperty("voices")

engine.setProperty("voice", voices[128].id)
engine.setProperty("rate", 100)

def speak(text):
    engine.say(text)
    engine.runAndWait()

speak("All system are functional")
print("Available Voices")

for index, voice in enumerate(voices):
    print(f"{index}: {voice.name} - {voice.id}")