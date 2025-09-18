#!/usr/bin/env python3

"""
Script to manage FAISS index - rebuild, check status, etc.
"""

import os
from src.storage.vector_store import VectorStore

def check_index_status():
    """Check if index files exist and their status"""
    index_path = "data/faiss_index"
    
    print("=== LangChain FAISS Index Status ===")
    
    if os.path.exists(index_path):
        # Check for LangChain FAISS files
        files = {
            "Index": f"{index_path}/index.faiss",
            "Pkl": f"{index_path}/index.pkl"
        }
        
        all_exist = True
        for name, file_path in files.items():
            if os.path.exists(file_path):
                size = os.path.getsize(file_path)
                print(f"✓ {name}: {file_path} ({size:,} bytes)")
            else:
                print(f"✗ {name}: {file_path} (not found)")
                all_exist = False
        
        if all_exist:
            print("\n✓ Complete index found - will load from disk")
        else:
            print("\n✗ Incomplete index - will rebuild from PDFs")
    else:
        print(f"✗ Index directory not found: {index_path}")
        print("Run 'rebuild' to create the index.")

def rebuild_index():
    """Rebuild the FAISS index from scratch"""
    print("=== Rebuilding FAISS Index ===")
    try:
        rag = VectorStore()
        rag.rebuild_index()
        print("✓ Index rebuilt successfully!")
    except Exception as e:
        print(f"✗ Error rebuilding index: {e}")

def test_index():
    """Test the current index"""
    print("=== Testing FAISS Index ===")
    try:
        rag = VectorStore()
        print(f"✓ Index loaded with {len(rag.documents)} documents")
        
        # Test search
        test_query = "medical information"
        results = rag.search(test_query, top_k=3)
        print(f"✓ Search test successful - found {len(results)} results for '{test_query}'")
        
        if results:
            print("Sample result:")
            print(f"  {results[0]['document'][:100]}...")
            
    except Exception as e:
        print(f"✗ Error testing index: {e}")

def main():
    print("=== LangChain FAISS Index Manager ===")
    print("1. Check index status")
    print("2. Rebuild index")
    print("3. Test index")
    print("4. Exit")
    
    while True:
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            check_index_status()
        
        elif choice == "2":
            rebuild_index()
        
        elif choice == "3":
            test_index()
        
        elif choice == "4":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    main()
