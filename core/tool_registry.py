import json
from tools.automation_tools import type_text, press_key, click_screen, take_screenshot
from tools.web_tools import search_web, open_url
from tools.system_controller import get_battery_status, set_volume, set_brightness, power_action
from tools.file_manager import list_directory, create_folder, delete_file_or_folder, read_file_content
from tools.app_launcher import launch_application
from tools.vision_tools import read_text_from_screen
from utils.logger import logger
from langchain_core.tools import StructuredTool
from pydantic import BaseModel, Field
from typing import Optional

# Define schemas for the tools
class SearchWebInput(BaseModel):
    query: str = Field(description="The search query.")
    platform: str = Field(description="The platform to search on (google, youtube, stackoverflow, spotify, etc).")

class LaunchAppInput(BaseModel):
    app_name: str = Field(description="Name of the application to launch (e.g., chrome, vscode, notepad).")

class PowerActionInput(BaseModel):
    action: str = Field(description="Action to perform: shutdown, restart, sleep, or lock.")

class SetVolumeInput(BaseModel):
    level: int = Field(description="Volume level from 0 to 100.")

class CreateFolderInput(BaseModel):
    path: str = Field(description="Path where the folder should be created.")
    folder_name: str = Field(description="Name of the new folder.")

class DeleteFileInput(BaseModel):
    path: str = Field(description="Path to the file or folder to delete.")

# We will export a list of LangChain tools
tools = [
    StructuredTool.from_function(
        func=search_web,
        name="search_web",
        description="Searches the web on a specified platform.",
        args_schema=SearchWebInput,
    ),
    StructuredTool.from_function(
        func=launch_application,
        name="launch_application",
        description="Launches a desktop application.",
        args_schema=LaunchAppInput,
    ),
    StructuredTool.from_function(
        func=power_action,
        name="power_action",
        description="Executes system power actions. WARNING: Can shut down the computer.",
        args_schema=PowerActionInput,
    ),
    StructuredTool.from_function(
        func=set_volume,
        name="set_volume",
        description="Sets system volume.",
        args_schema=SetVolumeInput,
    ),
    StructuredTool.from_function(
        func=get_battery_status,
        name="get_battery_status",
        description="Gets the current battery percentage and plugged-in status.",
    ),
    StructuredTool.from_function(
        func=create_folder,
        name="create_folder",
        description="Creates a new folder at the given path.",
        args_schema=CreateFolderInput,
    ),
    StructuredTool.from_function(
        func=delete_file_or_folder,
        name="delete_file_or_folder",
        description="Deletes a file or folder. DANGEROUS.",
        args_schema=DeleteFileInput,
    ),
    StructuredTool.from_function(
        func=take_screenshot,
        name="take_screenshot",
        description="Takes a screenshot of the current screen and saves it.",
    ),
]

logger.info(f"Loaded {len(tools)} tools into the registry.")
