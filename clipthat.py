import speech_recognition as sr
import pyautogui
import time

# --- CONFIGURATION ---
WIT_API_KEY = "QJID5UQGEX5I2PYRXSNYWYHWTTYLCOQK" 

# --- NEW: SET YOUR MIC INDEX FROM STEP 1 ---
# Set this to the number of your mic.
# Leave as None to use the default.
MIC_DEVICE_INDEX = 7  # <--- CHANGE THIS (e.g., change to 2)

TRIGGER_PHRASE = "clip that"
CHAT_COMMAND = "!clip"
COOLDOWN_SECONDS = 10 

def main():
    """Main function to listen to the mic and type the command."""
    
    if WIT_API_KEY == "YOUR_API_KEY_GOES_HERE":
        print("ERROR: Please paste your Wit.ai API key into the script.")
        input("Press Enter to exit.")
        return

    recognizer = sr.Recognizer()
    last_clip_time = 0

    print("🚀 Wit.ai Clipper script is running...")
    if MIC_DEVICE_INDEX is not None:
        print(f"Forcing use of mic device {MIC_DEVICE_INDEX}")
    else:
        print("Using default mic device.")
    print(f"Listening for: '{TRIGGER_PHRASE}'")
    print("---------------------------------------------")

    # Calibrate for ambient noise once at the start
    with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
        print("Calibrating for ambient noise... (1.5s)")
        recognizer.adjust_for_ambient_noise(source, duration=1.5)
        print(f"Calibration complete. Energy threshold set to: {recognizer.energy_threshold}")
        print("Listening...")

    while True:
        try:
            with sr.Microphone(device_index=MIC_DEVICE_INDEX) as source:
                # Listen for audio
                audio = recognizer.listen(source, timeout=5, phrase_time_limit=4)

                # Recognize speech using Wit.ai
                print("Recognizing speech (using Wit.ai)...")
                text = recognizer.recognize_wit(audio, key=WIT_API_KEY) 
                print(f"Heard: '{text}'")

                if TRIGGER_PHRASE in text.lower():
                    # ... (rest of the script is the same) ...
                    current_time = time.time()
                    if (current_time - last_clip_time) > COOLDOWN_SECONDS:
                        print(f"\n✅ Trigger phrase detected!")
                        print(f"Typing '{CHAT_COMMAND}' and pressing Enter...")
                        pyautogui.typewrite(CHAT_COMMAND)
                        pyautogui.press('enter')
                        last_clip_time = current_time
                        print(f"Clip command sent. On cooldown for {COOLDOWN_SECONDS}s.\n")
                    else:
                        print("Heard trigger, but still on cooldown.")

        except sr.WaitTimeoutError:
            print("No speech detected, listening again...")
        except sr.UnknownValueError:
            print("Wit.ai could not understand audio, listening again.")
        except sr.RequestError as e:
            print(f"Could not request results from Wit.ai; {e}")
            time.sleep(5)
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            break

if __name__ == "__main__":
    main()