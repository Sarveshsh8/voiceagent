#!/usr/bin/env python3

"""
Main entry point for the Voice RAG Agent
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from voice_rag_agent import VoiceRAGAgent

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
