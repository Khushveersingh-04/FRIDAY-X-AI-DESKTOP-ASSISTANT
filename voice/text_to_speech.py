import asyncio
import edge_tts
import pygame
import os
import tempfile
from config import VOICE_NAME
from utils.logger import logger

# Initialize pygame mixer for audio playback
try:
    pygame.mixer.init()
except Exception as e:
    logger.warning(f"Failed to initialize pygame mixer: {e}")

async def async_speak(text: str):
    """Generates speech using edge-tts and plays it."""
    try:
        communicate = edge_tts.Communicate(text, VOICE_NAME)
        
        # Create a temporary file to save the audio
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
            temp_path = fp.name
            
        await communicate.save(temp_path)
        
        # Play the audio
        pygame.mixer.music.load(temp_path)
        pygame.mixer.music.play()
        
        # Wait for audio to finish playing
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
        # Unload the music and delete the file
        pygame.mixer.music.unload()
        try:
            os.remove(temp_path)
        except OSError:
            pass
            
        logger.info(f"Spoke: {text}")
        
    except Exception as e:
        logger.error(f"TTS Error: {e}")

def speak(text: str):
    """Synchronous wrapper for speaking text."""
    # Ensure event loop exists
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
    loop.run_until_complete(async_speak(text))
