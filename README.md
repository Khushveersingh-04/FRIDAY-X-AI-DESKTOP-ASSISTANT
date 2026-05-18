# FRIDAY-X AI Desktop Agent

A futuristic AI-powered desktop voice assistant inspired by Tony Stark's FRIDAY. The assistant uses Large Language Models (LLM) combined with tool-calling capabilities to understand natural language and execute commands dynamically.

## Features
- **Wake Word Detection:** Continuously listens for "Hey Friday"
- **Natural Language Understanding:** Uses OpenAI GPT or Google Gemini to plan and execute tasks.
- **Dynamic Tool Calling:** Instead of hardcoded commands, the LLM maps intents to Python tools (Web Search, File Manager, System Controls, Automation).
- **Text-to-Speech:** High-quality voice using Edge-TTS.
- **Memory System:** Remembers preferences and conversation context using SQLite and ChromaDB.
- **Futuristic UI:** Built with PyQt6.
- **Security:** Requires user confirmation for dangerous tools (e.g., shutting down, deleting files).

## Setup
1. Clone or download this repository.
2. Run `setup.bat` to create a virtual environment and install dependencies.
3. Open `.env` and add your API keys (either `OPENAI_API_KEY` or `GEMINI_API_KEY`).
4. Run `python main.py` to launch the assistant.

## Available Tools
- `search_web`: Google, YouTube, Spotify, LinkedIn, etc.
- `launch_application`: Opens apps like Chrome, VS Code, Notepad.
- `power_action`: Shutdown, Restart, Lock, Sleep.
- `system_controller`: Change Volume, Brightness, check Battery.
- `file_manager`: Create folders, list directories, delete files.
- `vision_tools`: Extracts text from the screen using OCR.
- `automation_tools`: Simulates keyboard typing, clicks, and takes screenshots.

## Requirements
To use `vision_tools` (OCR), you must install Tesseract-OCR and add it to your system PATH.
