"""
Whisper-based Speech-to-Text (STT) Module
Uses OpenAI's Whisper model for accurate speech recognition
"""

import whisper
import pyaudio
import wave
import tempfile
import os
from typing import Optional
from src.core.prompts import STT_INITIALIZATION, STT_SUCCESS, LISTENING_MESSAGE, PROCESSING_MESSAGE, TRANSCRIPTION_SUCCESS, NO_SPEECH_DETECTED, TRANSCRIPTION_ERROR

class WhisperSTT:
    def __init__(self, model_size="base"):
        """
        Initialize Whisper voice input
        
        Args:
            model_size: Whisper model size ("tiny", "base", "small", "medium", "large")
        """
        self.model = whisper.load_model(model_size)
        
        # Audio recording settings
        self.CHUNK = 1024
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        self.RATE = 16000  # Whisper works best with 16kHz
        self.RECORD_SECONDS = 10  # Maximum recording time
        
        self.audio = pyaudio.PyAudio()
    
    def record_audio(self, duration: int = 5) -> str:
        """
        Record audio from microphone and save to temporary file
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            Path to temporary audio file
        """
        
        # Create temporary file
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        temp_file.close()
        
        # Start recording
        stream = self.audio.open(
            format=self.FORMAT,
            channels=self.CHANNELS,
            rate=self.RATE,
            input=True,
            frames_per_buffer=self.CHUNK
        )
        
        frames = []
        for _ in range(0, int(self.RATE / self.CHUNK * duration)):
            data = stream.read(self.CHUNK)
            frames.append(data)
        
        # Stop recording
        stream.stop_stream()
        stream.close()
        
        # Save to file
        with wave.open(temp_file.name, 'wb') as wf:
            wf.setnchannels(self.CHANNELS)
            wf.setsampwidth(self.audio.get_sample_size(self.FORMAT))
            wf.setframerate(self.RATE)
            wf.writeframes(b''.join(frames))
        
        return temp_file.name
    
    def listen(self, duration: int = 5) -> Optional[str]:
        """
        Listen for voice input and convert to text using Whisper
        
        Args:
            duration: Recording duration in seconds
            
        Returns:
            Transcribed text or None if no speech detected
        """
        try:
                # Record audio
                audio_file = self.record_audio(duration)
                
                # Transcribe with Whisper
                result = self.model.transcribe(audio_file)
                text = result["text"].strip()
                
                # Clean up temporary file
                os.unlink(audio_file)
                
                if text:
                    print(f"You said: {text}")
                    return text
                else:
                    return None
                
        except Exception as e:
            return None
    
    def transcribe_file(self, audio_file_path: str) -> str:
        """
        Transcribe an existing audio file
        
        Args:
            audio_file_path: Path to audio file
            
        Returns:
            Transcribed text
        """
        try:
            result = self.model.transcribe(audio_file_path)
            return result["text"].strip()
        except Exception as e:
            return ""
    
    def __del__(self):
        """Clean up audio resources"""
        if hasattr(self, 'audio'):
            self.audio.terminate()
