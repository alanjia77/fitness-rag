# Evidence-Based Fitness Assistant
A RAG system that answers nutrition and fitness questions 
grounded in 564 PubMed research papers — with citations, 
evidence quality scoring, and industry funding detection.

## Why I Built This
Most fitness advice online is anecdotal or influencer-driven.
General LLMs sometimes hallucinate citations and have knowledge cutoffs.
This tool grounds every answer in real peer-reviewed research with 
verifiable PubMed sources.

## Architecture
User query
    ↓
ChromaDB semantic search → top 20 candidates
    ↓
Cross-encoder reranker (ms-marco-MiniLM) → top 5 papers
    ↓
Evidence scoring (meta-analysis > RCT > cohort)
    ↓
Claude API → cited, grounded answer

## Features
- 564 PubMed papers indexed across 13 body composition topics
- Two-stage retrieval: semantic search + cross-encoder reranking
- Evidence quality scoring by study type
- Industry funding detection
- Direct PubMed citation links

## Stack
- Embeddings: sentence-transformers (all-MiniLM-L6-v2)
- Vector DB: ChromaDB
- Reranker: cross-encoder/ms-marco-MiniLM-L-6-v2
- LLM: Claude (Anthropic API)
- UI: Streamlit

## Setup

### 1. Clone the repo
git clone https://github.com/yourusername/fitness-rag
cd fitness-rag

### 2. Install dependencies
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

### 3. Add your API key
cp .env.example .env
# edit .env and add your ANTHROPIC_API_KEY

### 4. Fetch and index papers
python3 -m pipeline.fetch
python3 -m pipeline.parse
python3 -m pipeline.embed

### 5. Run the app
streamlit run app/main.py