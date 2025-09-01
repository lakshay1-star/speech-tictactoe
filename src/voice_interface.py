import speech_recognition as sr
from typing import Optional, Tuple

COORDS_MAP = {
    "top left": (0, 0), "top middle": (0, 1), "top right": (0, 2),
    "middle left": (1, 0), "center": (1, 1), "middle right": (1, 2),
    "bottom left": (2, 0), "bottom middle": (2, 1), "bottom right": (2, 2)
}

def listen_for_command() -> str:
    """
    Listens for a command from the microphone and transcribes it.

    Returns:
        str: The transcribed text or an error message.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("\nListening for your move...")
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)
            text = recognizer.recognize_google(audio)
            print(f"Heard: '{text}'")
            return text
        except sr.WaitTimeoutError:
            return "[error:timeout]"
        except sr.UnknownValueError:
            return "[error:unrecognized]"
        except sr.RequestError:
            return "[error:api_request]"

def parse_command_to_coords(text: str) -> Optional[Tuple[int, int]]:
    """
    Parses transcribed text to find Tic-Tac-Toe coordinates.

    Args:
        text (str): The input text from speech-to-text.

    Returns:
        Optional[Tuple[int, int]]: A tuple (row, col) or None if no valid
                                   command is found.
    """
    text_lower = text.lower()
    for command, coords in COORDS_MAP.items():
        if command in text_lower:
            return coords
    return None