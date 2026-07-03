import sounddevice as sd
import numpy as np
import time
import subprocess

CLAP_THRESHOLD = 0.35
DOUBLE_CLAP_TIME = 1.0

last_clap = 0
clap_count = 0


def detect_clap(indata, frames, time_info, status):
    global last_clap, clap_count

    volume = np.linalg.norm(indata)

    if volume > CLAP_THRESHOLD:
        now = time.time()

        if now - last_clap < DOUBLE_CLAP_TIME:
            clap_count += 1
        else:
            clap_count = 1

        last_clap = now

        print("👏 Clap detected")

        if clap_count == 2:
            print("🚀 Opening AI...")
            open_ai()
            clap_count = 0


def open_ai():
    # change this command later to your AI start file
    subprocess.Popen(["python3", "main.py"])


print("Listening for double clap...")

with sd.InputStream(callback=detect_clap, channels=1, samplerate=44100):
    while True:
        time.sleep(0.1)
