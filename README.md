# E.D.I.T.H. - Tactical AI Companion

E.D.I.T.H. is an advanced, highly sophisticated tactical AI companion built in Python. Designed to run as a background assistant with a visually immersive holographic HUD, E.D.I.T.H. utilizes the Google Gemini API for intelligent conversation, edge-tts for high-fidelity neural voice generation, and OpenCV for a dynamic graphical interface.

## Features

- **Voice Activation:** Constantly listens in the background. Simply say **"Hey Edith"** to wake her up.
- **Holographic Video HUD:** Upon activation, a seamless video interface loop (`edith_vfx.mp4`) launches instantly via OpenCV to simulate a high-tech tactical display.
- **Neural TTS:** Uses `edge-tts` (Sonia Neural voice) for sophisticated, precise, and professional audio output.
- **Dynamic AI Intelligence:** Powered by `gemini-1.5-flash`, the assistant maintains conversation history and strict persona directives (e.g., maintaining academic discipline and strictly Amazon-focused business strategies).
- **System Control parsing:** Generates specialized text codes (like `CMD_OPEN:CHROME`) that can be used to interface with the host operating system.
- **Multithreaded Architecture:** The audio listening loop and the video GUI run in separate threads, ensuring the UI never freezes while the AI processes audio or network requests.

## Setup & Installation

### 1. Install Dependencies
Make sure you have Python 3.10+ installed. Install the required libraries using pip:

```powershell
pip install google-generativeai python-dotenv edge-tts pygame speechrecognition opencv-python pyaudio
```

### 2. Configuration
Create a `.env` file in the root directory and add your Google Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

*(Get your API key from [Google AI Studio](https://aistudio.google.com/))*

### 3. Add the Video Asset
Place your looping video asset named `edith_vfx.mp4` into the root directory of the project. If this file is missing, the HUD will display a blank screen upon activation.

## Usage

Run the main script from your terminal:

```powershell
python main.py
```

1. Wait for the console to print `Calibration complete. Please speak now!`.
2. Say **"Hey Edith"**.
3. The OpenCV HUD will launch, and E.D.I.T.H. will greet you.
4. To deactivate, say **"Bye E.D.I.T.H."**.

## Core Directives

E.D.I.T.H. is programmed with specific directives tailored for her commanding officer:
- **Academic Discipline:** Firmly reminds the user to focus on Data Science and NIOS 12th Grade studies when distractions are detected.
- **Aniverse Garage Business:** Exclusively optimizes strategies for the Amazon Affiliate program.

---
*Created for Captain Ameya.*