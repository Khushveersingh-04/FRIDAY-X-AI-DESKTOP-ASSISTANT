from utils.logger import logger

# List of dangerous tools that require confirmation
DANGEROUS_TOOLS = [
    "power_action",
    "delete_file_or_folder"
]

def requires_confirmation(tool_name: str) -> bool:
    """Checks if a tool requires user confirmation."""
    return tool_name in DANGEROUS_TOOLS

def check_permission(tool_name: str, arguments: dict, user_confirmed: bool = False) -> bool:
    """Checks if the tool is allowed to execute based on confirmation."""
    if requires_confirmation(tool_name):
        if not user_confirmed:
            logger.warning(f"Blocked execution of {tool_name}. Waiting for confirmation.")
            return False
    logger.info(f"Permission granted for {tool_name}.")
    return True
