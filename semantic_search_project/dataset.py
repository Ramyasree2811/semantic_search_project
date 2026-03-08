from sklearn.datasets import fetch_20newsgroups

data = fetch_20newsgroups(subset="all")

documents = data.data
labels = data.target

print("Total documents:", len(documents))