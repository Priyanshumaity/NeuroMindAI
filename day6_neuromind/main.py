from brain import Brain
from speech import Speech
from voice import Voice
from wake_word import WakeWord


print("""
========================
🧠 NeuroMind AI v2
========================
""")


brain = Brain()

speech = Speech()

voice = Voice()

wake = WakeWord()


name = "Priyanshu"


voice.speak("NeuroMind is ready")


while True:
    # waiting mode

    wake.listen()

    voice.speak("Yes, I am listening")

    while True:
        message = speech.listen()

        if message == "":
            break

        if "go to sleep" in message.lower() or "stop listening" in message.lower():
            voice.speak("Okay, I will wait")

            break

        if message.lower() == "exit":
            voice.speak("Shutting down")

            exit()

        response = brain.think(name, message)

        voice.speak(response)
