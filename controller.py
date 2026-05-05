import pyautogui
import time
from pynput import keyboard

# Configuration
MOVE_AMOUNT = 10 # Pixels per step
DELAY = 0.01  # Delay between moves when holding (seconds)
RUNNING = True

# PyAutoGUI safety (move mouse to top-left corner to emergency stop)
pyautogui.FAILSAFE = True


def move_mouse(dx, dy):
    pyautogui.moveRel(dx, dy, duration=0)


held_keys = set()


def on_press(key):
    global RUNNING
    try:
        char = key.char.lower()
    except AttributeError:
        if key == keyboard.Key.esc:
            RUNNING = False
            return False
        return

    if char in {'o', 'l', 'k', ';'}:
        held_keys.add(char)


def on_release(key):
    try:
        char = key.char.lower()
    except AttributeError:
        return

    if char in {'o', 'l', 'k', ';'}:
        held_keys.discard(char)


# Start keyboard listener
listener = keyboard.Listener(on_press=on_press, on_release=on_release)
listener.start()

print("Mouse control active!")
print("Use O/o (left), L/l (right), K/k (up), ; (down)")
print("Hold keys for continuous movement. Press Esc to quit.")

while RUNNING:
    if held_keys:
        # Make a copy to avoid "set changed size during iteration" error
        current_keys = held_keys.copy()

        for k in current_keys:
            if k == 'k':
                move_mouse(-MOVE_AMOUNT, 0)
            elif k == ';':
                move_mouse(MOVE_AMOUNT, 0)
            elif k == 'o':
                move_mouse(0, -MOVE_AMOUNT)
            elif k == 'l':
                move_mouse(0, MOVE_AMOUNT)

        time.sleep(DELAY)
    else:
        time.sleep(0.01)  # Reduce CPU usage when idle

listener.stop()
print("\nStopped. Goodbye!")