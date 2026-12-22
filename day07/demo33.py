import numpy as np
from sentence_transformers import SentenceTransformer

# all-MiniLM-L6-v2 is embedding model
#  sentence/document/word --> embedding model --> embedding vector

model = SentenceTransformer("all-MiniLM-L6-v2")
sentences = [
    "I love football",
    "Soccer is my favorite sport",
    "Messi talks spanish"
]
vectors = model.encode(sentences)
for i in range(len(sentences)):
    print(f"{sentences[i]} -> Dims:{len(vectors[i])} -> {vectors[i][:4]}...")
