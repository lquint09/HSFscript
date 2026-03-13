import time
import threading
from pynput.keyboard import Controller, Listener

# --- Configuration ---
HOLD_TIME = 120.3  
RESET_TIME = 481.2 
TOGGLE_KEY = 'b'

# State variables
keyboard_ctrl = Controller()
running = False

def movement_loop():
    global running
    print("Movement loop started.")
    
    while running:
        # Hold 'd'
        keyboard_ctrl.press('d')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.01)
        keyboard_ctrl.release('d')

        if not running: break

        # Hold 'a'
        keyboard_ctrl.press('a')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.01)
        keyboard_ctrl.release('a')
    
    # Safety release
    keyboard_ctrl.release('d')
    keyboard_ctrl.release('a')
    keyboard_ctrl.release('w')
    print("Movement loop stopped.")

def farm_reset():
    global running
    print("Reset timer started.")
    
    while running:
        start_time = time.time()
        # Wait for the RESET_TIME, checking every 0.1s if we should stop
        while time.time() - start_time < RESET_TIME and running:
            time.sleep(0.01)
        
        if not running: break
        
        print("Resetting: Pressing 'j'...")
        keyboard_ctrl.press('j')
        keyboard_ctrl.release('j')

def on_press(key):
    global running
    try:
        # Check if the character pressed matches our TOGGLE_KEY
        if hasattr(key, 'char') and key.char == TOGGLE_KEY:
            running = not running
            if running:
                print("--- Script ENABLED ---")
                keyboard_ctrl.press('w')
                threading.Thread(target=farm_reset, daemon=True).start()
                threading.Thread(target=movement_loop, daemon=True).start()
            else:
                print("--- Script DISABLING... ---")
    except AttributeError:
        pass

# Setup the listener
print(f"Script active. Press '{TOGGLE_KEY}' to start/stop. Press 'Ctrl+C' in terminal to exit.")

with Listener(on_press=on_press) as listener:
    listener.join()