from fastapi import APIRouter

from app.models.schemas import (
    QuestionRequest,
    QuestionResponse
)

from app.services.data_service import DataService
from app.services.query_engine import query_data
from app.services.anomaly_detector import detect_anomalies
from app.services.query_classifier import classify_query

from app.utils.logger import logger

router = APIRouter()

data_service = DataService()


@router.post("/ask", response_model=QuestionResponse)
def ask_question(request: QuestionRequest):

    logger.info(f"Question Received: {request.question}")

    try:
        # Step 1: classify query
        query_type = classify_query(request.question)
        logger.info(f"Query Type: {query_type}")

        # Step 2: load dataframe
        df = data_service.get_data()

        # Step 3: run query engine
        result = query_data(request.question, df)

        logger.info(f"Raw Result: {result}")

        # Step 4: FIX - extract value safely (IMPORTANT)
        if isinstance(result, dict):
            answer_value = result.get("result") or result.get("error")
        else:
            answer_value = result

        logger.info(f"Final Answer Value: {answer_value}")

        # Step 5: ensure Pydantic string compatibility
        return QuestionResponse(
            answer=str(answer_value),
            confidence=0.90,
            source="groq"
        )

    except Exception as e:

        logger.error(f"Error processing question: {str(e)}")

        return QuestionResponse(
            answer=str(e),
            confidence=0.0,
            source="error"
        )


@router.get("/anomalies")
def get_anomalies():

    try:
        df = data_service.get_data()

        anomalies = detect_anomalies(df)

        logger.info("Anomaly detection completed")

        return anomalies

    except Exception as e:

        logger.error(f"Anomaly detection failed: {str(e)}")

        return {
            "error": str(e)
        }


@router.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "support-ticket-ai",
        "version": "1.0.0"
    }