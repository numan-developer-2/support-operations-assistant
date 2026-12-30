from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import logging
from .policy_store import PolicyChunk

logger = logging.getLogger(__name__)

class Retriever:
    def __init__(self, chunks: List[PolicyChunk]):
        if not chunks:
            logger.warning("Retriever initialized with empty policy chunks.")
            
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            sublinear_tf=True,
            ngram_range=(1, 2)  # Capture multi-word phrases
        )
        
        try:
            # Weight titles more heavily by repeating them
            corpus = [f"{c.section_title} {c.section_title} {c.content}" for c in chunks]
            self.tfidf_matrix = self.vectorizer.fit_transform(corpus)
            logger.info(f"Retriever initialized with {len(chunks)} chunks.")
        except Exception as e:
            logger.error(f"Failed to initialize TF-IDF vectorizer: {e}")
            raise

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[PolicyChunk, float]]:
        if not query or not query.strip():
            logger.debug("Empty query provided to retriever.")
            return []
            
        try:
            query_vec = self.vectorizer.transform([query])
            similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
            
            top_indices = np.argsort(similarities)[-top_k:][::-1]
            results = []
            for idx in top_indices:
                score = float(similarities[idx])
                results.append((self.chunks[idx], score))
                
            logger.debug(f"Retrieved {len(results)} results for query: '{query[:50]}...'")
            return results
        except Exception as e:
            logger.error(f"Error during retrieval for query '{query}': {e}")
            return []
