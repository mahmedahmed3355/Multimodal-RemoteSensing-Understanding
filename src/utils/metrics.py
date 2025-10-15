from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


embedder = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')


def semantic_similarity(a: str, b: str) -> float:
v = embedder.encode([a,b])
return float(cosine_similarity([v[0]],[v[1]])[0,0])




def exact_match(a: str, b: str) -> int:
return 1 if a.strip().lower() == b.strip().lower() else 0
