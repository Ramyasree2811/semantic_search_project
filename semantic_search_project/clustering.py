from sklearn.datasets import fetch_20newsgroups
from sentence_transformers import SentenceTransformer
import numpy as np
import skfuzzy as fuzz

# Load dataset
data = fetch_20newsgroups(subset="all")

documents = data.data[:1000]

# Create embeddings
model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(documents)

# Convert to numpy
data_np = np.array(embeddings).T

clusters = 5

# Fuzzy C-means clustering
cntr, u, _, _, _, _, _ = fuzz.cluster.cmeans(
    data_np,
    clusters,
    2,
    error=0.005,
    maxiter=1000
)

print("Fuzzy clustering completed")

print("Membership matrix shape:", u.shape)

print("Document 1 cluster distribution:")

print(u[:,0])