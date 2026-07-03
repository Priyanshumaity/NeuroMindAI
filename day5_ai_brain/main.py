from assistant import NeuroAssistant


print("""
====================
🧠 NeuroMind AI
🗣️ Brain Online
====================
""")


ai = NeuroAssistant()


name = input("Your name: ")


while True:
    user = input("\nYou: ")

    if user.lower() == "exit":
        break

    answer = ai.reply(name, user)

    print("NeuroMind:", answer)
