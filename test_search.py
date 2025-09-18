#!/usr/bin/env python3

"""
Test script to demonstrate the improved similarity search functionality
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from storage.vector_store import VectorStore

def main():
    print("=== Testing LangChain-based Similarity Search ===")
    
    # Initialize vector store
    vector_store = VectorStore()
    
    print(f"Loaded index with {len(vector_store.documents)} documents")
    
    # Test basic similarity search
    print("\n1. Basic similarity search:")
    results = vector_store.similarity_search("medical information", k=2)
    for i, res in enumerate(results, 1):
        print(f"* {res['page_content'][:100]}... [{res['metadata']}]")
    
    # Test search with similarity scores
    print("\n2. Search with similarity scores:")
    results = vector_store.similarity_search_with_score("medical information", k=2)
    for i, res in enumerate(results, 1):
        print(f"* {res['page_content'][:100]}... [{res['metadata']}] (Score: {res['similarity']:.3f})")
    
    # Test search with metadata filter
    print("\n3. Search with metadata filter (file_type):")
    results = vector_store.similarity_search(
        "medical information", 
        k=2, 
        filter={"file_type": "pdf"}
    )
    for i, res in enumerate(results, 1):
        print(f"* {res['page_content'][:100]}... [{res['metadata']}]")
    
    # Test search with specific source filter
    print("\n4. Search with specific source filter:")
    results = vector_store.similarity_search(
        "medical information", 
        k=2, 
        filter={"source": "medicaldata.pdf"}
    )
    for i, res in enumerate(results, 1):
        print(f"* {res['page_content'][:100]}... [{res['metadata']}]")

if __name__ == "__main__":
    main()
