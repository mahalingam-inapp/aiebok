"""Lab 3.4: From Sparse Features to Embeddings"""

from collections import Counter
from math import log

documents = {
    "allowance": "remote equipment equipment allowance",
    "deadlines": "equipment submission deadline",
}
query = ("equipment", "allowance")

def tfidf(text, term):
    tf = Counter(text.split())[term]
    df = sum(term in doc.split() for doc in documents.values())
    return tf * (1 + log((len(documents) + 1) / (df + 1)))

scores = {name: sum(tfidf(text, term) for term in query) for name, text in documents.items()}
assert scores["allowance"] > scores["deadlines"]
print({name: round(score, 3) for name, score in scores.items()})
