import logging

from fastapi import APIRouter, HTTPException
from google.genai.errors import APIError

from app.schemas.chat_schema import ChatRequest, ChatResponse

from app.services.conversation_memory import (
    create_conversation,
    get_history,
    add_message
)

from app.services.query_rewriter import rewrite_query
from app.services.retriever import retrieve_chunks
from app.services.llm_service import generate_answer
from app.services.vector_store import get_collection
from app.services.document_loader import DATA_DIR, CATEGORIES


router = APIRouter(prefix="/api", tags=["Chat"])

logger = logging.getLogger(__name__)


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        question = request.question

        missing_documents = [
            filename
            for filename in CATEGORIES
            if not (DATA_DIR / filename).is_file()
        ]

        if missing_documents:
            raise HTTPException(
                status_code=503,
                detail="Required knowledge-base documents are missing."
            )

        if get_collection().count() == 0:
            raise HTTPException(
                status_code=503,
                detail="Knowledge base is not initialized."
            )

        conversation_id = (
            request.conversation_id
            or create_conversation()
        )

        history = get_history(conversation_id)

        rewritten_question = rewrite_query(
            question,
            history
        )

        retrieved_chunks = retrieve_chunks(
            rewritten_question
        )

        result = generate_answer(
            rewritten_question,
            retrieved_chunks
        )

        add_message(
            conversation_id,
            question,
            result["answer"]
        )

        return ChatResponse(
            conversation_id=conversation_id,
            question=question,
            rewritten_question=rewritten_question,
            answer=result["answer"],
            supported=result["supported"],
            sources=result["sources"]
        )

    except HTTPException:
        raise

    except APIError as error:

        logger.warning(
            "Gemini API failure: %s",
            error.code
        )

        if error.code == 429:
            raise HTTPException(
                status_code=429,
                detail="AI service usage limit reached. Please try again later."
            )

        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again later."
        )

    except TimeoutError:

        logger.warning("Chat request timed out")

        raise HTTPException(
            status_code=504,
            detail="The request timed out. Please try again."
        )

    except Exception:

        logger.exception("Chat processing failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process your question. Please try again later."
        )