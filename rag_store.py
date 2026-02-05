from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

model = SentenceTransformer("all-MiniLM-L6-v2")

class RAGStore:
    def __init__(self):
        self.index = faiss.IndexFlatL2(384)
        self.docs = []

    def add(self, text, metadata):
        emb = model.encode([text])
        self.index.add(np.array(emb))
        self.docs.append({"text": text, "meta": metadata})

    def retrieve(self, query, k=5):
        q_emb = model.encode([query])
        _, idxs = self.index.search(np.array(q_emb), k)
        return [self.docs[i] for i in idxs[0]]
