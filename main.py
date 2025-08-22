import pyttsx3

# Initialize the engine
engine = pyttsx3.init()

# Get available voices
voices = engine.getProperty('voices')

# Try to set female voice
for voice in voices:
    if "female" in voice.name.lower():
        engine.setProperty('voice', voice.id[0])
        break

# Set speaking rate (optional)
engine.setProperty('rate', 170)

# Speak the text
engine.say("Welcome to CipherShield")
engine.runAndWait()
