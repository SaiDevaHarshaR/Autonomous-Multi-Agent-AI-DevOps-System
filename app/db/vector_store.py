import faiss
import numpy as np

dimension = 384
index = faiss.IndexFlatL2(dimension)

memory_store = []

def add_vector(vector, text):
    index.add(np.array([vector]).astype("float32"))
    memory_store.append(text)

def search_similar(query_vector, k=3):
    D, I = index.search(np.array([query_vector]).astype("float32"), k)
    return [memory_store[i] for i in I[0] if i < len(memory_store)]