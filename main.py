import sys
import os
from utils.logger import logger
from ui.gui import launch_gui

if __name__ == "__main__":
    logger.info("Starting FRIDAY-X System...")
    
    try:
        launch_gui()
    except Exception as e:
        logger.critical(f"Critical system failure: {e}")
        sys.exit(1)
