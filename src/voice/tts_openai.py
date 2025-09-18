"""
OpenAI Text-to-Speech (TTS) Module
Uses OpenAI's TTS API for high-quality voice synthesis
"""

import openai
import pygame
import tempfile
import os
from src.core.config import OPENAI_API_KEY
from src.core.prompts import TTS_INITIALIZATION, TTS_SUCCESS, AGENT_RESPONSE, TTS_ERROR, API_KEY_ERROR

class OpenAITTS:
    def __init__(self, voice="alloy"):
        """
        Initialize Whisper-based voice output using OpenAI TTS
        
        Args:
            voice: Voice to use ("alloy", "echo", "fable", "onyx", "nova", "shimmer")
        """
        if not OPENAI_API_KEY:
            raise ValueError(API_KEY_ERROR)
        
        self.client = openai.OpenAI(api_key=OPENAI_API_KEY)
        self.voice = voice
        
        # Initialize pygame mixer for audio playback (only if not already initialized)
        if not pygame.mixer.get_init():
            pygame.mixer.init()
    
    def speak(self, text: str):
        """
        Convert text to speech and play it
        
        Args:
            text: Text to convert to speech
        """
        try:
            
            # Generate speech using OpenAI TTS
            response = self.client.audio.speech.create(
                model="tts-1",  # or "tts-1-hd" for higher quality
                voice=self.voice,
                input=text
            )
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_file:
                temp_file.write(response.content)
                temp_file_path = temp_file.name
            
            # Play the audio
            self._play_audio(temp_file_path)
            
            # Clean up temporary file
            os.unlink(temp_file_path)
            
        except Exception as e:
                # Fallback to text output
            print(AGENT_RESPONSE.format(text=text))
    
    def _play_audio(self, audio_file_path: str):
        """
        Play audio file using pygame
        
        Args:
            audio_file_path: Path to audio file
        """
        try:
            # Load and play audio
            pygame.mixer.music.load(audio_file_path)
            pygame.mixer.music.play()
            
            # Wait for playback to finish
            while pygame.mixer.music.get_busy():
                pygame.time.wait(100)
                
        except Exception as e:
            pass
    
    def save_speech_to_file(self, text: str, output_path: str):
        """
        Convert text to speech and save to file
        
        Args:
            text: Text to convert to speech
            output_path: Path to save the audio file
        """
        try:
            # Generate speech using OpenAI TTS
            response = self.client.audio.speech.create(
                model="tts-1",
                voice=self.voice,
                input=text
            )
            
            # Save to file
            with open(output_path, 'wb') as f:
                f.write(response.content)
            
                
        except Exception as e:
            pass
    
    def get_available_voices(self):
        """
        Get list of available voices
        
        Returns:
            List of available voice names
        """
        return ["alloy", "echo", "fable", "onyx", "nova", "shimmer"]
    
    def set_voice(self, voice: str):
        """
        Change the voice
        
        Args:
            voice: Voice name to use
        """
        if voice in self.get_available_voices():
            self.voice = voice
