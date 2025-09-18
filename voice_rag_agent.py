#!/usr/bin/env python3

"""
Voice RAG Agent
Main orchestrator for the voice-based RAG system
Uses Whisper for speech-to-text and OpenAI TTS for text-to-speech
"""

from src.voice.stt_whisper import WhisperSTT
from src.voice.tts_openai import OpenAITTS
from src.storage.vector_store import VectorStore
from src.llm.llm_openai import OpenAIClient
from src.core.prompts import INITIALIZATION_MESSAGE, INITIALIZATION_SUCCESS, WELCOME_MESSAGE, GOODBYE_MESSAGE, EXIT_COMMANDS, QUERY_PROCESSING
from src.core.config import WHISPER_MODEL, TTS_VOICE, RECORDING_DURATION
import time

class VoiceRAGAgent:
    def __init__(self, whisper_model=None, tts_voice=None):
        # Use config values if not provided
        whisper_model = whisper_model or WHISPER_MODEL
        tts_voice = tts_voice or TTS_VOICE
        
        # Initialize components
        self.voice_input = WhisperSTT(model_size=whisper_model)
        self.voice_output = OpenAITTS(voice=tts_voice)
        self.rag_system = VectorStore()
        self.llm_client = OpenAIClient()
    
    def process_query(self, query: str) -> str:
        """Process a text query through the RAG system"""
        
        # Get relevant context from RAG system
        context = self.rag_system.get_context(query)
        
        if not context:
            return "I couldn't find any relevant information in the knowledge base for your query."
        
        # Generate response using LLM
        response = self.llm_client.generate_response(query, context)
        
        return response
    
    def run(self):
        """Main loop for the Whisper voice RAG agent"""
        self.voice_output.speak(WELCOME_MESSAGE)
        
        print("\n" + "="*60)
        print("VOICE RAG AGENT")
        print("="*60)
        print("Speak your questions naturally!")
        print("Say 'quit', 'exit', or 'stop' to end the session")
        print("="*60)
        
        while True:
            try:
                # Listen for voice input
                query = self.voice_input.listen(duration=RECORDING_DURATION)
                
                if query:
                    # Check for exit commands
                    if query.lower() in EXIT_COMMANDS:
                        self.voice_output.speak(GOODBYE_MESSAGE)
                        break
                    
                    # Process the query
                    response = self.process_query(query)
                    
                    # Speak the response
                    self.voice_output.speak(response)
                
                # Small delay to prevent high CPU usage
                time.sleep(0.1)
                
            except KeyboardInterrupt:
                self.voice_output.speak(GOODBYE_MESSAGE)
                break
            except Exception as e:
                self.voice_output.speak("Sorry, I encountered an error. Please try again.")

def main():
    """Main function to run the agent"""
    # Parameters are now loaded from config.yaml
    try:
        agent = VoiceRAGAgent()
        agent.run()
    except Exception as e:
        print(f"Failed to initialize agent: {e}")
        print("Make sure you have:")
        print("1. OpenAI API key set in .env file")
        print("2. Internet connection for Whisper model download")
        print("3. Microphone permissions")

if __name__ == "__main__":
    main()
