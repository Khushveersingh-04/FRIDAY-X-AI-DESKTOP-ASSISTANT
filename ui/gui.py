import sys
import threading
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTextEdit, QPushButton, QLabel, QTabWidget)
from PyQt6.QtCore import Qt, pyqtSignal, QObject
from PyQt6.QtGui import QFont, QColor, QPalette

from core.ai_agent import FridayAgent
from voice.wake_word import WakeWordDetector
from voice.speech_to_text import listen_and_transcribe
from voice.text_to_speech import speak
from utils.logger import logger

class WorkerSignals(QObject):
    update_log = pyqtSignal(str)
    update_status = pyqtSignal(str)

class FridayGUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("FRIDAY-X AI Desktop Agent")
        self.setGeometry(100, 100, 800, 600)
        self.signals = WorkerSignals()
        self.signals.update_log.connect(self._append_log)
        self.signals.update_status.connect(self._set_status)
        
        self.agent = FridayAgent()
        self.wake_word_detector = WakeWordDetector(self.on_wake_word_detected)
        
        self._init_ui()
        
        # Start wake word detector
        self.wake_word_detector.start()
        self.signals.update_status.emit("Status: Listening for 'Hey You'...")

    def _init_ui(self):
        # Apply dark futuristic theme
        palette = QPalette()
        palette.setColor(QPalette.ColorRole.Window, QColor(10, 10, 20))
        palette.setColor(QPalette.ColorRole.WindowText, QColor(0, 255, 255))
        self.setPalette(palette)
        
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Header
        self.header_label = QLabel("FRIDAY-X SYSTEM")
        self.header_label.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.header_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.header_label.setStyleSheet("color: #00ffff;")
        main_layout.addWidget(self.header_label)
        
        # Status Label
        self.status_label = QLabel("Status: Initializing...")
        self.status_label.setFont(QFont("Arial", 14))
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setStyleSheet("color: #00aa00;")
        main_layout.addWidget(self.status_label)
        
        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane { border: 1px solid #00ffff; background: #050510; }
            QTabBar::tab { background: #111; color: #00ffff; padding: 10px; border: 1px solid #00ffff; }
            QTabBar::tab:selected { background: #005555; }
        """)
        main_layout.addWidget(self.tabs)
        
        # Logs Tab
        self.logs_tab = QWidget()
        logs_layout = QVBoxLayout(self.logs_tab)
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setStyleSheet("background-color: #000; color: #0f0; font-family: Consolas; font-size: 12px;")
        logs_layout.addWidget(self.log_area)
        self.tabs.addTab(self.logs_tab, "Console")
        
        # Controls Tab
        self.controls_tab = QWidget()
        controls_layout = QVBoxLayout(self.controls_tab)
        self.listen_button = QPushButton("Manual Listen")
        self.listen_button.setStyleSheet("background-color: #004444; color: #0ff; font-size: 16px; padding: 10px;")
        self.listen_button.clicked.connect(self.on_manual_listen)
        controls_layout.addWidget(self.listen_button)
        controls_layout.addStretch()
        self.tabs.addTab(self.controls_tab, "Controls")

    def _append_log(self, text: str):
        self.log_area.append(text)

    def _set_status(self, text: str):
        self.status_label.setText(text)

    def _safe_emit_log(self, text: str):
        try:
            self.signals.update_log.emit(text)
        except RuntimeError:
            pass

    def _safe_emit_status(self, text: str):
        try:
            self.signals.update_status.emit(text)
        except RuntimeError:
            pass

    def process_voice_command(self):
        self._safe_emit_status("Status: Listening...")
        self._safe_emit_log(">>> Listening...")
        
        command = listen_and_transcribe()
        if command:
            self._safe_emit_log(f"User: {command}")
            self._safe_emit_status("Status: Processing...")
            
            # Run agent
            response = self.agent.process_command(command)
            self._safe_emit_log(f"Friday: {response}")
            
            self._safe_emit_status("Status: Speaking...")
            speak(response)
        else:
            self._safe_emit_log(">>> Did not catch that.")
            
        self._safe_emit_status("Status: Listening for 'Hey You'...")
        # Re-enable wake word
        self.wake_word_detector.start()

    def on_wake_word_detected(self):
        # Stop wake word detector while processing command
        self.wake_word_detector.stop()
        # Run listening in a separate thread so GUI doesn't freeze
        threading.Thread(target=self.process_voice_command, daemon=True).start()

    def on_manual_listen(self):
        self.wake_word_detector.stop()
        threading.Thread(target=self.process_voice_command, daemon=True).start()

def launch_gui():
    app = QApplication(sys.argv)
    window = FridayGUI()
    window.show()
    sys.exit(app.exec())
