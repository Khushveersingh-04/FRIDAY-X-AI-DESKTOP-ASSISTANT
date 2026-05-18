import pyautogui
import keyboard
import time
from utils.logger import logger

def type_text(text: str):
    """Types the given text using the keyboard."""
    logger.info(f"Typing text: {text}")
    pyautogui.write(text, interval=0.05)
    return f"Typed: {text}"

def press_key(key: str):
    """Presses a specific keyboard key (e.g., 'enter', 'win', 'ctrl+c')."""
    logger.info(f"Pressing key: {key}")
    pyautogui.hotkey(*key.split('+'))
    return f"Pressed key: {key}"

def click_screen(x: int = None, y: int = None):
    """Clicks the screen at current position or given coordinates."""
    if x is not None and y is not None:
        logger.info(f"Clicking at ({x}, {y})")
        pyautogui.click(x, y)
        return f"Clicked at ({x}, {y})"
    else:
        logger.info("Clicking at current position")
        pyautogui.click()
        return "Clicked at current position"

def take_screenshot(filename: str = "screenshot.png"):
    """Takes a screenshot and saves it."""
    try:
        from config import BASE_DIR
        filepath = BASE_DIR / filename
        pyautogui.screenshot(str(filepath))
        logger.info(f"Screenshot saved to {filepath}")
        return f"Screenshot saved to {filepath}"
    except Exception as e:
        logger.error(f"Error taking screenshot: {e}")
        return f"Failed to take screenshot: {e}"
