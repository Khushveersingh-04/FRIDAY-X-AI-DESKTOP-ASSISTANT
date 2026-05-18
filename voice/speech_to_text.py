import speech_recognition as sr
from utils.logger import logger

def listen_and_transcribe(timeout=5, phrase_time_limit=10):
    """Listens to the microphone and transcribes using Google Speech Recognition or local Whisper if configured."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        logger.info("Adjusting for ambient noise...")
        recognizer.adjust_for_ambient_noise(source, duration=1)
        logger.info("Listening for command...")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_time_limit)
            logger.info("Processing audio...")
            # For simplicity, using Google Speech Recognition (free, requires internet).
            # Can be swapped out with Whisper: recognizer.recognize_whisper(audio)
            text = recognizer.recognize_google(audio)
            logger.info(f"Transcribed: {text}")
            return text
        except sr.WaitTimeoutError:
            logger.warning("Listening timed out.")
            return None
        except sr.UnknownValueError:
            logger.warning("Could not understand audio.")
            return None
        except sr.RequestError as e:
            logger.error(f"Could not request results; {e}")
            return None
        except Exception as e:
            logger.error(f"Speech recognition error: {e}")
            return None
