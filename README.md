## TalentGraphAI – Multi-Agent RAG Chatbot

Production-grade Multi-Agent RAG Chatbot built using LangGraph, GROQ, Pinecone, and Streamlit with intelligent routing between Chat, RAG, Web, and News agents.

This system automatically selects the best agent based on user query and document availability.

Features

• Multi-Agent Architecture
• Intelligent Router Agent (LLM + Vector Score Based)
• RAG Agent with Pinecone Vector Database
• Chat Agent for general queries
• Web Agent for realtime information
• News Agent for latest news
• Streamlit UI with file upload support
• Persistent conversation memory using LangGraph
• Production-ready architecture
• CLI + Web UI support

Architecture Overview
User
 │
 ▼
Streamlit UI / CLI
 │
 ▼
LangGraph Router Agent
 │
 ├── Chat Agent → GROQ LLM
 │
 ├── RAG Agent → Pinecone → GROQ LLM
 │
 ├── Web Agent → Web Search → GROQ LLM
 │
 └── News Agent → News API → GROQ LLM
Tech Stack

Core Frameworks

• LangGraph
• LangChain
• Streamlit

LLM Provider

• GROQ LLM (llama-3.1-8b-instant)

Vector Database

• Pinecone

Embedding Model

• sentence-transformers/all-MiniLM-L6-v2

Deployment

• Render

Project Structure
multi_agent_rag_chatbot/
│
├── streamlit_app.py
├── app.py
├── requirements.txt
├── render.yaml
├── README.md
│
├── src/
│   │
│   ├── agents/
│   │   ├── router_agent.py
│   │   ├── chat_agent.py
│   │   ├── rag_agent.py
│   │   ├── web_agent.py
│   │   └── news_agent.py
│   │
│   ├── graph/
│   │   ├── builder.py
│   │   └── state.py
│   │
│   └── vectorstore/
│       └── pinecone_store.py
How It Works

Router Agent decides which agent to use based on:

• Document availability
• Pinecone similarity score
• LLM intent classification
• Query rewriting for better semantic search

Routing Logic Priority:

If document exists AND Pinecone score high → RAG
Else if news intent → News Agent
Else if realtime intent → Web Agent
Else → Chat Agent
Installation Guide

Step 1 — Clone repository

git clone https://github.com/YOUR_USERNAME/multi_agent_rag_chatbot.git

cd multi_agent_rag_chatbot

Step 2 — Create virtual environment

Using uv (recommended)

uv venv

Activate

Windows:

.venv\Scripts\activate

Linux / Mac:

source .venv/bin/activate

Step 3 — Install dependencies

pip install -r requirements.txt
Environment Variables

Create .env file:

GROQ_API_KEY=your_groq_api_key

PINECONE_API_KEY=your_pinecone_api_key

PINECONE_INDEX=your_index_name
Pinecone Setup

Create index with:

Dimension:

384

Metric:

cosine
Run Application

Streamlit UI

streamlit run streamlit_app.py

CLI Mode

python app.py
Using the Chatbot

General Chat

Explain LangGraph

Uses → Chat Agent

Document Questions

Upload PDF, then ask:

What is car lease policy?

Uses → RAG Agent

Realtime Queries

Weather in Bangalore

Uses → Web Agent

Latest News

Latest AI news

Uses → News Agent

Router Intelligence

Router combines:

LLM intent classification
Vector similarity scoring
Document availability detection
Query rewriting

Example flow:

User: what is lease policy

Router:
Rewrite query
Check Pinecone score
Detect document available
Route → RAG Agent
RAG Pipeline
PDF Upload
 ↓
Text Split
 ↓
Embedding
 ↓
Pinecone Storage
 ↓
Similarity Search
 ↓
Context sent to GROQ
 ↓
Answer generated
Memory Management

Uses LangGraph MemorySaver

Supports:

• Persistent conversation
• Multi-turn conversations
• Thread-based memory

Deployment Guide (Render)

Push code to GitHub

Create Render Web Service

Build command:

pip install -r requirements.txt

Start command:

streamlit run streamlit_app.py --server.port $PORT --server.address 0.0.0.0

Add environment variables in Render dashboard.

Your app will be live.

Example Conversation Flow

User uploads policy.pdf

User asks:

What is lease duration?

Router:

Document available = True
Similarity score = High
Route → RAG Agent

RAG Agent:

Retrieve chunks
Send to GROQ
Return answer
Key Files Explanation

router_agent.py

Handles intelligent routing logic.

rag_agent.py

Handles document retrieval and answering.

pinecone_store.py

Handles vector storage and retrieval.

builder.py

Builds LangGraph multi-agent workflow.

state.py

Defines shared graph state.

streamlit_app.py

Frontend UI.

app.py

CLI interface.

Production Features

Production-grade routing
Vector similarity scoring
Multi-agent orchestration
Persistent memory
Scalable architecture
Cloud deployable

Performance Optimizations Used

Query rewriting
Semantic embeddings
Context prioritization
Memory checkpointing
Agent specialization

Future Improvements

Multi-document filtering
Hybrid search (BM25 + Vector)
Agent observability dashboard
Tool-calling support
Multi-tenant architecture

Example Use Cases

Enterprise document assistant
HR policy assistant
Customer support chatbot
Internal company knowledge bot
AI interview assistant


Author

Abhishek Singh

AI Engineer | Multi-Agent Systems | RAG | LangGraph | Pinecone | GROQ