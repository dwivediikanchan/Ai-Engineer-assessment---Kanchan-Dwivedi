# AI Support Ticket Analyzer

## Project Overview

AI Support Ticket Analyzer is a FastAPI-based application that enables users to query support ticket data using natural language. The system leverages a Large Language Model (Groq Llama 3.3) to translate user questions into pandas expressions and perform analytics on ticket datasets.

The application also includes anomaly detection capabilities to identify unusual ticket patterns and operational insights.

---

## Features

* CSV Data Ingestion
* Natural Language Querying
* LLM-Powered Analytics
* Support Ticket Insights
* Anomaly Detection
* REST API Endpoints
* Query Classification
* Structured API Responses
* Logging and Error Handling
* Health Monitoring Endpoint

---

## Architecture

```text
CSV Dataset
      |
      v
CSV Loader
      |
      v
Pandas DataFrame
      |
      +----------------+
      |                |
      v                v
Query Engine    Anomaly Detector
      |
      v
Groq LLM
      |
      v
FastAPI
      |
      v
Swagger UI
```

### Design Decisions

**FastAPI**

* Lightweight and high-performance API framework.
* Automatic OpenAPI and Swagger documentation.

**Groq Llama 3.3**

* Converts natural language questions into executable pandas expressions.
* Enables flexible ticket analytics without predefined queries.

**Service Layer Architecture**

* Separates API, business logic, and data access.
* Improves maintainability and scalability.

**Query Classification**

* Categorizes user requests before processing.
* Supports future routing and optimization.

---

## Project Structure

```text
app/
├── api/
│   └── routes.py
├── models/
│   └── schemas.py
├── services/
│   ├── anomaly_detector.py
│   ├── csv_loader.py
│   ├── data_service.py
│   ├── llm_service.py
│   ├── query_classifier.py
│   └── query_engine.py
├── utils/
│   ├── config.py
│   └── logger.py
├── main.py

data/
└── support_tickets.csv

tests/
├── test_api.py
├── test_anomaly.py
└── test_health.py
```

---

## Setup Instructions

### Clone Repository

```bash
git clone <repository-url>
cd ai-support-ticket-analyzer
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

### Run Application

```bash
python run.py
```

or

```bash
uvicorn app.main:app --reload
```

---

## API Endpoints

### Home

```http
GET /
```

Response:

```json
{
  "message": "API is running successfully"
}
```

---

### Health Check

```http
GET /health
```

Response:

```json
{
  "status": "healthy",
  "service": "support-ticket-ai",
  "version": "1.0.0"
}
```

---

### Ask Questions

```http
POST /ask
```

Request:

```json
{
  "question": "How many unresolved tickets are there?"
}
```

Response:

```json
{
  "answer": "500",
  "confidence": 0.90,
  "source": "groq"
}
```

---

### Detect Anomalies

```http
GET /anomalies
```

Returns detected anomalies from the support ticket dataset.

---

## Example Questions

* How many unresolved tickets are there?
* How many critical tickets are unresolved?
* Which agent has the lowest customer rating?
* What is the average resolution time?
* Which category generates the most tickets?

---

## Anomaly Detection Logic

The anomaly detector identifies unusual ticket patterns using statistical analysis on ticket attributes such as:

* Resolution Time
* Customer Ratings
* Ticket Volume
* Priority Distribution

Potential anomalies are returned through the `/anomalies` endpoint.

---

## Testing

Run tests using:

```bash
pytest
```

Included tests:

* API Endpoint Testing
* Health Endpoint Testing
* Anomaly Endpoint Testing

---

## Future Improvements

* Retrieval-Augmented Generation (RAG)
* Vector Database Integration
* Ticket Priority Prediction
* Ticket Auto Assignment
* Role-Based Authentication
* Dashboard Visualization
Current implementation executes LLM-generated pandas expressions in a restricted environment.
A future enhancement would replace code execution with structured query generation for improved security.
---

## Screenshots

Add screenshots of:

1. Swagger UI
2. POST /ask Response
3. GET /anomalies Response
4. Test Execution Results

---

## Tech Stack

* Python
* FastAPI
* Pandas
* Groq Llama 3.3
* Pytest
* Pydantic
"# Ai-Engineer-assessment---Kanchan-Dwivedi" 
