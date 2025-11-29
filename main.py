import sys
import os
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout, 
                             QLabel, QPushButton, QListWidget, QLineEdit, QListWidgetItem,
                             QDialog, QFormLayout, QSpinBox, QComboBox, QDialogButtonBox)
from PyQt6.QtCore import QTimer, QTime, Qt, QUrl, pyqtSignal
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput

# --- STYLESHEETS ---

DARK_THEME_STYLESHEET = """
QDialog#SettingsDialog, QWidget#main_widget {
    background-color: #1E1E1E;
    color: #FFFFFF;
    font-family: 'Segoe UI', Arial, sans-serif;
}
QPushButton {
    background-color: #4A4A4A;
    border: 1px solid #5A5A5A;
    border-radius: 5px;
    padding: 8px 12px;
    font-size: 14px;
}
QPushButton:hover { background-color: #5A5A5A; }
QPushButton:pressed, QPushButton:checked { background-color: #3A3A3A; }
QLabel#time_label { font-size: 80px; font-weight: bold; }
QPushButton#start_button {
    font-size: 22px; font-weight: bold; padding: 12px;
    background-color: #C94C4C; border: none;
}
QPushButton#start_button:checked { background-color: #A93C3C; }
QPushButton#start_button:hover { background-color: #D95C5C; }
QLineEdit, QSpinBox {
    background-color: #2D2D2D; border: 1px solid #3D3D3D;
    border-radius: 4px; padding: 6px; font-size: 14px; color: #FFFFFF;
}
QListWidget {
    background-color: #2D2D2D; border: 1px solid #3D3D3D; border-radius: 4px;
}
QListWidget::item { padding: 8px; }
QListWidget::item:selected { background-color: #4A4A4A; }
QLabel#session_label { font-size: 14px; color: #AAAAAA; }
QComboBox {
    background-color: #2D2D2D; border: 1px solid #3D3D3D; border-radius: 4px;
    padding: 6px; color: #FFFFFF;
}
QComboBox::drop-down { border: none; }
"""

LIGHT_THEME_STYLESHEET = """
QDialog#SettingsDialog, QWidget#main_widget {
    background-color: #FDFDFD;
    color: #000000;
    font-family: 'Segoe UI', Arial, sans-serif;
}
QPushButton {
    background-color: #E1E1E1;
    border: 1px solid #CFCFCF;
    border-radius: 5px;
    padding: 8px 12px;
    font-size: 14px;
}
QPushButton:hover { background-color: #D1D1D1; }
QPushButton:pressed, QPushButton:checked { background-color: #C1C1C1; }
QLabel#time_label { font-size: 80px; font-weight: bold; color: #D9534F; }
QPushButton#start_button {
    font-size: 22px; font-weight: bold; padding: 12px;
    background-color: #D9534F; border: none; color: #FFFFFF;
}
QPushButton#start_button:checked { background-color: #C9332F; }
QPushButton#start_button:hover { background-color: #E9635F; }
QLineEdit, QSpinBox {
    background-color: #FFFFFF; border: 1px solid #CFCFCF;
    border-radius: 4px; padding: 6px; font-size: 14px; color: #000000;
}
QListWidget {
    background-color: #FFFFFF; border: 1px solid #CFCFCF; border-radius: 4px;
}
QListWidget::item { padding: 8px; }
QListWidget::item:selected { background-color: #E1E1E1; }
QLabel#session_label { font-size: 14px; color: #555555; }
QComboBox {
    background-color: #FFFFFF; border: 1px solid #CFCFCF; border-radius: 4px;
    padding: 6px; color: #000000;
}
QComboBox::drop-down { border: none; }
"""

THEMES = {
    "dark": DARK_THEME_STYLESHEET,
    "light": LIGHT_THEME_STYLESHEET
}


class SettingsDialog(QDialog):
    settings_changed = pyqtSignal(dict)

    def __init__(self, current_settings, parent=None):
        super().__init__(parent)
        self.setObjectName("SettingsDialog")
        self.setWindowTitle("Settings")
        self.setModal(True)

        self.layout = QFormLayout(self)
        
        # Theme
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["dark", "light"])
        self.theme_combo.setCurrentText(current_settings["theme"])
        self.layout.addRow("Theme:", self.theme_combo)

        # Durations
        self.pomodoro_spin = QSpinBox()
        self.pomodoro_spin.setRange(1, 120)
        self.pomodoro_spin.setValue(current_settings["pomodoro_mins"])
        self.layout.addRow("Pomodoro (minutes):", self.pomodoro_spin)

        self.short_break_spin = QSpinBox()
        self.short_break_spin.setRange(1, 60)
        self.short_break_spin.setValue(current_settings["short_break_mins"])
        self.layout.addRow("Short Break (minutes):", self.short_break_spin)

        self.long_break_spin = QSpinBox()
        self.long_break_spin.setRange(1, 120)
        self.long_break_spin.setValue(current_settings["long_break_mins"])
        self.layout.addRow("Long Break (minutes):", self.long_break_spin)

        # Auto-start
        self.auto_start_check = QComboBox()
        self.auto_start_check.addItems(["on", "off"])
        self.auto_start_check.setCurrentText("on" if current_settings["auto_start"] else "off")
        self.layout.addRow("Auto-start timers:", self.auto_start_check)

        # Long break interval
        self.interval_spin = QSpinBox()
        self.interval_spin.setRange(1, 12)
        self.interval_spin.setValue(current_settings["long_break_interval"])
        self.layout.addRow("Pomodoros before long break:", self.interval_spin)

        # Dialog buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel)
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)
        self.layout.addRow(self.button_box)

    def get_settings(self):
        return {
            "theme": self.theme_combo.currentText(),
            "pomodoro_mins": self.pomodoro_spin.value(),
            "short_break_mins": self.short_break_spin.value(),
            "long_break_mins": self.long_break_spin.value(),
            "auto_start": self.auto_start_check.currentText() == "on",
            "long_break_interval": self.interval_spin.value()
        }

    def accept(self):
        self.settings_changed.emit(self.get_settings())
        super().accept()


class PomodoroApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("main_widget")
        self.setWindowTitle('Pomodoro Focus')
        self.setGeometry(100, 100, 520, 520)

        self.settings = {
            "theme": "dark",
            "pomodoro_mins": 25,
            "short_break_mins": 5,
            "long_break_mins": 15,
            "auto_start": True,
            "long_break_interval": 4
        }
        
        self.current_mode = 'pomodoro'
        self.pomodoro_count = 0
        
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_time)
        
        self.player = QMediaPlayer()
        self.audio_output = QAudioOutput()
        self.player.setAudioOutput(self.audio_output)
        sound_file = os.path.join(os.path.dirname(__file__), 'notification.wav')
        self.player.setSource(QUrl.fromLocalFile(sound_file))

        self.init_ui()
        self.apply_settings(self.settings)

    def init_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setSpacing(15)

        top_layout = QHBoxLayout()
        self.settings_button = QPushButton("Settings")
        self.settings_button.clicked.connect(self.open_settings)
        top_layout.addStretch()
        top_layout.addWidget(self.settings_button)

        mode_layout = QHBoxLayout()
        self.pomodoro_button = QPushButton('Pomodoro')
        self.pomodoro_button.clicked.connect(lambda: self.switch_mode('pomodoro'))
        self.short_break_button = QPushButton('Short Break')
        self.short_break_button.clicked.connect(lambda: self.switch_mode('short_break'))
        self.long_break_button = QPushButton('Long Break')
        self.long_break_button.clicked.connect(lambda: self.switch_mode('long_break'))
        mode_layout.addWidget(self.pomodoro_button)
        mode_layout.addWidget(self.short_break_button)
        mode_layout.addWidget(self.long_break_button)

        self.time_label = QLabel("25:00", self)
        self.time_label.setObjectName('time_label')
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.start_button = QPushButton('START')
        self.start_button.setObjectName('start_button')
        self.start_button.setCheckable(True)
        self.start_button.toggled.connect(self.toggle_timer)

        self.session_label = QLabel()
        self.session_label.setObjectName("session_label")
        self.session_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        task_layout = QVBoxLayout()
        task_header = QLabel("Tasks")
        task_header.setStyleSheet("font-size: 16px; font-weight: bold; margin-bottom: 5px;")
        
        self.task_list = QListWidget()
        self.task_list.itemChanged.connect(self.task_changed)

        new_task_layout = QHBoxLayout()
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Add a new task...")
        self.add_task_button = QPushButton("Add Task")
        self.add_task_button.clicked.connect(self.add_task)
        new_task_layout.addWidget(self.task_input)
        new_task_layout.addWidget(self.add_task_button)
        
        task_layout.addWidget(task_header)
        task_layout.addWidget(self.task_list)
        task_layout.addLayout(new_task_layout)

        main_layout.addLayout(top_layout)
        main_layout.addLayout(mode_layout)
        main_layout.addWidget(self.time_label)
        main_layout.addWidget(self.start_button)
        main_layout.addWidget(self.session_label)
        main_layout.addLayout(task_layout)

        self.setLayout(main_layout)

    def apply_settings(self, new_settings):
        self.settings = new_settings
        self.setStyleSheet(THEMES[self.settings["theme"]])
        self.update_session_display()
        self.reset_time()
        
    def open_settings(self):
        dialog = SettingsDialog(self.settings, self)
        dialog.setStyleSheet(THEMES[self.settings["theme"]])
        dialog.settings_changed.connect(self.apply_settings)
        dialog.exec()
        
    def task_changed(self, item):
        font = item.font()
        font.setStrikeOut(item.checkState() == Qt.CheckState.Checked)
        item.setFont(font)

    def add_task(self):
        task_text = self.task_input.text().strip()
        if task_text:
            task_item = QListWidgetItem(task_text)
            task_item.setFlags(task_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            task_item.setCheckState(Qt.CheckState.Unchecked)
            self.task_list.addItem(task_item)
            self.task_input.clear()
    
    def update_session_display(self):
        self.session_label.setText(f"Pomodoros: {self.pomodoro_count} / {self.settings['long_break_interval']}")

    def get_current_duration(self):
        if self.current_mode == 'pomodoro':
            return QTime(0, self.settings["pomodoro_mins"], 0)
        elif self.current_mode == 'short_break':
            return QTime(0, self.settings["short_break_mins"], 0)
        else: # long_break
            return QTime(0, self.settings["long_break_mins"], 0)

    def reset_time(self):
        self.timer.stop()
        self.start_button.setChecked(False)
        self.start_button.setText("START")
        self.current_time = self.get_current_duration()
        self.time_label.setText(self.current_time.toString('mm:ss'))
        self.setWindowTitle(f"{self.current_time.toString('mm:ss')} - Pomodoro Focus")

    def switch_mode(self, mode):
        self.current_mode = mode
        self.reset_time()
        if self.settings["auto_start"]:
            self.start_button.setChecked(True)

    def update_time(self):
        self.current_time = self.current_time.addSecs(-1)
        self.time_label.setText(self.current_time.toString('mm:ss'))
        self.setWindowTitle(f"{self.current_time.toString('mm:ss')} - Pomodoro Focus")
        
        if self.current_time == QTime(0, 0):
            self.player.play()
            
            if self.current_mode == 'pomodoro':
                self.pomodoro_count += 1
                self.update_session_display()
                if self.pomodoro_count % self.settings["long_break_interval"] == 0:
                    self.switch_mode('long_break')
                else:
                    self.switch_mode('short_break')
            else: # break is over
                self.switch_mode('pomodoro')

    def toggle_timer(self, checked):
        if checked:
            if self.time_label.text() == "00:00":
                self.reset_time()
            self.timer.start(1000)
            self.start_button.setText('STOP')
        else:
            self.timer.stop()
            self.start_button.setText('START')


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = PomodoroApp()
    window.show()
    sys.exit(app.exec())
