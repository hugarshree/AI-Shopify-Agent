Overview

AI-powered assistant that helps Shopify store owners answer questions about their store.
The agent classifies intent, plans required data, generates ShopifyQL queries, and explains results in business language. Shopify API calls are mocked for demonstration, but can be easily replaced with real API calls.

Tech Stack

LLM: OpenAI GPT-4 / Claude / Gemini (mocked responses for demo)

Database: PostgreSQL (optional, mocked data)

Auth: Shopify OAuth (mocked for demo)

Framework: FastAPI

Frontend: Rails (for request forwarding)

Setup Instructions

Clone the repository

git clone <your-repo-url>
cd <repo-folder>


Install dependencies

pip install fastapi pydantic uvicorn


Run the FastAPI server

uvicorn main:app --reload


Send POST requests to /ask endpoint (see examples below).

Architecture Explanation
Rails Frontend
   │
   ├─ Validates incoming request
   │
   ▼
Python AI Agent
   │
   ├─ Classifies intent (sales, inventory, customer)
   ├─ Handles ambiguous questions
   ├─ Plans required data
   ├─ Generates ShopifyQL (mocked)
   └─ Explains results in business language


The Rails frontend validates and forwards requests to the AI agent.

The Python AI agent handles reasoning, generates queries, and prepares human-readable answers.

Shopify API calls are mocked, so the system is safe for demo but easily extendable.

Agent Flow Description

User sends a question through Rails frontend.

Python AI agent receives the request.

Intent Detection:

Detects if the question is about sales, inventory, or customers.

If unclear, asks user to clarify.

Confidence Score:

high for known intents, low for unknown/ambiguous.

ShopifyQL Generation:

Generates a mocked query for demonstration.

Response:

Returns intent, ShopifyQL, answer, and confidence.

Sample API Requests & Responses

Request 1 – Known Intent

POST /ask
{
    "store_id": "12345",
    "question": "What are my sales today?"
}


Response 1

{
    "intent": "sales",
    "shopifyql": "SELECT * FROM sales LIMIT 5",
    "answer": "Here is some information about sales.",
    "confidence": "high"
}


Request 2 – Ambiguous Intent

POST /ask
{
    "store_id": "12345",
    "question": "How is my store doing?"
}


Response 2

{
    "intent": "unknown",
    "shopifyql": "N/A",
    "answer": "Can you clarify whether you're asking about sales, inventory, or customers?",
    "confidence": "low"
}

(Optional) Architecture Diagram
+-------------------+       +------------------+
|   Rails Frontend  | ----> |  Python AI Agent |
+-------------------+       +------------------+
        |                           |
        v                           v
 Validates requests          Intent Detection
                              Ambiguous Handling
                              Data Planning
                              ShopifyQL Generation
                              Response Explanation