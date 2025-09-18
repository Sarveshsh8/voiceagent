"""
System prompts and templates for the Voice RAG Agent
"""

# LLM System Prompts
RAG_SYSTEM_PROMPT = """You are a helpful AI assistant that answers questions based on provided context. 
You should provide clear, accurate, and helpful responses based on the information given to you.
If the context doesn't contain enough information to answer the question, politely say so."""

RAG_USER_PROMPT_TEMPLATE = """Based on the following context, please answer the user's question in a simple way.

Context:
{context}

User Question: {query}

Please provide a clear and helpful answer based on the context provided. If the context doesn't contain enough information to answer the question, say so politely."""

# Voice Agent Messages
WELCOME_MESSAGE = "Hello! I am your voice RAG agent. How can I help you today?"
GOODBYE_MESSAGE = "Goodbye!"

# Exit Commands
EXIT_COMMANDS = ["quit", "exit", "stop", "goodbye"]

# Configuration Messages
INITIALIZATION_MESSAGE = "Initializing Voice RAG Agent..."
INITIALIZATION_SUCCESS = "Voice RAG Agent initialized successfully!"
STT_INITIALIZATION = "Loading Whisper model: {model_name}"
STT_SUCCESS = "Whisper STT initialized successfully!"
TTS_INITIALIZATION = "Whisper Voice Output initialized with voice: {voice}"
TTS_SUCCESS = "Whisper TTS initialized successfully!"

# Processing Messages
LISTENING_MESSAGE = "Listening for {duration} seconds..."
PROCESSING_MESSAGE = "Recording finished. Processing..."
QUERY_PROCESSING = "Processing query: {query}"
TRANSCRIPTION_SUCCESS = "You said: {text}"
AGENT_RESPONSE = "Agent: {text}"

# Error Messages
NO_SPEECH_DETECTED = "No speech detected or transcription failed."
TRANSCRIPTION_ERROR = "Error during Whisper transcription: {error}"
TTS_ERROR = "Error generating or playing Whisper TTS: {error}"
LLM_ERROR = "I'm sorry, I couldn't generate a response at this time."
API_KEY_ERROR = "OpenAI API key not found. Please set OPENAI_API_KEY in your environment."

# Index Management Messages
INDEX_LOADED = "Loaded existing FAISS index with {count} documents"
INDEX_CREATED = "Created and saved new FAISS index with {count} documents"
INDEX_SAVED = "Index saved to {path}"
INDEX_REBUILT = "Index rebuilt with {count} documents"
PDF_PROCESSING = "Processing PDF: {filename}"
PDF_CHUNKS_ADDED = "Added {count} chunks from {filename} to knowledge base"
TOTAL_DOCUMENTS = "Total documents in knowledge base: {count}"
