#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Quick test script to verify the research agent works correctly."""

import os
import sys

# Set the API key (replace with your actual key)
api_key=os.getenv("GROQ_API_KEY")
try:
    from research_agent import run_agent
    
    print("✅ Imports successful!\n")
    
    # Test 1: Semantic Scholar query
    print("=" * 70)
    print("TEST 1: Semantic Scholar Query")
    print("=" * 70)
    result1 = run_agent("What are the latest research papers on transformers in NLP?", verbose=True)
    print("\n✅ Test 1 passed!\n")
    
    # Test 2: Wikipedia query
    print("=" * 70)
    print("TEST 2: Wikipedia Query")
    print("=" * 70)
    result2 = run_agent("What is the attention mechanism in neural networks?", verbose=True)
    print("\n✅ Test 2 passed!\n")
    
    # Test 3: General knowledge query
    print("=" * 70)
    print("TEST 3: General Knowledge Query")
    print("=" * 70)
    result3 = run_agent("What is the capital of France?", verbose=True)
    print("\n✅ Test 3 passed!\n")
    
    print("\n" + "=" * 70)
    print("🎉 ALL TESTS PASSED!")
    print("=" * 70)
    print("\nYou can now run: streamlit run main.py")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
