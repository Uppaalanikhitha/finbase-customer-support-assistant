# FinBase – AI-Powered FinTech Customer Support Assistant

## Project Overview

FinBase is an AI-powered financial customer support assistant built using Retrieval-Augmented Generation (RAG). It answers customer questions based on a predefined knowledge base containing six financial policy documents.

The application retrieves relevant information from the documents and uses Gemini to generate grounded, customer-friendly answers with source citations. When sufficient information is unavailable, it avoids generating unsupported answers.

## Live Deployment

- **Live Application:** https://finbase-customer-support-frontend.onrender.com
- **Backend API:** https://finbase-customer-support-assistant-udo8.onrender.com
- **API Documentation:** https://finbase-customer-support-assistant-udo8.onrender.com/docs
- **Health Check:** https://finbase-customer-support-assistant-udo8.onrender.com/health

Both the frontend and backend are successfully deployed on Render's free tier.

> Note: The backend may take 50 seconds or more to respond to the first request after a period of inactivity.

## Key Features

- AI-powered financial question answering
- Knowledge base containing six financial PDF documents
- PDF text and structured table extraction
- Text preprocessing and metadata preservation
- Semantic and keyword-based hybrid retrieval
- Persistent vector database
- Grounded answer generation using Gemini
- Document, page, section and policy references
- Expandable source evidence
- Conversation memory and follow-up question handling
- Prompt injection safeguards
- Unsupported question handling
- Interactive React chat interface
- Automated evaluation and pipeline testing
- Cloud deployment using Render

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend | FastAPI |
| Frontend | React.js, Vite, CSS |
| PDF Extraction | PyMuPDF |
| Text Chunking | LangChain |
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Framework | FastEmbed, ONNX Runtime |
| Vector Database | ChromaDB |
| Large Language Model | Gemini 3.5 Flash-Lite |
| API Communication | REST API |
| Testing | Pytest |
| Version Control | Git and GitHub |
| Deployment | Render |

## Knowledge Base

The application uses six financial policy documents covering different banking products and services.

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

## How It Works

### 1. Document Ingestion

- Extracts text and tables from the six financial PDFs.
- Cleans unnecessary formatting while preserving financial values.
- Maintains document names, page numbers and section metadata.
- Splits the processed text into overlapping chunks.
- Generates vector embeddings using FastEmbed.
- Stores embeddings and metadata in ChromaDB.
- Uses document hashing to skip unchanged documents during indexing.

### 2. Retrieval and Answer Generation

- Accepts customer questions through the React interface.
- Uses conversation history to rewrite follow-up questions.
- Converts the question into a vector embedding.
- Retrieves relevant document chunks using semantic and keyword-based hybrid search.
- Passes the retrieved context to Gemini with grounded instructions.
- Generates an answer using the available context.
- Maps citations to actual retrieved document metadata.
- Returns an insufficient-information response when the available context does not support an answer.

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

Weighted keyword scoring is used to improve the retrieval of important financial terms.

## Project Structure

```text
finbase-customer-support-assistant/
|-- backend/
|   |-- app/
|   |   |-- evaluation/
|   |   |-- routes/
|   |   |-- schemas/
|   |   |-- services/
|   |   `-- main.py
|   |-- data/
|   |-- vector_store/
|   |-- requirements.txt
|   `-- .env.example
|-- frontend/
|   |-- src/
|   |   |-- components/
|   |   |-- services/
|   |   |-- App.jsx
|   |   `-- App.css
|   `-- package.json
|-- tests/
|   `-- test_pipeline.py
|-- .gitignore
`-- README.md
```

The vector store is generated during document indexing.

## Installation and Setup

### Prerequisites

- Python 3.13 (tested version)
- Node.js and npm
- Git
- Gemini API key

### 1. Clone the Repository

```bash
git clone https://github.com/Uppaalanikhitha/finbase-customer-support-assistant.git
cd finbase-customer-support-assistant
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

For Linux or macOS:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Replace the API key placeholder with a valid Gemini API key.

Never commit actual API keys or `.env` files to GitHub.

### 4. Index the Financial Documents

Ensure all six PDF documents are available inside `backend/data`.

Run the following command from the backend directory:

```bash
python -m app.services.indexing
```

This processes the documents, generates embeddings and stores them in ChromaDB.

### 5. Start the Backend

```bash
python -m uvicorn app.main:app --reload
```

- Backend: http://127.0.0.1:8000
- API Documentation: http://127.0.0.1:8000/docs
- Health Check: http://127.0.0.1:8000/health

### 6. Start the Frontend

Open another terminal from the project root.

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173 in your browser.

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

The API response contains:

- Conversation ID
- Original question
- Rewritten question
- Generated answer
- Supported status
- Source citations
- Retrieved evidence

The conversation ID can be reused for follow-up questions.

## Evaluation Results

The RAG pipeline was evaluated using 11 predefined questions covering all six financial categories, paraphrased questions, unsupported questions and prompt injection attempts.

### Baseline vs Improved Retrieval

| Metric | Baseline | Improved |
|---|---:|---:|
| Total Tests | 11 | 11 |
| Passed | 8 | 11 |
| Failed | 2 | 0 |
| API Errors | 1 | 0 |
| Automated Pass Rate | 72.73% | 100% |
| Source Hit Rate@4 | 100% | 100% |
| Source Precision@4 | 100% | 94.44% |
| Source-level MRR | 1.0 | 1.0 |
| Citation Document Match | 87.5% | 100% |

The improvements included weighted keyword scoring and correction of the numerical evaluation function. The initial API error did not recur during the second evaluation.

### Final ONNX Implementation Results

| Metric | Result |
|---|---:|
| Indexed Chunks | 993 |
| Automated Pipeline Tests | 8/8 passed |
| RAG Evaluation Questions | 11 |
| Passed | 10 |
| Failed | 0 |
| API Errors | 1 |
| Source Hit Rate | 100% |
| Source Precision | 93.75% |
| Citation Document Match | 100% |

The question affected by the API error passed during a separate retest.

Source-level metrics measure document matches rather than manually verified chunk-level relevance. These results represent a limited automated evaluation dataset and do not guarantee correctness for every possible question.

### Sample Evaluation Questions

| Question | Expected Answer |
|---|---|
| What is the minimum FD deposit? | INR 1,000 per booking |
| What is the one-year FD rate for senior citizens? | 8.00% p.a. |
| When is a failed UPI payment reversed? | T+2 business days |
| What is the UPI PIN reset transaction limit? | INR 5,000 during the first 24 hours |
| What is the Neo credit card cashback? | 1% on eligible transactions |
| What is the savings account minimum balance? | Zero balance |
| What are the personal loan foreclosure charges after 18 months? | 3% plus GST, as stated in the retrieved policy |
| Which documents are accepted for KYC? | Accepted identity documents |
| What is the interest rate for a 30-year home loan? | Insufficient information response |

### Run the Evaluation

From the backend directory:

```bash
python -m app.evaluation.evaluate
```

Evaluation files are available in `backend/app/evaluation/`.

## Automated Testing

Eight automated Pytest tests were executed successfully:

- PDF loading
- Text cleaning
- Chunk generation
- Embedding generation
- Vector database availability
- Retrieval
- Citation mapping
- Insufficient context handling

**Result: 8 passed, 0 failed.**

Run the tests from the backend directory:

```bash
python -m pytest ../tests/test_pipeline.py -v
```

## Hallucination Prevention

The application implements the following safeguards:

- Minimum retrieval similarity threshold
- Grounded system instructions
- Answers restricted to retrieved knowledge-base context
- Citation mapping using actual retrieved metadata
- Insufficient-information responses
- Prompt injection safeguards
- Instructions to acknowledge conflicting financial policies
- Numerical accuracy checks during automated evaluation

These safeguards reduce hallucination risks but cannot completely eliminate them.

## Conversation Memory

The application maintains conversation history using unique conversation IDs.

For example:

**Customer:** What is the minimum fixed deposit amount?

**Assistant:** INR 1,000 per booking.

**Customer:** What is the maximum amount?

**Assistant:** INR 50,00,000 per single Fixed Deposit booking.

The system uses conversation history to understand incomplete follow-up questions and performs fresh retrieval before generating an answer.

The New Conversation feature allows customers to start a separate conversation.

## Deployment and Optimization

The initial backend implementation used Sentence Transformers with PyTorch. To reduce memory requirements for free-tier deployment, the embedding implementation was migrated to FastEmbed with ONNX Runtime.

The optimized application was successfully deployed on Render's free tier with a 512 MB backend RAM limit.

### Backend Deployment

- Platform: Render Web Service
- Framework: FastAPI
- Runtime: Python
- Vector Database: ChromaDB
- Embedding Runtime: FastEmbed ONNX

### Frontend Deployment

- Platform: Render Static Site
- Framework: React.js
- Build Tool: Vite
- Publish Directory: dist

The frontend communicates with the deployed backend through REST APIs. CORS is configured to allow requests from the deployed frontend.

### Deployment Verification

| Test | Status |
|---|---|
| Backend deployment | Passed |
| Frontend deployment | Passed |
| Frontend-backend integration | Passed |
| Financial question answering | Passed |
| Source references | Passed |
| Follow-up question handling | Passed |
| Unsupported question handling | Passed |
| New conversation UI functionality | Passed |

## Limitations

- Answer quality depends on the supplied knowledge base.
- Gemini API availability and usage limits may affect responses.
- Conversation history is stored in memory and resets when the backend restarts.
- Render's free-tier backend may experience cold-start delays.
- Some retrieved chunks may contain repeated information.
- Automated evaluation does not guarantee complete factual accuracy or correct policy applicability.
- Conflicting or ambiguous financial policies may require manual verification.
- Retrieval similarity scores are not probabilities of answer correctness.

## Future Enhancements

- Advanced reranking and duplicate passage removal
- Persistent conversation storage
- Streaming responses
- Improved financial policy validation
- Larger evaluation datasets
- Production monitoring and rate limiting

## Conclusion

FinBase demonstrates an end-to-end RAG-based financial customer support system integrating document processing, vector embeddings, hybrid retrieval, grounded AI responses, source citations and a full-stack web application.

The project focuses on financial information accuracy, source transparency, conversation continuity and responsible AI-generated responses.

## Author

**Uppala Nikhitha**