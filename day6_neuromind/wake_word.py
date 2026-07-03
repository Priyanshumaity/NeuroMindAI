import openwakeword
from openwakeword.model import Model
import sounddevice as sd
import numpy as np


class WakeWord:
    def __init__(self):

        openwakeword.utils.download_models()

        self.model = Model()

    def listen(self):

        print("Waiting for wake word...")

        with sd.InputStream(channels=1, samplerate=16000, dtype="int16") as mic:
            while True:
                audio, _ = mic.read(1280)

                audio = np.squeeze(audio)

                prediction = self.model.predict(audio)

                for word, score in prediction.items():
                    if score > 0.5:
                        print("Wake word detected:", word)

                        return True
