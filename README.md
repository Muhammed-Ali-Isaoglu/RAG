# AI Wikipedia RAG System

An intelligent Retrieval-Augmented Generation (RAG) system for exploring AI and Machine Learning concepts using Wikipedia as the knowledge base.

## Features
- **Semantic Search**: Query 18+ AI-related Wikipedia articles using vector embeddings
- **Smart Retrieval**: LlamaIndex-powered context retrieval with OpenAI embeddings
- **Interactive Q&A**: Natural language question answering with GPT-4o-mini
- **Context Display**: View source passages used to generate answers
- **Follow-up Suggestions**: AI-generated related questions for deeper exploration
- **Persistent Storage**: Vector index caching for faster subsequent queries

## Tech Stack
- **Framework**: LlamaIndex
- **LLM**: OpenAI GPT-4o-mini
- **Embeddings**: OpenAI text-embedding-3-small
- **Vector Store**: LlamaIndex VectorStoreIndex
- **Data Source**: Wikipedia API
- **Interface**: Streamlit

## Covered Topics
Artificial Intelligence, Machine Learning, Deep Learning, Neural Networks, NLP, Transformers, ChatGPT, Computer Vision, GANs, and more.

## Files
- `RAG.py` - Original RAG implementation
- `RAG_with_followups.py` - Enhanced version with AI-suggested follow-up questions

## Use Case
Perfect for students, researchers, or anyone exploring AI concepts with intelligent question-answering and contextual learning.