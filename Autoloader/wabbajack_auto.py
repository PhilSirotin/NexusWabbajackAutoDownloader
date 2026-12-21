import threading
import pyautogui
from pynput import keyboard


stop_event = threading.Event()


def on_press(key):
    try:
        if key.char and key.char.lower() == "q":
            stop_event.set()
            return False
    except AttributeError:
        pass


IMAGE_PATHS = [
    "white-button-download.png",
    "black-button-download.png",
]

listener = keyboard.Listener(on_press=on_press)
listener.start()

print("Script started. To stop it in an emergency, press Q (or Ctrl + C).")

try:
    stop_event.wait(3)

    while not stop_event.is_set():
        found = False
        for image_path in IMAGE_PATHS:
            if stop_event.is_set():
                break
            try:
                location = pyautogui.locateCenterOnScreen(image_path, confidence=0.8)
                if location is not None:
                    pyautogui.click(location)
                    print(f"Click the button ({image_path}): {location}")
                    found = True
                    break
            except pyautogui.ImageNotFoundException:
                continue
            except Exception as e:
                print(f"Error during search {image_path}: {e}")

        stop_event.wait(4 if found else 1.5)
except KeyboardInterrupt:
    pass
finally:
    stop_event.set()
    listener.stop()
    print("\nStopped by the user.")