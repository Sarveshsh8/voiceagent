#!/usr/bin/env python3

"""
Index management script for the Voice RAG Agent
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from manage_index import main

if __name__ == "__main__":
    main()
