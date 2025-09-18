import PyPDF2
import os
from typing import List
from src.core.config import CHUNK_SIZE, CHUNK_OVERLAP, MAX_CHUNKS_PER_DOCUMENT

class DocumentProcessor:
    def __init__(self, chunk_size: int = None, chunk_overlap: int = None):
        self.chunk_size = chunk_size or CHUNK_SIZE
        self.chunk_overlap = chunk_overlap or CHUNK_OVERLAP
        self.max_chunks = MAX_CHUNKS_PER_DOCUMENT
    
    def extract_text_from_pdf(self, pdf_path: str) -> str:
        """Extract text from a PDF file"""
        try:
            with open(pdf_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                
                # Extract text from all pages
                for page_num in range(len(pdf_reader.pages)):
                    page = pdf_reader.pages[page_num]
                    text += page.extract_text() + "\n"
                
                return text.strip()
        except Exception as e:
            return ""
    
    def chunk_text(self, text: str, chunk_size: int = None, overlap: int = None) -> List[str]:
        """Split text into overlapping chunks for better retrieval"""
        if not text:
            return []
        
        chunk_size = chunk_size or self.chunk_size
        overlap = overlap or self.chunk_overlap
        
        words = text.split()
        chunks = []
        
        for i in range(0, len(words), chunk_size - overlap):
            chunk = " ".join(words[i:i + chunk_size])
            if chunk.strip():
                chunks.append(chunk.strip())
            
            # Limit number of chunks per document
            if len(chunks) >= self.max_chunks:
                break
        
        return chunks
    
    def process_pdf(self, pdf_path: str, chunk_size: int = None) -> List[str]:
        """Process a PDF file and return text chunks"""
        # Extract text from PDF
        text = self.extract_text_from_pdf(pdf_path)
        
        if not text:
            return []
        
        # Split into chunks
        chunks = self.chunk_text(text, chunk_size)
        
        return chunks
