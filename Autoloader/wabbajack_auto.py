import time
import pyautogui
import keyboard


print("Скрипт запущен. Для экстренной остановки зажми Q.")
time.sleep(3)

IMAGE_PATH = "slow_download.png"

while True:
    if keyboard.is_pressed("q"):
        print("Остановлено пользователем.")
        break

    try:
        location = pyautogui.locateCenterOnScreen(IMAGE_PATH, confidence=0.8)
        if location is not None:
            pyautogui.click(location)
            print(f"Клик по кнопке: {location}")
            time.sleep(4)
        else:
            time.sleep(1.5)
    except pyautogui.ImageNotFoundException:
        time.sleep(1.5)
    except Exception as e:
        print(f"Ошибка: {e}")
        time.sleep(2)
