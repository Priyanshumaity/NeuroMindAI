import ollama

from advanced_memory import AdvancedMemory


class Brain:
    def __init__(self):

        self.memory = AdvancedMemory()

    def think(self, name, message):

        if "remember" in message.lower():
            info = message.replace("remember", "")

            self.memory.remember(name + ": " + info)

            return "I stored that in my memory."

        memories = self.memory.recall(message)

        context = "\n".join(memories)

        prompt = f"""

You are NeuroMind AI.

User: {name}

Relevant memories:
{context}

User message:
{message}

Reply naturally.

"""

        response = ollama.chat(
            model="llama3.2:3b", messages=[{"role": "user", "content": prompt}]
        )

        return response["message"]["content"]
