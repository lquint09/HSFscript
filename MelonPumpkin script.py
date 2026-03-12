import time
import threading
import sys
from pynput.keyboard import Controller, Listener

# --- Configuration ---
HOLD_TIME = 68.8  # Seconds to hold 'a' and 'd'
RESET_TIME = 830.6 # Seconds between 'j' presses
TOGGLE_KEY = 'b'
# State variables
keyboard_ctrl = Controller()
running = False

def movement_loop():
    global running
    print("Movement loop started.")
    
    while running:
        # Hold 'a'
        keyboard_ctrl.press('a')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.1)
        keyboard_ctrl.release('a')
        
        # Short 'w' movement
        if running:
            keyboard_ctrl.press('w')
            time.sleep(0.5)
            keyboard_ctrl.release('w')

        if not running: break

        # Hold 'd'
        keyboard_ctrl.press('d')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.1)
        keyboard_ctrl.release('d')
        
        # Short 'w' movement
        if running:
            keyboard_ctrl.press('w')
            time.sleep(0.5)
            keyboard_ctrl.release('w')
    
    # Safety release all keys
    for k in ['a', 'd', 'w', 'j']:
        keyboard_ctrl.release(k)
    print("Movement loop stopped.")

def farm_reset():
    global running
    print("Reset timer started.")
    
    while running:
        start_time = time.time()
        while time.time() - start_time < RESET_TIME and running:
            time.sleep(0.5)
        
        if not running: break
        
        print("Resetting: Pressing 'j'...")
        keyboard_ctrl.press('j')
        keyboard_ctrl.release('j')

def on_press(key):
    global running
    try:
        # Toggle Script
        if hasattr(key, 'char') and key.char == TOGGLE_KEY:
            running = not running
            if running:
                print("--- Script ENABLED ---")
                threading.Thread(target=farm_reset, daemon=True).start()
                threading.Thread(target=movement_loop, daemon=True).start()
            else:
                print("--- Script DISABLING... ---")
        
    except AttributeError:
        pass

print(f"Script active. Press '{TOGGLE_KEY}' to start/stop. Press 'Ctrl+C' in terminal to exit.")

with Listener(on_press=on_press) as listener:
    listener.join()