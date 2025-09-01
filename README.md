# Speech-Controlled Tic-Tac-Toe

**Author:** Lakshay Naresh Ramchandani – MS Data Science, University of Pennsylvania  
**Tech Stack:** Python, SpeechRecognition, NumPy, GitHub Actions

This repository contains a fully functional Tic-Tac-Toe game that can be played using voice commands. It leverages the `SpeechRecognition` library to process audio input from a microphone and translates spoken moves into game actions. The project is designed with a focus on modular code, reusability, and automated testing.

## 🚀 Features

- **Voice-Controlled Gameplay:** Play Tic-Tac-Toe hands-free by speaking commands like "top left," "center," or "bottom right."
- **Robust Game Engine:** A clean, NumPy-based game engine (`game.py`) handles all game logic, including move validation, win/draw detection, and board state management.
- **Modular Voice Interface:** The speech recognition functionality is abstracted into its own module (`voice_interface.py`), making it easy to swap out the speech-to-text engine if needed.
- **Automated CI/CD Pipeline:** Includes a Continuous Integration (CI) workflow with GitHub Actions (`.github/workflows/ci.yml`) that automatically runs unit tests on the game logic for every push and pull request.
- **Reproducible Environment:** The `requirements.txt` file is pinned with specific versions to guarantee that the project runs consistently across different environments.
- **Text-Based Fallback:** The main game loop includes a text input option, allowing the game to be played without a microphone for testing and accessibility.

<!-- ## 📂 Project Structure

A clean and scalable project structure designed for clarity and maintainability.

speech-tictactoe/
├── .github/
│   └── workflows/
│       └── ci.yml            # Automated CI/CD pipeline workflow
├── .gitignore                # Standard file to ignore Python artifacts
├── README.md                 # You are here!
├── requirements.txt          # Project dependencies
├── data/
│   └── README.md             # Instructions for sample audio files
├── notebooks/
│   └── game_logic_test.ipynb # Notebook for testing the game engine
├── results/
│   └── README.md             # Explanation of game logs
└── src/
├── init.py
├── game_logic.py         # Core Tic-Tac-Toe game engine
├── voice_interface.py    # Speech recognition and command parsing
└── main.py               # Main executable to run the game -->


## ⚡ Setup & Installation

**Note:** This project requires a working microphone and the installation of PortAudio for the `pyaudio` library to function correctly.

1.  **Install PortAudio:**
    - **macOS (via Homebrew):** `brew install portaudio`
    - **Debian/Ubuntu:** `sudo apt-get install portaudio19-dev`

2.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd speech-tictactoe
    ```

3.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

4.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ How to Play the Game

You can run the full game from the command line.

```bash
python src/main.py
The game will prompt you to make a move. You can either speak your move clearly into the microphone (e.g., "center") or type it into the console.

💡 Project Motivation
This project was built to explore the intersection of classic game development and modern voice recognition technology. It serves as a practical, hands-on example of how to integrate a speech-to-text API into a Python application while adhering to software engineering best practices like modularity and automated testing. The goal was to create a fun, interactive, and well-structured project that demonstrates these skills in a tangible way.

📝 Author: