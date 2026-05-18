import os
import shutil
from pathlib import Path
from utils.logger import logger

def list_directory(path: str):
    """Lists files and folders in the given directory path."""
    try:
        path_obj = Path(path).expanduser().resolve()
        if not path_obj.exists():
            return f"Path {path} does not exist."
        items = os.listdir(path_obj)
        logger.info(f"Listed {len(items)} items in {path}")
        return f"Items in {path}: {', '.join(items[:50])}" + ("..." if len(items) > 50 else "")
    except Exception as e:
        logger.error(f"Error listing directory: {e}")
        return f"Failed to list directory: {e}"

def create_folder(path: str, folder_name: str):
    """Creates a new folder at the given path."""
    try:
        target = Path(path).expanduser() / folder_name
        target.mkdir(parents=True, exist_ok=True)
        logger.info(f"Created folder {target}")
        return f"Successfully created folder {folder_name} at {path}"
    except Exception as e:
        logger.error(f"Error creating folder: {e}")
        return f"Failed to create folder: {e}"

def delete_file_or_folder(path: str):
    """Deletes a file or folder (requires confirmation at a higher level)."""
    try:
        target = Path(path).expanduser().resolve()
        if not target.exists():
            return f"Target {path} does not exist."
        
        if target.is_dir():
            shutil.rmtree(target)
        else:
            target.unlink()
            
        logger.info(f"Deleted {target}")
        return f"Successfully deleted {path}"
    except Exception as e:
        logger.error(f"Error deleting path: {e}")
        return f"Failed to delete {path}: {e}"

def read_file_content(path: str):
    """Reads the text content of a file."""
    try:
        target = Path(path).expanduser().resolve()
        with open(target, 'r', encoding='utf-8') as f:
            content = f.read(2000) # Read up to 2000 chars
        logger.info(f"Read content of {path}")
        return f"Content (truncated): {content}"
    except Exception as e:
        logger.error(f"Error reading file: {e}")
        return f"Failed to read file: {e}"
