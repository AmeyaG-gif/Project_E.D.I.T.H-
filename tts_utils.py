import re
import asyncio
import edge_tts
import pygame
import os

class TTSHandler:
    def __init__(self, voice="en-GB-SoniaNeural"):
        self.voice = voice
        self.output_file = "output.mp3"
        pygame.mixer.init()

    def clean_text(self, text):
        # Strictly forbidden: markdown formatting (bold, italics, etc.)
        text = re.sub(r'[*_`#~\[\]()]', '', text)
        
        # Remove any leading/trailing whitespace and redundant spaces
        text = re.sub(r'\s+', ' ', text).strip()
        
        # Spell out common symbols for clear speech
        text = text.replace("&", " and ")
        text = text.replace("@", " at ")
        text = text.replace("%", " percent ")
        
        return text

    async def _generate_audio(self, text):
        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(self.output_file)

    def speak(self, text):
        cleaned_text = self.clean_text(text)
        print(f"E.D.I.T.H. > {cleaned_text}")
        
        # Run async generation in a synchronous wrapper
        asyncio.run(self._generate_audio(cleaned_text))
        
        # Play the audio
        pygame.mixer.music.load(self.output_file)
        pygame.mixer.music.play()
        
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        
        pygame.mixer.music.unload()
        if os.path.exists(self.output_file):
            os.remove(self.output_file)

class TTSCleaner:
    # Retained for compatibility or renamed if needed, but let's use TTSHandler as primary
    def clean(self, text):
        return re.sub(r'[*_`#~]', '', text).strip()
