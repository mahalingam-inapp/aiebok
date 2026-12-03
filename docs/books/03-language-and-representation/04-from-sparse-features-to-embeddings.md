# 3.4 — From Sparse Features to Embeddings

<p class="study-position" data-course="03-language-and-representation" data-lecture="04-from-sparse-features-to-embeddings.md">Tokens and representations · Lecture 4 of 6</p>

[← Tokenization](03-tokenization.md) · [Course outline](index.md#course-outline){ .study-overview } · [Similarity and Vector Search →](05-similarity-and-vector-search.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Language and corpus preparation**

    - [Why Language Is Hard](01-why-language-is-hard.md)
    - [Corpora and Text Pipelines](02-corpora-and-text-pipelines.md)

    **Tokens and representations**

    - [Tokenization](03-tokenization.md)
    - **From Sparse Features to Embeddings** (current)

    **Search and indexing**

    - [Similarity and Vector Search](05-similarity-and-vector-search.md)
    - [Embedding Systems in Production](06-embedding-systems-in-production.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Why this chapter exists

Move from one-hot vectors, n-grams, TF–IDF, and BM25 to learned dense representations.

## When exact words are an asset

A permit guide mentions form R14. Similar language appears in three other forms. A dense result is semantically close but points to R40 rather than R14.

Use exact term and identifier evidence alongside dense retrieval. Favor semantic similarity for wording variation and preserve lexical signals for named entities and codes. Label both query types so the team can see where each approach helps.

!!! note "Enduring principle"
    Different representations preserve different relationships; no representation is universally best.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Documents</li><li>Compare term weights and learned vectors</li><li>Rank matches</li></ol>

## Core concepts

### One-Hot Vectors

One-hot vectors encode categorical items as sparse binary indicators—simple but high-dimensional and semantically blind. They remain baselines for small categorical features. See the [One-Hot Vectors concept card](../../concepts/cards/one-hot-vectors.md).

**Example:** Encoding 10k product IDs as one-hot vectors is impractical; embeddings replace them at scale.

**Evidence of understanding:** Compare memory and lookup time for one-hot versus learned embedding on the same catalog size.

### TF–IDF

TF–IDF weights terms by local frequency and inverse document frequency, highlighting discriminative words in sparse retrieval. It is a strong lexical baseline before dense methods. See the [TF–IDF concept card](../../concepts/cards/tf-idf.md).

**Example:** Searching 'PTO accrual cap' ranks handbook sections containing rare terms 'accrual' and 'cap' highly.

**Evidence of understanding:** Measure recall@10 on 30 keyword-heavy queries against a dense baseline.

### BM25

BM25 ranks documents by weighted term frequency with length normalization and term-frequency saturation. Extra keyword repetition helps less over time compared to raw TF. See the [BM25 concept card](../../concepts/cards/bm25.md).

**Example:** A policy ID in the query should rank the exact section above generic overview pages.

**Evidence of understanding:** Report recall@k on identifier-heavy queries versus a dense-only retriever.

### Word Embeddings

Word embeddings map tokens to dense vectors where semantic similarity corresponds to geometric proximity. They enable arithmetic analogies and feed neural NLP stacks. See the [Word Embeddings concept card](../../concepts/cards/word-embeddings.md).

**Example:** 'King' − 'man' + 'woman' ≈ 'queen' in classic Word2Vec demonstrations of linear structure.

**Evidence of understanding:** Evaluate nearest neighbors for 20 domain terms and have experts rate relevance.

### Sentence Embeddings

Sentence embeddings encode whole utterances into vectors for semantic search and clustering. Quality depends on training objective and domain match. See the [Sentence Embeddings concept card](../../concepts/cards/sentence-embeddings.md).

**Example:** Embedding employee questions matches handbook paraphrases even without shared keywords.

**Evidence of understanding:** Benchmark recall@5 on paraphrase pairs with hard negative passages in the index.

## Worked example

**Situation:** Employees query "work from home equipment stipend" but policies use "remote office allowance." Lexical search misses relevant paragraphs.

**Baseline:** BM25 over stemmed terms—weak on paraphrase.

**Application:** Implement TF–IDF vectors for policies, compare cosine retrieval vs BM25 on a 30-query eval set, then contrast with dense embedding lab results on hard paraphrases.

**Test cases:** (1) Normal: shared keyword "stipend." (2) Boundary: query with acronym only. (3) Adversarial: query matches wrong doc via high-IDF junk terms ("pursuant", "herein").

**Measurement:** Recall@5 for lexical vs dense on paraphrase slice; average query latency.

**Design question:** For which query types would you still prefer sparse TF–IDF over embeddings in production?

## Worked walkthrough

### Work out why the allowance document wins

The query contains equipment and allowance. In the allowance document, equipment occurs twice and allowance once. In the deadline document, equipment occurs once and allowance is absent. Under the fixture's smoothed weights, equipment appears in both records and gets an inverse-document-frequency factor of 1. Allowance appears once and contributes about 1.405 to the first record. The scores are therefore about 3.405 and 1.

The extra allowance term carries useful exact evidence. If the request uses reimbursement instead of allowance, the pure lexical score for that particular term is zero. An embedding can bring such wording closer, while a lexical baseline can retain the advantage on policy identifiers, part numbers, and spelling-sensitive names. Neither score by itself says the underlying policy is current.

Compare one exact-ID query and one paraphrase against the same labeled source. If adding dense retrieval recovers the paraphrase but pushes the exact ID below a decoy, retain both results separately. The ranking change is a trade between two workloads that an average can conceal.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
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
```

**Read the result.** The allowance document wins because it repeats equipment and contains the rarer query term allowance. The demonstration compares lexical weights. An embedding baseline would be tested on paraphrases using the same labels.

## Engineering practice

Add a third document containing the rare term to the toy corpus. Compare its weight before and after. Keep raw term count in the comparison.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 3.4](../../labs/0304-from-sparse-features-to-embeddings.md) for the local commands and test scaffold.

## Knowledge check

1. In the toy score, allowance is 3.405 and deadlines is 1.0. Which term has more weight?
2. A query uses a synonym absent from the source. What happens to a pure term-overlap score for that term?
3. Which additional test would guard against losing exact identifiers when adding dense retrieval?

??? question "Answer guidance"
    1. Allowance.
    2. That term contributes no exact overlap.
    3. Add queries containing exact policy or ticket IDs and compare top-rank correctness against the lexical baseline.

## Failure clinic

**Diagnosis exercise:** A query uses a synonym absent from the source. What happens to a pure term-overlap score for that term?

??? question "Diagnosis guidance"
    That term contributes no exact overlap.

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← Tokenization](03-tokenization.md) · [Course outline](index.md#course-outline){ .study-overview } · [Similarity and Vector Search →](05-similarity-and-vector-search.md)
{: .study-directions .study-directions--footer }
