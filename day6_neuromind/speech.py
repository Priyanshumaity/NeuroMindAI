import speech_recognition as sr
import time


class Speech:
    def __init__(self):

        self.recognizer = sr.Recognizer()

        self.recognizer.energy_threshold = 250

        self.recognizer.dynamic_energy_threshold = True

        self.microphone = sr.Microphone()

        # calibrate once only

        print("Calibrating microphone...")

        with self.microphone as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)

        print("Microphone ready ✅")

    def listen(self):

        try:
            with self.microphone as source:
                print("🎤 Listening...")

                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=20)

            print("🧠 Understanding...")

            text = self.recognizer.recognize_google(audio)

            print("You:", text)

            return text

        except sr.WaitTimeoutError:
            print("No voice detected")

            return ""

        except sr.UnknownValueError:
            print("I didn't understand")

            return ""

        except Exception as e:
            print("Voice error:", e)

            return ""
