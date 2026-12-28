from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from .policy_store import PolicyChunk

class Retriever:
    def __init__(self, chunks: List[PolicyChunk]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words='english',
            sublinear_tf=True,
            ngram_range=(1, 2)  # Capture multi-word phrases
        )
        # Weight titles more heavily by repeating them
        corpus = [f"{c.section_title} {c.section_title} {c.content}" for c in chunks]
        self.tfidf_matrix = self.vectorizer.fit_transform(corpus)

    def retrieve(self, query: str, top_k: int = 3) -> List[Tuple[PolicyChunk, float]]:
        if not query.strip():
            return []
            
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        
        top_indices = np.argsort(similarities)[-top_k:][::-1]
        results = []
        for idx in top_indices:
            score = float(similarities[idx])
            results.append((self.chunks[idx], score))
            
        return results
