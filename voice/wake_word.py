import speech_recognition as sr
from config import WAKE_WORD
from utils.logger import logger
import threading

class WakeWordDetector:
    def __init__(self, callback):
        self.callback = callback
        self.recognizer = sr.Recognizer()
        self.is_listening = False
        self.stop_event = threading.Event()

    def start(self):
        """Starts continuous listening for the wake word in a background thread."""
        if not self.is_listening:
            self.is_listening = True
            self.stop_event.clear()
            self.thread = threading.Thread(target=self._listen_loop, daemon=True)
            self.thread.start()
            logger.info("Wake word detector started.")

    def stop(self):
        """Stops the continuous listening."""
        self.is_listening = False
        self.stop_event.set()
        logger.info("Wake word detector stopped.")

    def _listen_loop(self):
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source, duration=1)
            while not self.stop_event.is_set():
                try:
                    audio = self.recognizer.listen(source, timeout=1, phrase_time_limit=3)
                    text = self.recognizer.recognize_google(audio).lower()
                    
                    if WAKE_WORD in text:
                        logger.info("Wake word detected!")
                        self.callback()
                except sr.WaitTimeoutError:
                    continue
                except sr.UnknownValueError:
                    continue
                except Exception as e:
                    # Ignore other transient errors during background listening
                    continue
