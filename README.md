# Multi-Agent AI Research Assistant

A starter project for a research assistant built with FastAPI, LangChain-style orchestration, PostgreSQL, and vector search.

## Features
- Autonomous research workflow with planning, retrieval, summarization, and citation stages
- FastAPI endpoints for submitting research questions and receiving structured output
- RAG-ready pipeline for embeddings and semantic retrieval
- PostgreSQL / vector database integration hooks for production scaling

## Quick start
1. Create a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Start the API: `uvicorn app.main:app --reload`

## API
- POST /health
- POST /research/analyze
