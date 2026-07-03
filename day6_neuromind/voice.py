import edge_tts
import asyncio
import os


class Voice:
    def __init__(self):

        self.voice = "en-US-AriaNeural"

    async def _speak(self, text):

        communicate = edge_tts.Communicate(text, self.voice)

        await communicate.save("response.mp3")

        os.system("afplay response.mp3")

    def speak(self, text):

        print("NeuroMind:", text)

        asyncio.run(self._speak(text))
