#!/usr/bin/env python3

"""
Simple script to test PDF search functionality
"""

from src.storage.vector_store import VectorStore
from src.llm.llm_openai import OpenAIClient

def main():
    # Initialize RAG system (loads from disk)
    rag = VectorStore()
    llm = OpenAIClient()
    
    print("Ready! Type your questions about the documents.")
    print("Type 'quit' to exit.\n")
    
    while True:
        try:
            query = input("Your question: ").strip()
            
            if query.lower() in ['quit', 'exit', 'q']:
                break
            
            if not query:
                continue
            
            # Get context from RAG
            context = rag.get_context(query)
            
            if context:
            # Generate response using LLM
                response = llm.generate_response(query, context)
                print(f"Answer: {response}\n")
            else:
                print("No relevant information found in the PDF.\n")
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Error: {e}\n")

if __name__ == "__main__":
    main()
