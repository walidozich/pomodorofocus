# Pomodoro Focus

A modern and feature-rich Pomodoro timer application for desktops, inspired by pomofocus.io. Built with Python and PyQt6.

![Pomodoro Focus Screenshot](screen.png)

## Features

- **Standard Pomodoro Timer:** Includes modes for Focus (Pomodoro), Short Break, and Long Break.
- **Customizable Timers:** Set custom durations for all timer modes through the settings panel.
- **Task Management:** A simple list to add and check off your tasks for the session.
- **Configurable Cycles:** Adjust how many Pomodoro sessions to complete before a long break starts.
- **Automatic Transitions:** Timers for breaks and focus sessions can start automatically. This is configurable in the settings.
- **Sound Notifications:** A subtle sound plays when a timer period is complete.
- **Light & Dark Themes:** Switch between a sleek dark theme and a clean light theme.
- **Standalone Executable:** No need to install Python or any dependencies to run the application.

## Installation & Usage

There are two ways to use Pomodoro Focus: by running the pre-built executable (easiest) or by running the code from the source.

### For End-Users (Recommended)

1.  Go to the **[Releases](https://github.com/walidozich/pomodorofocus/releases)** page of this repository.
2.  Under the latest release, download the `PomodoroFocus` executable file.
3.  Make the file executable. In a terminal, navigate to the directory where you downloaded the file and run:
    ```bash
    chmod +x PomodoroFocus
    ```
4.  Run the application!
    ```bash
    ./PomodoroFocus
    ```

### For Developers (Running from Source)

If you want to run the application from the source code or contribute to its development, follow these steps.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/walidozich/pomodorofocus.git
    cd pomodorofocus
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Run the application:**
    ```bash
    python3 main.py
    ```

## Building from Source

If you have made changes to the code and want to create your own executable, you can use PyInstaller.

1.  Make sure you have followed the "For Developers" steps above to set up the environment and install dependencies.
2.  Run the PyInstaller command from the root of the project directory:
    ```bash
    pyinstaller --onefile --windowed --name PomodoroFocus --add-data "notification.wav:." main.py
    ```
3.  The new executable will be located in the `dist/` directory.

## Technologies Used

-   **Python 3**
-   **PyQt6:** For the graphical user interface.
-   **PyInstaller:** To package the application into a single executable.
