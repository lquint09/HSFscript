import keyboard
import time
import threading

# --- Configuration ---
HOLD_TIME = 68.8  # Seconds to hold 'a' and 'd' (2 mins)
RESET_TIME = 830.6 # Seconds between 'j' presses (8 mins)
TOGGLE_KEY = 'b'

# State variables
running = False

def movement_loop():
    global running
    print("Movement loop started.")
    
    while running:
        # Hold 'A'
        keyboard.press('a')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.1)
        keyboard.release('a')
        keyboard.press('w')
        time.sleep(0.5)  # Simulate a short forward movement
        keyboard.release('w')
        
        if not running: break

        # Hold 'd'
        keyboard.press('d')
        start_time = time.time()
        while time.time() - start_time < HOLD_TIME and running:
            time.sleep(0.1)
        keyboard.release('d')
        keyboard.press('w')
        time.sleep(0.5)  # Simulate a short forward movement
        keyboard.release('w')

    keyboard.release('a')
    keyboard.release('d')
    print("Movement loop stopped.")

def farm_reset():
    global running
    print("Reset timer started.")
    
    while running:
        # We use a countdown approach so we can stop immediately if 'b' is pressed
        start_time = time.time()
        while time.time() - start_time < RESET_TIME and running:
            time.sleep(0.5) # Check every 500 ms if we should stop
        
        if not running: break
        
        # Press 'j' after the 8-minute wait
        print("Resetting: Pressing 'j'...")
        keyboard.press('j')
        keyboard.release('j')

def toggle_script():
    global running
    running = not running
    
    if running:
        # Start the two logic threads
        threading.Thread(target=farm_reset, daemon=True).start()
        threading.Thread(target=movement_loop, daemon=True).start()
    else:
        print("--- Script DISABLING... ---")
        # The threads will see running = False and stop themselves

# Set up the hotkey
keyboard.add_hotkey(TOGGLE_KEY, toggle_script)

print(f"Script active. Press '{TOGGLE_KEY}' to start/stop. Press 'Ctrl+C' to exit.")
keyboard.wait()