import pyautogui  # pyright: ignore[reportMissingModuleSource]
import time
import os
from modules.logger import log_event


FOLDER = "Screenshots"

def create_folder():
    if not os.path.exists(FOLDER):
        os.makedirs(FOLDER)
        log_event("screenshot folder created.")
    else:
        log_event("Screenshot folder already exists.")

def take_screenshot(folder=FOLDER):
    create_folder()
    filename = f"{folder}/screenshot_{int(time.time())}.png"
    pyautogui.screenshot(filename)
    log_event(f"Screenshot saved - {filename}")
    return filename

def get_all_screenshots(folder=FOLDER):
    if not os.path.exists(folder):
        log_event("Screenshots folder not found")       
        return []
    log_event("Access Screenshot folder")
    return os.listdir(folder)

def delete_screenshot(filename, folder=FOLDER):
    filepath = f"{folder}/{filename}"
    if os.path.exists(filepath):
        os.remove(filepath)
        log_event(f"Screenshot deleted - {filename}")
        return True
    log_event(f"Screenshot Delete - {filename} not exist")
    return False


