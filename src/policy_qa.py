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

        results = self.retriever.retrieve(question, top_k=TOP_K)
        
        if not results or results[0][1] < THRESHOLD:
            return QAResult(
                answer="I'm sorry, I couldn't find a specific policy to answer your question. Would you like me to escalate this to a human agent?",
                status="refused_threshold",
                source_ids=[],
                scores=[r[1] for r in results] if results else [],
                response_time_ms=(time.time() - start_time) * 1000
            )

        # Basic ambiguity check (top two scores very close and both above threshold)
        if len(results) > 1 and results[0][1] - results[1][1] < 0.05 and results[0][1] < 0.4:
            # We'll still answer but mark it
            pass

        if ANSWER_MODE == "extractive":
            # For Part 1, we just return the best chunk's content
            best_chunk, score = results[0]
            answer = f"{best_chunk.content}\n\nSource: [{best_chunk.id}]"
            
            return QAResult(
                answer=answer,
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
