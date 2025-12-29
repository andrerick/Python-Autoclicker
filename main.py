from time import sleep
import threading
from pynput.mouse import Controller, Button
from pynput.keyboard import Listener, KeyCode
from pynput import keyboard

toggle_key = keyboard.Key.f4
clicking = False
mouse = Controller()

def clicker_check():
    while True:
        if clicking:
            mouse.click(Button.left, 1)
        sleep(0.01)

def toggle(key):
    global clicking
    if key == toggle_key:
        clicking = not clicking

click_thread = threading.Thread(target=clicker_check)
click_thread.start()

print("--- AUTO CLICKER v0.1 ---")
print("press f4 to start/stop.")

with Listener(on_press=toggle) as listener:
    listener.join()