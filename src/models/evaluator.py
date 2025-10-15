# src/models/evaluator.py
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

class Evaluator:
    @staticmethod
    def cosine(img_emb: np.ndarray, txt_emb: np.ndarray) -> float:
        # expects shape (1,D)
        s = cosine_similarity(img_emb, txt_emb)
        return float(s[0,0])

    @staticmethod
    def rank_recall(query_emb: np.ndarray, gallery_embs: np.ndarray, k=5) -> float:
        # gallery_embs shape (N,D), query_emb (1,D)
        sims = cosine_similarity(query_emb, gallery_embs)[0]  # (N,)
        idx = np.argsort(-sims)
        return idx[:k]

