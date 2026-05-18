import pyautogui
import pytesseract
import cv2
import numpy as np
from PIL import Image
from utils.logger import logger
from config import BASE_DIR

# IMPORTANT: pytesseract needs tesseract-ocr installed on the system and in PATH.
# User will need to install it.

def read_text_from_screen():
    """Takes a screenshot and extracts text using OCR."""
    logger.info("Reading text from screen")
    try:
        screenshot = pyautogui.screenshot()
        # Convert to cv2 format
        img_cv = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        
        # Convert to grayscale for better OCR
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        
        # Extract text
        text = pytesseract.image_to_string(gray)
        if text.strip():
            logger.info("Successfully extracted text from screen.")
            # Return truncated text if too long
            return text[:2000] + ("..." if len(text) > 2000 else "")
        else:
            return "No text found on screen."
    except Exception as e:
        logger.error(f"Error during OCR: {e}")
        return f"Failed to extract text: {e}\n(Make sure Tesseract-OCR is installed)"
