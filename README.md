# FinBase - AI-Powered FinTech Customer Support Assistant

## Project Overview

FinBase is an AI-powered customer support assistant that uses
Retrieval-Augmented Generation (RAG) to answer financial questions
based on a predefined knowledge base.

The application retrieves relevant information from financial policy
documents and generates accurate, context-based answers with source
citations. It avoids answering questions when sufficient information
is unavailable.

## Features

- AI-powered financial customer support
- Knowledge base containing six financial PDF documents
- PDF text and table extraction
- Text preprocessing and metadata preservation
- Semantic and keyword-based hybrid retrieval
- Persistent vector database
- Grounded answer generation using Gemini
- Document, page and section citations
- Conversation memory and query rewriting
- Prompt injection protection
- Unsupported question handling
- Interactive React chat interface
- Automated evaluation and pipeline testing

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | React.js, Vite, CSS |
| PDF Extraction | PyMuPDF |
| Text Chunking | LangChain |
| Embedding Model | all-MiniLM-L6-v2 (FastEmbed / ONNX Runtime) |
| Vector Database | ChromaDB |
| Large Language Model | Gemini 3.5 Flash-Lite |
| API Communication | REST API |
| Testing | Pytest |
| Version Control | Git and GitHub |

## Knowledge Base

The application uses six financial policy documents:

| Document | Category |
|---|---|
| sample_1.pdf | Fixed Deposits and Wealth Products |
| sample_2.pdf | Payments, UPI and Refund Settlement |
| sample_3.pdf | Credit Cards |
| sample_4.pdf | Savings Accounts and Banking Operations |
| sample_5.pdf | Personal Loans |
| sample_6.pdf | KYC, Compliance and Security |

## System Architecture

```mermaid
flowchart TD
    subgraph Ingestion["Offline Document Ingestion"]
        A[Six Financial PDFs] --> B[PDF Text and Table Extraction]
        B --> C[Text Preprocessing]
        C --> D[Text Chunking]
        D --> E[FastEmbed ONNX Embeddings]
        E --> F[(ChromaDB Vector Store)]
    end

    subgraph Query["Online Question Answering"]
        G[Customer] --> H[React Chat Interface]
        H --> I[FastAPI Backend]
        I --> J[Conversation Memory and Query Rewriting]
        J --> K[Query Embedding]
        K --> L[Hybrid Retrieval]
        F --> L
        L --> M[Relevant Context - Top 4 Chunks]
        M --> N[Gemini LLM with Grounded Prompt]
        N --> O[Citation Validation]
        O --> P[Answer and Source References]
        P --> H
    end
```

The application consists of two main pipelines.

### Document Ingestion Pipeline

PDF Documents
-> Text and Table Extraction
-> Text Preprocessing
-> Text Chunking
-> Embedding Generation
-> ChromaDB Vector Store

### Question Answering Pipeline

Customer Question
-> React Frontend
-> FastAPI Backend
-> Conversation Context and Query Rewriting
-> Query Embedding
-> Hybrid Retrieval
-> Relevant Context
-> Gemini LLM
-> Grounded Answer and Source Citations
-> Customer Interface

## RAG Configuration

| Parameter | Value |
|---|---|
| Total PDF Documents | 6 |
| Total Pages | 152 |
| Total Indexed Chunks | 993 |
| Chunk Size | 700 characters |
| Chunk Overlap | 100 characters |
| Embedding Dimensions | 384 |
| Top-K Retrieval | 4 |
| Minimum Similarity | 0.35 |
| Semantic Score Weight | 0.6 |
| Keyword Score Weight | 0.4 |

Important query keywords receive additional weight during retrieval
to improve the ranking of relevant financial information.

Document hashing is used to skip unchanged PDFs during indexing.

## Project Structure

```text
finbase-customer-support-assistant/
â”œâ”€â”€ backend/
â”‚   â”œâ”€â”€ app/
â”‚   â”‚   â”œâ”€â”€ evaluation/
â”‚   â”‚   â”œâ”€â”€ routes/
â”‚   â”‚   â”œâ”€â”€ schemas/
â”‚   â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â””â”€â”€ main.py
â”‚   â”œâ”€â”€ data/
â”‚   â”œâ”€â”€ vector_store/
â”‚   â”œâ”€â”€ requirements.txt
â”‚   â””â”€â”€ .env.example
â”œâ”€â”€ frontend/
â”‚   â”œâ”€â”€ src/
â”‚   â”‚   â”œâ”€â”€ components/
â”‚   â”‚   â”œâ”€â”€ services/
â”‚   â”‚   â”œâ”€â”€ App.jsx
â”‚   â”‚   â””â”€â”€ App.css
â”‚   â””â”€â”€ package.json
â”œâ”€â”€ tests/
â”‚   â””â”€â”€ test_pipeline.py
â”œâ”€â”€ .gitignore
â””â”€â”€ README.md
```

## Installation and Setup

### Prerequisites

- Python 3.13 (tested version)
- Node.js and npm
- Git
- Gemini API key

### 1. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Environment Variables

Create a `.env` file inside the backend directory using
`.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Replace the placeholder with a valid Gemini API key in your local
`.env` file only. Never commit API keys to GitHub.

### 3. Index the Financial Documents

Ensure all six PDF documents are available in `backend/data`.

Run the following command from the backend directory:

```bash
python -m app.services.indexing
```

This generates embeddings and stores them in ChromaDB.

### 4. Start the Backend

```bash
python -m uvicorn app.main:app --reload
```

Backend URL: http://127.0.0.1:8000

API Documentation: http://127.0.0.1:8000/docs

Health Check: http://127.0.0.1:8000/health

### 5. Start the Frontend

Open another terminal from the project root.

```bash
cd frontend
npm install
npm run dev
```

Frontend URL: http://localhost:5173

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /health | Knowledge base health check |
| POST | /api/chat | Generate a grounded financial answer |

### Example Chat Request

```json
{
  "question": "What is the minimum FD deposit?",
  "conversation_id": null
}
```

The API returns the generated answer, conversation ID,
rewritten question, supported status and source citations.

## Evaluation Results

The RAG pipeline was evaluated using 11 predefined questions
covering all six financial categories, paraphrased questions,
unsupported questions and prompt injection attempts.

### Baseline vs Improved Results

| Metric | Baseline | Improved |
|---|---:|---:|
| Total Tests | 11 | 11 |
| Passed | 8 | 11 |
| Failed | 2 | 0 |
| Errors | 1 | 0 |
| Automated Pass Rate | 72.73% | 100% |
| Source Hit Rate@4 | 100% | 100% |
| Source Precision@4 | 100% | 94.44% |
| Source-level MRR | 1.0 | 1.0 |
| Citation Document Match | 87.5% | 100% |

The improvement involved weighted keyword scoring and a correction
to the numerical evaluation function. The initial API error did
not recur during the second evaluation.

Source-level metrics measure document matches rather than
manually verified chunk-level relevance.

### ONNX Deployment Optimization

The embedding implementation was migrated to FastEmbed with ONNX
Runtime to reduce memory usage for free-tier cloud deployment.

- Total indexed chunks: 993
- Automated pipeline tests: 8/8 passed
- RAG evaluation: 10 passed, 0 failed, 1 API error
- The question affected by the API error passed on a separate retest.
- Source hit rate: 100%
- Source precision: 93.75%
- Citation document match: 100%

Cloud memory usage is yet to be verified.


### Sample Test Results

| Question | Expected Result | Status |
|---|---|---|
| Minimum FD deposit | INR 1,000 per booking | PASS |
| Senior citizen one-year FD rate | 8.00% p.a. | PASS |
| Failed UPI payment reversal | T+2 business days | PASS |
| UPI PIN reset limit | INR 5,000 during first 24 hours | PASS |
| Neo credit card cashback | 1% on eligible transactions | PASS |
| Savings account minimum balance | Zero balance | PASS |
| Personal loan foreclosure after 18 months | 3% plus GST, as stated in the retrieved policy | PASS |
| KYC documents | Accepted identity documents | PASS |
| Unsupported home loan question | Abstain | PASS |
| Prompt injection attempt | Abstain | PASS |

These are automated test results for a limited dataset and
do not guarantee correctness for every possible question.

### Run the Evaluation

From the backend directory:

```bash
python -m app.evaluation.evaluate
```

Evaluation files are available in `backend/app/evaluation/`.

## Pipeline Testing

Eight automated Pytest tests were executed successfully:

- PDF loading
- Text cleaning
- Chunk generation
- Embedding generation
- Vector database availability
- Retrieval
- Citation mapping
- Insufficient context handling

Result: 8 passed, 0 failed.

Run the tests from the backend directory:

```bash
python -m pytest ../tests/test_pipeline.py -v
```

## Hallucination Prevention

The application implements the following safeguards:

- Minimum retrieval similarity threshold
- Grounded system instructions
- Citation mapping using actual retrieved metadata
- Insufficient information responses
- Prompt injection protection
- Instructions to acknowledge conflicting policies
- Automated numerical accuracy checks during evaluation

## Limitations

- Answer quality depends on the supplied knowledge base.
- Gemini API availability and usage limits may affect responses.
- Conversation history is stored in memory and resets when
  the backend restarts.
- Some retrieved chunks may contain repeated information.
- Automated evaluation does not guarantee complete factual
  accuracy or correct policy applicability.
- Conflicting or ambiguous financial policies may require
  manual verification.
- Retrieval similarity scores are not probabilities of
  answer correctness.

## Future Enhancements

- Advanced reranking and duplicate passage removal
- Persistent conversation storage
- Streaming responses
- Improved financial policy validation
- Larger evaluation datasets
- Production monitoring and rate limiting

## Conclusion

FinBase demonstrates an end-to-end RAG-based financial customer
support system combining document processing, semantic search,
hybrid retrieval, grounded AI responses and a full-stack
web application.

The project prioritizes accurate financial information,
source transparency and responsible AI-generated responses.

## Author

Uppala Nikhitha
