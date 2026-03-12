import keyboard
import time
import threading

# --- Configuration ---
HOLD_TIME = 120.3  # Seconds to hold 'a' and 'd' (2 mins)
RESET_TIME = 481.2 # Seconds between 'j' presses (8 mins)
TOGGLE_KEY = 'b'

# State variables
running = False

def movement_loop():
    global running
    print("Movement loop started.")
    
    while running:
        # Hold 'd'
        keyboard.press('d')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.0)
        keyboard.release('d')

        if not running: break

        # Hold 'a'
        keyboard.press('a')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.0)
        keyboard.release('a')
    
    keyboard.release('d')
    keyboard.release('a')
    print("Movement loop stopped.")

def farm_reset():
    global running
    print("Reset timer started.")
    
    while running:
        # We use a countdown approach so we can stop immediately if 'b' is pressed
        start_time = time.time()
        while time.time() - start_time < RESET_TIME and running:
            time.sleep(0.0)
        
        if not running: break
        
        # Press 'j' after the 8-minute wait
        print("Resetting: Pressing 'j'...")
        keyboard.press('j')
        keyboard.release('j')
        HOLD_TIME = 124  # Reset HOLD_TIME in case it was changed

def toggle_script():
    global running
    running = not running
    
    if running:
        print("--- Script ENABLED ---")
        keyboard.press('w') # Start moving forward
        # Start the two logic threads
        threading.Thread(target=farm_reset, daemon=True).start()
        threading.Thread(target=movement_loop, daemon=True).start()
    else:
        print("--- Script DISABLING... ---")
        keyboard.release('w')
        # The threads will see running = False and stop themselves

# Set up the hotkey
keyboard.add_hotkey(TOGGLE_KEY, toggle_script)

print(f"Script active. Press '{TOGGLE_KEY}' to start/stop. Press 'Ctrl+C' to exit.")
keyboard.wait()