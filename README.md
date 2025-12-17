# 🎙️ Jarvis - Python Desktop Voice Assistant

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)
![Status](https://img.shields.io/badge/Status-Operational-success?style=for-the-badge)

A lightweight, multi-threaded desktop voice assistant built with Python. It allows users to control their Windows system, manage files, and automate daily tasks using natural language commands.

## ⚡ Key Features

* **System Automation:** Voice commands to `Shutdown`, `Restart`, or `Sleep` the PC.
* **Deep File Search:** Scans all drives (C:/, D:/, etc.) to find and manage specific files or folders.
* **App Launching:** Uses `AppOpener` to intelligently find and launch installed applications (e.g., "Open Spotify").
* **GUI Interface:** A floating `Tkinter` widget that provides real-time status feedback (Listening, Thinking, Speaking).
* **Multi-Threading:** Runs the listening loop on a background thread to keep the UI responsive.

## 🛠️ Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/hari04-157/voice-assistant-python.git](https://github.com/hari04-157/voice-assistant-python.git)
    cd voice-assistant-python
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Assistant**
    ```bash
    python app.py
    ```

## 🗣️ Voice Command Examples

| Category | Command | Action |
| :--- | :--- | :--- |
| **System** | *"Shutdown system"* | Turns off the PC after a 5s countdown |
| **Apps** | *"Open Calculator"* | Launches the Calculator app |
| **Search** | *"Search for Quantum Computing"* | Opens Google search results |
| **Files** | *"Delete folder temp_data"* | Scans drives and deletes the target folder |

## 🧩 Tech Stack

* **Python 3.x**
* **Tkinter** (GUI)
* **SpeechRecognition** (Google Speech API)
* **Pyttsx3** (Text-to-Speech Engine)
* **Threading** (Concurrency)