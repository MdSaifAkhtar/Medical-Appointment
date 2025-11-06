from backend.rag.vector_store import get_or_create_collection
from backend.rag.embeddings import embed_texts
from sentence_transformers import SentenceTransformer
from typing import List
from numpy import ndarray
import numpy as np

col = get_or_create_collection()

class FAQRetriever:
    def __init__(self, top_k=3):
        self.top_k = top_k

    def answer(self, question: str):
        # simple retrieval then template answer: for demo, do semantic search
        q_embed = embed_texts([question])[0]
        results = col.query(query_embeddings=[q_embed], n_results=self.top_k)
        docs = results['documents'][0] if results and 'documents' in results else []
        if not docs:
            return "Sorry, I don't have that info right now. Please call the clinic."
        # concatenate top docs as answer (shorten if long)
        return "\n\n".join(docs)
