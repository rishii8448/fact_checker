# Fact-Check Agent Web App

A full-stack, AI-powered web application that automatically extracts claims from uploaded PDFs and fact-checks them against live web sources. Designed to handle "Trap Documents" containing fabricated claims or outdated statistics.

## Features
- **PDF Parsing**: High-fidelity text extraction using PyMuPDF.
- **Claim Extraction**: Groq-powered extraction (Llama 3) of quantitative claims, dates, and statistics into structured JSON.
- **Live Verification**: Uses Tavily API to search the live web for evidence supporting or refuting each claim.
- **Advanced Evaluation Engine**: Differentiates between `VERIFIED`, `INACCURATE` (outdated/partially true), and `FALSE` (hallucinated) claims.
- **Beautiful UI**: Built with React and Vite, featuring real-time status updates, metric cards, and a clean modern aesthetic.
- **FastAPI Backend**: Asynchronous task processing for fast and reliable handling of documents.

## Project Structure
```text
fact_check_agent/
├── backend/
│   ├── api/            # API endpoints
│   ├── models/         # Pydantic schemas
│   ├── services/       # Core logic (PDF extraction, Groq LLM, Tavily verification)
│   └── main.py         # FastAPI application entry point
├── frontend/
│   ├── src/            # React UI source code (App.jsx, index.css)
│   └── package.json    # Node dependencies for Vite React App
├── tests/              # Generation scripts for trap doc & presentation
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
└── README.md
```

## Setup Instructions

### 1. Environment Setup
1. Clone the repository and navigate into it.
2. Create a virtual environment and install backend dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Set up your `.env` file by copying `.env.example`:
   ```bash
   cp .env.example .env
   ```
   Add your `GROQ_API_KEY` and `TAVILY_API_KEY`.

### 2. Frontend Setup
Navigate to the `frontend` directory and install the Node dependencies:
```bash
cd frontend
npm install
cd ..
```

## Running Locally

To run the application, you need to start both the backend and frontend servers.

1. **Start the FastAPI Backend**:
   ```bash
   source venv/bin/activate
   uvicorn backend.main:app --reload --port 8000
   ```
2. **Start the React Frontend**:
   Open a new terminal and run:
   ```bash
   cd frontend
   npm run dev
   ```
3. Open your browser to the URL provided by Vite (usually `http://localhost:5173`).

## Testing with Trap Documents
Upload any PDF document (or use the provided `dummy_claims.pdf`) to the React app to see the verification engine extract and fact-check its claims against the live web.
