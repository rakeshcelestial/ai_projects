#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Detect available Groq models."""

import os
from langchain_groq import ChatGroq

api_key=os.getenv("GROQ_API_KEY")

# List of models to try 
models_to_test = [
    "llama-3.3-70b-versatile",
    "llama-3.2-90b-text", 
    "llama-3.2-70b-text",
    "llama-3.1-405b-reasoning",
    "llama3-70b-8192",
    "llama3-8b-8192",
    "gemma-7b-it",
    "mixtral-8x7b-32768",
]

print("🔍 Testing available Groq models...\n")

available_models = []

for model in models_to_test:
    try:
        llm = ChatGroq(model=model, temperature=0.3, max_tokens=10)
        # Try a simple test
        response = llm.invoke("Say 'OK'")
        print(f"✅ {model:<35} WORKING")
        available_models.append(model)
    except Exception as e:
        error_msg = str(e).lower()
        if "decommissioned" in error_msg or "deprecated" in error_msg or "unavailable" in error_msg:
            print(f"❌ {model:<35} DEPRECATED/DECOMMISSIONED")
        elif "authentication" in error_msg or "api_key" in error_msg or "invalid_api_key" in error_msg:
            print(f"⚠️  {model:<35} API KEY ISSUE")
        else:
            print(f"⚠️  {model:<35} ERROR: {str(e)[:50]}")

print("\n" + "=" * 60)
if available_models:
    print(f"✅ AVAILABLE MODELS: {len(available_models)}")
    for model in available_models:
        print(f"   • {model}")
else:
    print("❌ NO AVAILABLE MODELS FOUND")
    print("\n⚠️  Please check:")
    print("   1. Your API key is correct")
    print("   2. Visit https://console.groq.com/docs/models for current models")
    print("   3. Update the model names in research_agent.py")
