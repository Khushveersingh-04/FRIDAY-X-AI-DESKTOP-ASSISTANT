import os
import psutil
import screen_brightness_control as sbc
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from utils.logger import logger

def get_battery_status():
    """Returns the current battery status."""
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        plugged = battery.power_plugged
        status = f"Battery is at {percent}%. {'Plugged in' if plugged else 'Not plugged in'}."
        logger.info(status)
        return status
    return "Battery information not available."

def set_volume(level: int):
    """Sets the system volume (0-100)."""
    try:
        devices = AudioUtilities.GetSpeakers()
        interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
        volume = cast(interface, POINTER(IAudioEndpointVolume))
        
        # level is 0-100, normalize it to Pycaw's scalar range (0.0 to 1.0)
        scalar_level = max(0.0, min(1.0, level / 100.0))
        volume.SetMasterVolumeLevelScalar(scalar_level, None)
        
        logger.info(f"Volume set to {level}%")
        return f"Volume set to {level}%"
    except Exception as e:
        logger.error(f"Failed to set volume: {e}")
        return f"Failed to set volume: {e}"

def set_brightness(level: int):
    """Sets the screen brightness (0-100)."""
    try:
        sbc.set_brightness(level)
        logger.info(f"Brightness set to {level}%")
        return f"Brightness set to {level}%"
    except Exception as e:
        logger.error(f"Failed to set brightness: {e}")
        return f"Failed to set brightness: {e}"

def power_action(action: str):
    """Performs system power actions (shutdown, restart, sleep, lock)."""
    logger.info(f"Executing power action: {action}")
    action = action.lower()
    if action == "shutdown":
        os.system("shutdown /s /t 5")
        return "Shutting down system in 5 seconds."
    elif action == "restart":
        os.system("shutdown /r /t 5")
        return "Restarting system in 5 seconds."
    elif action == "sleep":
        os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
        return "System going to sleep."
    elif action == "lock":
        os.system("rundll32.exe user32.dll,LockWorkStation")
        return "System locked."
    return f"Unknown power action: {action}"
