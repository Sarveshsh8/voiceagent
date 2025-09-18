"""
LangChain-based Vector Store
Uses LangChain's FAISS implementation for robust vector storage and retrieval
"""

import os
import pickle
from typing import List, Dict, Optional
from langchain_community.vectorstores import FAISS
from langchain_community.docstore.in_memory import InMemoryDocstore
from langchain.schema import Document
from langchain.embeddings.base import Embeddings
from sentence_transformers import SentenceTransformer
from src.utils.document_processor import DocumentProcessor
from src.core.config import EMBEDDING_MODEL, INDEX_PATH, DATA_FOLDER

class SentenceTransformerEmbeddings(Embeddings):
    """Wrapper to make SentenceTransformer compatible with LangChain"""
    
    def __init__(self, model_name: str = 'all-MiniLM-L6-v2'):
        self.model = SentenceTransformer(model_name)
    
    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Embed a list of documents"""
        embeddings = self.model.encode(texts)
        return embeddings.tolist()
    
    def embed_query(self, text: str) -> List[float]:
        """Embed a single query"""
        embedding = self.model.encode([text])
        return embedding[0].tolist()

class VectorStore:
    def __init__(self, index_path=None):
        # Initialize the embedding model (LangChain compatible)
        self.embedding_model = SentenceTransformerEmbeddings(EMBEDDING_MODEL)
        
        # Store index path
        self.index_path = index_path or INDEX_PATH
        
        # Initialize document processor
        self.document_processor = DocumentProcessor()
        
        # Try to load existing index, otherwise create new one
        if self.load_index_from_disk():
            pass
        else:
            # Create new FAISS vector store
            self.vector_store = FAISS.from_texts(
                texts=[""],  # Start with empty text
                embedding=self.embedding_model,
                metadatas=[{}]
            )
            # Remove the empty document
            self.vector_store.delete([self.vector_store.index_to_docstore_id[0]])
            
            # Load PDF documents from data folder
            self.load_pdf_documents()
            
            # Save the index after loading documents
            self.save_index_to_disk()
    
    def load_pdf_documents(self):
        """Load PDF documents from the data folder"""
        if not os.path.exists(DATA_FOLDER):
            return
        
        pdf_files = [f for f in os.listdir(DATA_FOLDER) if f.lower().endswith('.pdf')]
        
        if not pdf_files:
            return
        
        for pdf_file in pdf_files:
            pdf_path = os.path.join(DATA_FOLDER, pdf_file)
            
            # Process PDF and get text chunks
            chunks = self.document_processor.process_pdf(pdf_path)
            
            # Add each chunk to the knowledge base
            for i, chunk in enumerate(chunks):
                # Create metadata for the chunk
                metadata = {
                    "source": pdf_file,
                    "chunk_id": i + 1,
                    "total_chunks": len(chunks),
                    "file_type": "pdf"
                }
                
                # Add document to vector store
                self.vector_store.add_texts(
                    texts=[chunk],
                    metadatas=[metadata]
                )
    
    def add_document(self, text: str, metadata: Dict = None):
        """Add a new document to the knowledge base"""
        if metadata is None:
            metadata = {}
        
        self.vector_store.add_texts(
            texts=[text],
            metadatas=[metadata]
        )
    
    def similarity_search(self, query: str, k: int = 3, filter: Dict = None) -> List[Dict]:
        """Advanced similarity search with metadata filtering"""
        # Perform similarity search
        docs = self.vector_store.similarity_search(
            query=query,
            k=5,  # Get more results to filter
            filter=filter
        )
        
        # Convert to our format
        results = []
        for doc in docs:
            result = {
                'page_content': doc.page_content,
                'metadata': doc.metadata,
                'similarity': 0.0  # LangChain doesn't return similarity scores by default
            }
            results.append(result)
        
        # Return top k results
        return results[:k]
    
    def similarity_search_with_score(self, query: str, k: int = 3, filter: Dict = None) -> List[Dict]:
        """Similarity search with similarity scores"""
        # Perform similarity search with scores
        docs_with_scores = self.vector_store.similarity_search_with_score(
            query=query,
            k=k * 3,  # Get more results to filter
            filter=filter
        )
        
        # Convert to our format
        results = []
        for doc, score in docs_with_scores:
            result = {
                'page_content': doc.page_content,
                'metadata': doc.metadata,
                'similarity': float(score)
            }
            results.append(result)
        
        # Return top k results
        return results[:k]
    
    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """Legacy search method for backward compatibility"""
        results = self.similarity_search(query, k=top_k)
        # Convert to old format
        formatted_results = []
        for i, result in enumerate(results):
            formatted_results.append({
                'document': result['page_content'],
                'similarity': result['similarity'],
                'rank': i + 1
            })
        return formatted_results
    
    def get_context(self, query: str, top_k: int = 5) -> str:
        """Get relevant context for a query"""
        results = self.search(query, top_k)
        context = "\n\n".join([result['document'] for result in results])
        return context
    
    def save_index_to_disk(self):
        """Save the FAISS index to disk"""
        try:
            # Create data directory if it doesn't exist
            os.makedirs(os.path.dirname(self.index_path), exist_ok=True)
            
            # Save using LangChain's save method
            self.vector_store.save_local(self.index_path)
            return True
        except Exception as e:
            return False
    
    def load_index_from_disk(self):
        """Load the FAISS index from disk"""
        try:
            # Check if index directory exists
            if not os.path.exists(self.index_path):
                return False
            
            # Load using LangChain's load method
            self.vector_store = FAISS.load_local(
                self.index_path,
                embeddings=self.embedding_model,
                allow_dangerous_deserialization=True
            )
            return True
        except Exception as e:
            return False
    
    def rebuild_index(self):
        """Rebuild the index from scratch (useful when PDFs are updated)"""
        # Remove existing index directory
        try:
            if os.path.exists(self.index_path):
                import shutil
                shutil.rmtree(self.index_path)
        except Exception as e:
            pass
        
        # Create new FAISS vector store
        self.vector_store = FAISS.from_texts(
            texts=[""],  # Start with empty text
            embedding=self.embedding_model,
            metadatas=[{}]
        )
        # Remove the empty document
        self.vector_store.delete([self.vector_store.index_to_docstore_id[0]])
        
        # Reload PDF documents
        self.load_pdf_documents()
        
        # Save new index
        self.save_index_to_disk()
    
    @property
    def documents(self):
        """Get all documents for backward compatibility"""
        return [doc.page_content for doc in self.vector_store.docstore._dict.values()]