from memory import Memory


class NeuroAssistant:
    def __init__(self):
        self.memory = Memory()

    def reply(self, name, message):

        memories = self.memory.get_memory(name)

        text = message.lower()

        if "who are you" in text:
            return "I am NeuroMind AI. A brain-inspired assistant."

        if "remember" in text:
            info = message.replace("remember", "")

            self.memory.add_memory(name, info)

            return "I will remember that."

        if "what do you know" in text:
            if memories:
                return "I remember: " + ", ".join(memories)

            else:
                return "I don't know anything yet."

        if "hello" in text or "hi" in text:
            return f"Hello {name} 👋 How are you today?"

        return "I am learning. Tell me more."
