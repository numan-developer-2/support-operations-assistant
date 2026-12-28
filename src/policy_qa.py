import logging
import time
from typing import List, Dict, Optional, Any
from pydantic import BaseModel
from .config import ANSWER_MODE, TOP_K, THRESHOLD
from .policy_store import PolicyChunk
from .retriever import Retriever

logger = logging.getLogger(__name__)

class QAResult(BaseModel):
    answer: str
    status: str  # answered, refused_threshold, empty_query, ambiguous, provider_error
    source_ids: List[str]
    scores: List[float]
    response_time_ms: float

class PolicyQA:
    def __init__(self, retriever: Retriever):
        self.retriever = retriever

    def ask(self, question: str) -> QAResult:
        start_time = time.time()
        
        if not question.strip():
            return QAResult(
                answer="Please provide a question.",
                status="empty_query",
                source_ids=[],
                scores=[],
                response_time_ms=(time.time() - start_time) * 1000
            )

        if ANSWER_MODE == "extractive":
            results = self.retriever.retrieve(question, top_k=TOP_K)
            
            if not results or results[0][1] < THRESHOLD:
                return QAResult(
                    answer="I'm sorry, I couldn't find a specific policy to answer your question accurately. To ensure you get the right information, would you like me to escalate this to a senior support specialist?",
                    status="refused_threshold",
                    source_ids=[],
                    scores=[r[1] for r in results] if results else [],
                    response_time_ms=(time.time() - start_time) * 1000
                )

            # Get the best match
            best_chunk, score = results[0]
            
            # Format the answer professionally
            formatted_answer = (
                f"**Policy Excerpt:**\n\n"
                f"{best_chunk.content}\n\n"
                f"*Source: {best_chunk.title} - {best_chunk.section_title} [{best_chunk.id}]*"
            )
            
            return QAResult(
                answer=formatted_answer,
                status="answered",
                source_ids=[best_chunk.id],
                scores=[score],
                response_time_ms=(time.time() - start_time) * 1000
            )
        
        # LLM mode would be handled here (mocked for now in Part 1)
        return QAResult(
            answer="LLM mode not implemented yet.",
            status="provider_error",
            source_ids=[],
            scores=[],
            response_time_ms=(time.time() - start_time) * 1000
        )
