# 🔍 Tavily Integration Guide

## What is Tavily?

Tavily is a search engine API that provides real-time web search results, news, and current trends. It's perfect for queries requiring up-to-date information that Wikipedia or academic databases might not have.

## Setup Instructions

### 1. Get Your Tavily API Key

1. Visit **https://tavily.com**
2. Sign up for a free account
3. Copy your API key from the dashboard

### 2. Add to `.env` File

Open `.env` and add your Tavily key:

```env
GROQ_API_KEY=gsk_your_groq_key_here

# Tavily API Key (for web search)
TAVILY_API_KEY=tvly-your_tavily_key_here
```

### 3. Test Installation

Run the test script:
```bash
python test_agent.py
```

You should see:
```
✅ Tavily client initialized
```

## When Tavily is Used

The router automatically selects Tavily for queries like:
- ❌ "Latest AI news in 2026"
- ❌ "Current developments in quantum computing"
- ❌ "What's trending in tech right now?"
- ❌ "Recent cryptocurrency updates"

## Features

✅ **Real-time Web Search** - Get current information  
✅ **Direct Answers** - AI-generated answer summaries  
✅ **Multiple Results** - Top 3 search results with URLs and content  
✅ **Smart Routing** - Automatically selected for current events/trends  

## Available Tools

| Tool | Best For | Example |
|------|----------|---------|
| **Wikipedia** | Concepts, definitions, history | "What is quantum computing?" |
| **Semantic Scholar** | Academic papers, research | "Latest papers on transformers" |
| **Tavily** | Current news, trends, real-time data | "Latest AI developments 2026" |
| **LLM** | Simple facts, comparisons | "Capital of France?" |

## Troubleshooting

**Q: "Tavily search not available"**  
A: Make sure `TAVILY_API_KEY` is set in your `.env` file

**Q: "ImportError: No module named 'tavily'"**  
A: Run `pip install tavily-python`

**Q: Tavily not being selected for my query**  
A: The router uses smart routing. Try phrasing it as: "What are the latest/current/recent developments in X?"

---

Happy researching! 🚀
