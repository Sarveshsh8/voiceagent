import os
import yaml
from dotenv import load_dotenv
from typing import Dict, Any

# Load environment variables
load_dotenv()

# Load YAML configuration
def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file"""
    try:
        with open(config_path, 'r') as file:
            config = yaml.safe_load(file)
        return config
    except FileNotFoundError:
        print(f"Warning: Config file {config_path} not found. Using default values.")
        return {}
    except yaml.YAMLError as e:
        print(f"Error parsing YAML config: {e}")
        return {}

# Load configuration
CONFIG = load_config()

# Environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Document processing settings
DOCUMENT_CONFIG = CONFIG.get('document_processing', {})
CHUNK_SIZE = DOCUMENT_CONFIG.get('chunk_size', 500)
CHUNK_OVERLAP = DOCUMENT_CONFIG.get('chunk_overlap', 200)
MAX_CHUNKS_PER_DOCUMENT = DOCUMENT_CONFIG.get('max_chunks_per_document', 50)

# Vector store settings
VECTOR_STORE_CONFIG = CONFIG.get('vector_store', {})
EMBEDDING_MODEL = VECTOR_STORE_CONFIG.get('embedding_model', 'all-MiniLM-L6-v2')
INDEX_PATH = VECTOR_STORE_CONFIG.get('index_path', 'data/faiss_index')
SIMILARITY_THRESHOLD = VECTOR_STORE_CONFIG.get('similarity_threshold', 0.7)
MAX_RESULTS = VECTOR_STORE_CONFIG.get('max_results', 5)

# Search settings
SEARCH_CONFIG = CONFIG.get('search', {})
DEFAULT_TOP_K = SEARCH_CONFIG.get('default_top_k', 3)
MAX_SEARCH_RESULTS = SEARCH_CONFIG.get('max_search_results', 10)
ENABLE_METADATA_FILTERING = SEARCH_CONFIG.get('enable_metadata_filtering', True)

# Voice settings
VOICE_CONFIG = CONFIG.get('voice', {})
WHISPER_MODEL = VOICE_CONFIG.get('whisper_model', 'base')
TTS_VOICE = VOICE_CONFIG.get('tts_voice', 'alloy')
RECORDING_DURATION = VOICE_CONFIG.get('recording_duration', 5)
MAX_RECORDING_DURATION = VOICE_CONFIG.get('max_recording_duration', 10)

# LLM settings
LLM_CONFIG = CONFIG.get('llm', {})
LLM_MODEL = LLM_CONFIG.get('model', 'gpt-4')
MAX_TOKENS = LLM_CONFIG.get('max_tokens', 200)
TEMPERATURE = LLM_CONFIG.get('temperature', 0.1)
SYSTEM_PROMPT = LLM_CONFIG.get('system_prompt', 'You are a helpful AI assistant that answers questions based on provided context.')

# File processing settings
FILE_CONFIG = CONFIG.get('file_processing', {})
SUPPORTED_FORMATS = FILE_CONFIG.get('supported_formats', ['pdf'])
DATA_FOLDER = FILE_CONFIG.get('data_folder', 'data')
AUTO_PROCESS_NEW_FILES = FILE_CONFIG.get('auto_process_new_files', True)

# Legacy settings for backward compatibility
VOICE_RATE = 150  # Speed of speech
VOICE_VOLUME = 0.8  # Volume level (0.0 to 1.0)
TOP_K_RESULTS = DEFAULT_TOP_K  # Number of relevant documents to retrieve
