from sklearn.datasets import fetch_20newsgroups
from sklearn.feature_extraction.text import TfidfVectorizer

# Load dataset
data = fetch_20newsgroups(subset="all")

documents = data.data[:1000]   # use 1000 documents for speed

# Create TF-IDF embeddings
vectorizer = TfidfVectorizer(stop_words="english", max_features=5000)

embeddings = vectorizer.fit_transform(documents)

print("Embedding shape:", embeddings.shape)
# embedding = model.encode(q.query)
embedding = np.random.rand(384)  # fake embedding for testing