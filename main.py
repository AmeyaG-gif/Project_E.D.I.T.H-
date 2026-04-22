import sys
import re
import os
import threading
import time
import cv2
import warnings
import speech_recognition as sr
from dotenv import load_dotenv

# Suppress deprecation warnings from generativeai and pygame to keep the terminal clean
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", category=UserWarning)

import google.generativeai as genai

from identity import EdithIdentity
from tts_utils import TTSHandler
from memory_manager import MemoryManager

# Global state
is_activated = False
chat_session = None
tts = None
memory = None
identity = None

def setup_gemini(identity):
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("Error: GEMINI_API_KEY is missing in .env file. Please add it and restart.")
        sys.exit(1)
        
    genai.configure(api_key=api_key)
    
    generation_config = {
        "temperature": 0.7,
        "top_p": 0.95,
        "top_k": 40,
        "max_output_tokens": 8192,
    }
    
    model = genai.GenerativeModel(
        model_name="gemini-1.5-flash",
        generation_config=generation_config,
        system_instruction=identity.get_system_prompt()
    )
    
    return model.start_chat(history=[])

def handle_gemini_response(prompt_text):
    global is_activated
    try:
        response = chat_session.send_message(prompt_text)
        gemini_text = response.text
        
        # Check if Gemini outputted a System Control code
        control_match = re.search(r'(CMD_OPEN:\w+)', gemini_text)
        
        if control_match:
            cmd = control_match.group(1)
            # Remove the command from the spoken text
            gemini_text = gemini_text.replace(cmd, "").strip()
            tts.speak(gemini_text)
            print(cmd)
        else:
            tts.speak(gemini_text)
            
        if "offline" in gemini_text.lower() or "signing off" in gemini_text.lower():
            is_activated = False
            
    except Exception as e:
        import traceback
        print(f"\n[ERROR in handle_gemini_response]")
        traceback.print_exc()

def listening_thread():
    global is_activated
    r = sr.Recognizer()
    
    print("Microphone initialized. Waiting for wake-word 'Hey E.D.I.T.H.'...")
    
    with sr.Microphone() as source:
        print("Calibrating microphone sensitivity...")
        r.adjust_for_ambient_noise(source, duration=1)
        r.dynamic_energy_threshold = False
        r.energy_threshold = 150  # Extremely sensitive to pick up quiet voices
        print("Calibration complete. Please speak now!")
        
        while True:
            try:
                # Use timeout to prevent freezing the logic
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                text = r.recognize_google(audio).lower()
                print(f"Heard: {text}")
                
                if not is_activated:
                    if any(word in text for word in ["hey edith", "hey edit", "edith", "edit"]):
                        print("Wake-word detected! Activating HUD...")
                        is_activated = True
                        context_prompt = "I have just activated you via wake-word and clap. The holographic video HUD interface has launched. Greet me and acknowledge this synchronization."
                        handle_gemini_response(context_prompt)
                    else:
                        print(f"Ignored (Waiting for wake-word 'Edith'): {text}")
                else:
                    if "bye edith" in text or "bye edit" in text:
                        print("Deactivation command detected.")
                        handle_gemini_response("I just said 'Bye E.D.I.T.H.' and clapped twice. Please sign off.")
                    else:
                        memory.add_context(text)
                        context_prompt = f"Recent Context: {memory.get_context()}\nCurrent User Input: {text}"
                        handle_gemini_response(context_prompt)
                        
            except sr.WaitTimeoutError:
                print("...still listening for wake-word...")
                pass
            except sr.UnknownValueError:
                print("[Audio captured but couldn't understand what was said]")
                pass
            except Exception as e:
                print(f"[Microphone Error]: {e}")
                pass

def main():
    global chat_session, tts, memory, identity
    
    identity = EdithIdentity()
    tts = TTSHandler()
    memory = MemoryManager()
    chat_session = setup_gemini(identity)

    # Start listening thread
    listener = threading.Thread(target=listening_thread, daemon=True)
    listener.start()

    # Main Thread: Video HUD Interface
    cap = None
    window_name = 'E.D.I.T.H. HUD'
    video_path = 'edith_vfx.mp4'

    print("System backend running. Ready for activation.")

    try:
        while True:
            if is_activated:
                if cap is None:
                    if not os.path.exists(video_path):
                        print(f"WARNING: Video file '{video_path}' not found! HUD cannot be displayed.")
                        # Provide a blank frame just to keep the window alive if file is missing
                        frame = 255 * (cv2.UMat(480, 640, cv2.CV_8UC3).get() * 0)
                        cv2.imshow(window_name, frame)
                    else:
                        cap = cv2.VideoCapture(video_path)
                        cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
                
                if cap is not None and cap.isOpened():
                    ret, frame = cap.read()
                    if not ret:
                        # Loop video
                        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                        continue
                    cv2.imshow(window_name, frame)
            else:
                if cap is not None:
                    cap.release()
                    cap = None
                    try:
                        cv2.destroyWindow(window_name)
                    except:
                        pass

            # waitKey is required for cv2 to process GUI events
            if cv2.waitKey(30) & 0xFF == ord('q'):
                break
    except KeyboardInterrupt:
        print("\nShutdown sequence initiated by user (Ctrl+C).")

    if cap is not None:
        cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
