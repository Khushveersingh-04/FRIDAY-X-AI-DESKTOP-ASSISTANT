import subprocess
import os
from utils.logger import logger

# Mapping of common apps to their executable or shell command
COMMON_APPS = {
    "chrome": "start chrome",
    "notepad": "notepad.exe",
    "vscode": "code",
    "calculator": "calc.exe",
    "explorer": "explorer.exe",
    "spotify": "start spotify",
    "whatsapp": "start whatsapp"
}

def launch_application(app_name: str):
    """Launches a common desktop application."""
    app_name = app_name.lower().strip()
    logger.info(f"Attempting to launch app: {app_name}")
    
    command = COMMON_APPS.get(app_name)
    if command:
        try:
            # Using shell=True for 'start' commands on Windows
            subprocess.Popen(command, shell=True)
            return f"Successfully launched {app_name}."
        except Exception as e:
            logger.error(f"Error launching {app_name}: {e}")
            return f"Failed to launch {app_name}: {e}"
    else:
        # Try to just launch it as a command, might work if it's in PATH
        try:
            subprocess.Popen(app_name, shell=True)
            return f"Attempted to launch {app_name}."
        except Exception as e:
            return f"App {app_name} not found in known list and failed to launch: {e}"
