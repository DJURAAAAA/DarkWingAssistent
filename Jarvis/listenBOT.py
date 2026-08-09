import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "vosk-model-small-en-us-0.15"
)

model = Model(MODEL_PATH)

audio_queue = queue.Queue()

samplerate = 16000

recognizer = KaldiRecognizer(model, samplerate)


def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))


def listen():

    recognizer.Reset()

    with sd.RawInputStream(
        samplerate=samplerate,
        blocksize=16000,
        dtype="int16",
        channels=1,
        callback=callback
    ):

        while True:

            data = audio_queue.get()

            if recognizer.AcceptWaveform(data):

                result = json.loads(recognizer.Result())

                text = result["text"]

                if text:
                    return text


if __name__ == "__main__":
    print(listen())