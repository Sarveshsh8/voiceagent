#!/usr/bin/env python3

"""
Example script showing how to use the YAML configuration
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from core.config import CONFIG, CHUNK_SIZE, WHISPER_MODEL, TTS_VOICE

def main():
    print("=== YAML Configuration Example ===")
    print()
    
    print("Current configuration values:")
    print(f"Chunk Size: {CHUNK_SIZE}")
    print(f"Whisper Model: {WHISPER_MODEL}")
    print(f"TTS Voice: {TTS_VOICE}")
    print()
    
    print("Full configuration:")
    import yaml
    print(yaml.dump(CONFIG, default_flow_style=False))
    
    print("\nTo modify these settings:")
    print("1. Edit the config.yaml file")
    print("2. Change the values you want to customize")
    print("3. Restart the application")
    print()
    print("Example changes:")
    print("- Change chunk_size from 500 to 1000 for larger chunks")
    print("- Change whisper_model from 'base' to 'small' for better accuracy")
    print("- Change tts_voice from 'alloy' to 'nova' for different voice")

if __name__ == "__main__":
    main()
