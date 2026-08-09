import sounddevice as sd
import queue
import json
from vosk import Model, KaldiRecognizer
import pyttsx3

def speak(speakMessage):
    engine = pyttsx3.init()
    engine.say(speakMessage)
    engine.runAndWait()
samplerate = 16000

audio_queue = queue.Queue()

model = Model("model/vosk-model-small-en-us-0.15")

recognizer = KaldiRecognizer(model, samplerate)


def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))


def listen():

    print("Listening...")

    with sd.RawInputStream(
        samplerate=samplerate,
        blocksize=8000,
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