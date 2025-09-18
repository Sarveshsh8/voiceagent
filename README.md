# Simple Voice RAG Agent

A simple voice-based Retrieval-Augmented Generation (RAG) agent that can listen to your questions and provide answers using a knowledge base. Now with PDF document support!

## Features

- **Whisper-powered voice input** (speech-to-text)
- RAG system with document retrieval
- **PDF document indexing and search**
- LLM-powered response generation
- **OpenAI TTS voice output** (text-to-speech)
- Text-based interface for testing
- **Persistent FAISS index storage**
- Simple and easy to use

## Setup

### Option 1: Quick Setup (Recommended)
1. Run the setup script:
```bash
./setup_environment.sh
```

### Option 2: Manual Setup
1. Activate the quantum conda environment:
```bash
conda activate quantum
```

2. Install dependencies:
```bash
conda install -c conda-forge SpeechRecognition python-dotenv openai sentence-transformers faiss-cpu -y
pip install pyttsx3 PyPDF2 pyaudio
```

3. Set up your OpenAI API key:
   - The `.env` file is already created with your API key

4. Run the agent:
```bash
python voice_rag_agent.py
```

### Daily Usage
To activate the environment each time you work on this project:
```bash
./activate_env.sh
```

## How it works

1. **Voice Input**: The agent listens to your voice and converts it to text
2. **RAG System**: It searches through a knowledge base to find relevant information
3. **LLM Processing**: Uses OpenAI's GPT to generate a response based on the retrieved context
4. **Voice Output**: Converts the response back to speech

## Usage

### Voice Interface
```bash
python main.py
```
- Uses OpenAI Whisper for speech-to-text
- Uses OpenAI TTS for text-to-speech
- High accuracy and excellent voice quality
- Supports multiple Whisper models and TTS voices
- Speak your questions naturally
- Say "quit", "exit", "stop", or "goodbye" to end the session

### Text Interface (for testing)
```bash
python test.py
```
- Type your questions directly
- Type "quit" to exit

### Index Management
```bash
python manage.py
```
- Check index status
- Rebuild index (when PDFs are updated)
- Test search functionality

### Quick PDF Search Test
```bash
python test_pdf_search.py
```
- Interactive text-based interface for testing PDF search
- Ask questions about your PDF documents

### Whisper Component Testing
```bash
python test_whisper.py
```
- Test Whisper speech-to-text and text-to-speech components
- Try different TTS voices

## PDF Document Support

The agent automatically indexes all PDF files in the `data/` folder with **persistent disk storage**:

1. **Add PDFs**: Place PDF files in the `data/` folder
2. **Automatic Indexing**: The agent will automatically process and index PDFs on first run
3. **Disk Storage**: FAISS index is saved to disk for fast loading on subsequent runs
4. **Smart Chunking**: PDFs are split into overlapping chunks for better retrieval
5. **Source Tracking**: Each result shows which PDF and chunk it came from
6. **Fast Loading**: Subsequent runs load the pre-built index from disk (much faster!)

### Example PDF Queries
- "What medical information is available?"
- "Tell me about patient data"
- "What treatments are mentioned?"
- "Search for diagnosis information"

## Index Management

The system creates three files in the `data/` folder for persistent storage:
- `faiss_index.index` - FAISS vector index
- `faiss_index.docs` - Document text storage
- `faiss_index.embeddings` - Embedding vectors

**When to rebuild the index:**
- After adding new PDF files
- After modifying existing PDFs
- If you encounter any indexing issues

**Performance:**
- First run: Processes PDFs and builds index (slower)
- Subsequent runs: Loads pre-built index from disk (much faster!)

## Project Structure

The project follows a modular architecture:

```
quantumloop/
├── main.py                 # Main entry point
├── test.py                 # Test script entry point
├── manage.py               # Index management entry point
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── .env                   # Environment variables
├── src/                   # Source code
│   ├── core/              # Core configuration
│   │   ├── config.py      # Configuration settings
│   │   └── prompts.py     # All system prompts and messages
│   ├── voice/             # Voice processing
│   │   ├── stt_whisper.py # Speech-to-text (Whisper)
│   │   └── tts_openai.py  # Text-to-speech (OpenAI TTS)
│   ├── llm/               # LLM clients
│   │   └── llm_openai.py  # OpenAI LLM client
│   ├── storage/           # Vector storage
│   │   └── vector_store.py # FAISS vector database
│   ├── utils/             # Utilities
│   │   └── document_processor.py # PDF processing
│   ├── voice_rag_agent.py # Main agent orchestrator
│   ├── test_agent.py      # Text-based testing interface
│   └── manage_index.py    # Index management utilities
└── data/                  # PDF documents and index storage
```

## Customization

You can add your own documents to the knowledge base by:
1. **PDFs**: Place them in the `data/` folder and rebuild the index
2. **Text**: Modify the `load_sample_documents()` method in `vector_store.py`
3. **Custom Sources**: Extend the `load_pdf_documents()` method for other file types
4. **Prompts**: Edit `prompts.py` to customize system messages and prompts
