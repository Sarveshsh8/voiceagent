# Voice RAG Agent

A sophisticated voice-based Retrieval-Augmented Generation (RAG) agent with LangChain FAISS, Whisper STT, OpenAI TTS, and YAML configuration. Features modular architecture for document processing and intelligent voice interactions.

## Features

- **Whisper-powered voice input** (speech-to-text)
- **LangChain FAISS vector store** with metadata filtering
- **PDF document indexing and search**
- **LLM-powered response generation**
- **OpenAI TTS voice output** (text-to-speech)
- **YAML configuration** for easy parameter tuning
- **Modular architecture** with separate components
- **Persistent vector storage**
- **Advanced similarity search** with filtering
- Text-based interface for testing

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Set up your OpenAI API key:**
```bash
# Create .env file with your API key
echo "OPENAI_API_KEY=your_api_key_here" > .env
```

3. **Run the voice agent:**
```bash
python main.py
```

## Configuration

The system uses `config.yaml` for easy customization:

```yaml
# Document Processing Settings
document_processing:
  chunk_size: 300          # Size of text chunks for embedding
  chunk_overlap: 50        # Overlap between chunks
  max_chunks_per_document: 50

# Voice Settings
voice:
  whisper_model: "base"    # tiny, base, small, medium, large
  tts_voice: "alloy"       # alloy, echo, fable, onyx, nova, shimmer
  recording_duration: 5

# LLM Settings
llm:
  model: "gpt-4"
  max_tokens: 200
  temperature: 0.1
```

## Usage

### Voice Interface
```bash
python main.py
```
- Uses OpenAI Whisper for speech-to-text
- Uses OpenAI TTS for text-to-speech
- High accuracy and excellent voice quality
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

### Advanced Search Testing
```bash
python test_search.py
```
- Test LangChain similarity search with metadata filtering
- Example: Filter by source file or file type

## PDF Document Support

The agent automatically indexes all PDF files in the `data/` folder:

1. **Add PDFs**: Place PDF files in the `data/` folder
2. **Automatic Indexing**: The agent processes and indexes PDFs on first run
3. **Persistent Storage**: LangChain FAISS index saved to disk
4. **Smart Chunking**: PDFs split into overlapping chunks for better retrieval
5. **Metadata Tracking**: Each result shows source file and chunk information

### Example PDF Queries
- "What medical information is available?"
- "Tell me about patient data"
- "What treatments are mentioned?"
- "Search for diagnosis information"

## Project Structure

```
voiceagent/
├── main.py                 # Main entry point
├── test.py                 # Test script entry point
├── manage.py               # Index management entry point
├── config.yaml             # YAML configuration
├── requirements.txt        # Dependencies
├── README.md              # Documentation
├── .env                   # Environment variables
├── src/                   # Source code
│   ├── core/              # Core configuration
│   │   ├── config.py      # Configuration loader
│   │   └── prompts.py     # System prompts and messages
│   ├── voice/             # Voice processing
│   │   ├── stt_whisper.py # Speech-to-text (Whisper)
│   │   └── tts_openai.py  # Text-to-speech (OpenAI TTS)
│   ├── llm/               # LLM clients
│   │   └── llm_openai.py  # OpenAI LLM client
│   ├── storage/           # Vector storage
│   │   └── vector_store.py # LangChain FAISS vector database
│   ├── utils/             # Utilities
│   │   └── document_processor.py # PDF processing
│   ├── voice_rag_agent.py # Main agent orchestrator
│   ├── test_agent.py      # Text-based testing interface
│   └── manage_index.py    # Index management utilities
└── data/                  # PDF documents and index storage
```

## Advanced Features

### LangChain Integration
- Uses `langchain_community.vectorstores.FAISS`
- Advanced similarity search with metadata filtering
- Built-in document management and retrieval

### YAML Configuration
- Easy parameter tuning without code changes
- Comprehensive configuration options
- Hot-reload support (restart required)

### Metadata Filtering
```python
# Search with metadata filter
results = vector_store.similarity_search(
    "medical information", 
    k=2, 
    filter={"source": "medicaldata.pdf"}
)
```

## Customization

1. **PDFs**: Place them in the `data/` folder and rebuild the index
2. **Configuration**: Edit `config.yaml` for parameter tuning
3. **Prompts**: Edit `src/core/prompts.py` for system messages
4. **Models**: Change embedding model or LLM in `config.yaml`

## Requirements

- Python 3.8+
- OpenAI API key
- Microphone permissions
- Internet connection for model downloads

## License

This project is open source and available under the MIT License.
