# 3.3 — Tokenization

<p class="study-position" data-course="03-language-and-representation" data-lecture="03-tokenization.md">Tokens and representations · Lecture 3 of 6</p>

[← Corpora and Text Pipelines](02-corpora-and-text-pipelines.md) · [Course outline](index.md#course-outline){ .study-overview } · [From Sparse Features to Embeddings →](04-from-sparse-features-to-embeddings.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Language and corpus preparation**

    - [Why Language Is Hard](01-why-language-is-hard.md)
    - [Corpora and Text Pipelines](02-corpora-and-text-pipelines.md)

    **Tokens and representations**

    - **Tokenization** (current)
    - [From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md)

    **Search and indexing**

    - [Similarity and Vector Search](05-similarity-and-vector-search.md)
    - [Embedding Systems in Production](06-embedding-systems-in-production.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Why this chapter exists

Understand character, word, and subword tokenization; BPE, WordPiece, and SentencePiece; and the impact on cost, latency, languages, and code.

## One character is not always one token

Two translated help requests have similar character counts. One consistently uses many more tokens in a model. The longer token sequence is truncated when the chatbot adds instructions and retrieved evidence.

Inspect tokenization with actual examples for each locale, then budget outputs and context accordingly. Monitoring characters alone will miss a token-boundary effect that people experience as shorter or less grounded answers.

!!! note "Enduring principle"
    Tokenization is an engineering boundary that determines what units the model can efficiently process.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Text</li><li>Apply vocabulary rules</li><li>Produce token IDs</li><li>Count against the budget</li></ol>

## Core concepts

### Vocabulary

Vocabulary is the set of tokens a model or index recognizes; out-of-vocabulary items become unknown or split subwords. Size trades coverage against memory and sparsity. See the [Vocabulary concept card](../../concepts/cards/vocabulary.md).

**Example:** A 32k BPE vocabulary handles common English and code fragments but may fragment rare product SKUs.

**Evidence of understanding:** Measure OOV rate on production queries and track how subword splits affect identifier retrieval.

### Subwords

Subword units split rare words into frequent pieces so models handle morphology and typos without huge vocabularies. Splitting affects cost, semantics, and cross-lingual behavior. See the [Subwords concept card](../../concepts/cards/subwords.md).

**Example:** 'unhappiness' may become ['un', 'happiness'] preserving morphemes better than character splits.

**Evidence of understanding:** Compare token counts for 100 product names under word versus BPE tokenizers.

### BPE

Byte-pair encoding iteratively merges frequent symbol pairs to build a subword vocabulary from corpus statistics. It balances compression and interpretability for LLM tokenizers. See the [BPE concept card](../../concepts/cards/bpe.md).

**Example:** Training BPE on code-heavy corpora merges operators like '=>' into single tokens, saving context budget.

**Evidence of understanding:** Train a toy BPE on 1MB text and report compression ratio versus character count.

### SentencePiece

SentencePiece trains subword models directly on raw text without pre-tokenization, simplifying multilingual pipelines. It supports unigram and BPE objectives with shared vocabularies. See the [SentencePiece concept card](../../concepts/cards/sentencepiece.md).

**Example:** One SentencePiece model covers Japanese and English in a single vocabulary for multilingual search.

**Evidence of understanding:** Compare segmentation consistency across languages on parallel sentences.

### Token Budgets

Token budgets cap how many tokens each prompt section—system, evidence, user—may consume. Hard budgets prevent silent truncation of safety instructions. See the [Token Budgets concept card](../../concepts/cards/token-budgets.md).

**Example:** Allocating 2k tokens to evidence and 500 to instructions ensures policy text survives long retrievals.

**Evidence of understanding:** Log token counts per section and alert when any section exceeds its budget before send.

## Worked example

**Situation:** The semantic search engine must handle product codes (XR-9000), multilingual policy names, and long compound German words within a fixed token budget.

**Baseline:** Whitespace word tokenizer—splits codes and inflates rare words.

**Application:** Implement toy byte-pair encoding on a small corpus, compare segmentations vs word and character tokenizers, and estimate token cost for top queries.

**Test cases:** (1) Normal: "paid time off accrual cap." (2) Boundary: "XR-9000" as one product token. (3) Adversarial: homoglyph "РTO" (Cyrillic R) vs Latin PTO.

**Measurement:** Tokens per document, OOV rate by language, and retrieval latency proxy vs vocabulary size.

**Design question:** When does subword tokenization help product codes but hurt exact identifier search?

## Worked walkthrough

### Count one merge, then ask what changes downstream

The toy corpus contains XR-9000 twice. In each occurrence, the run of three zeros contributes two adjacent 00 pairs, so the count is four. The code ranks pair candidates from these counts. A full byte-pair encoder would choose a pair, replace nonoverlapping occurrences by a new symbol, and repeat the count over the updated sequences. Counting overlapping pairs and applying nonoverlapping replacements are distinct steps.

The learned vocabulary is only part of a deployed tokenizer. Its normalization, pre-tokenization, special symbols, and tie handling affect the resulting sequence. The fixture's six whitespace units are a useful baseline, but they do not say how many tokens a production model charges for the same string. Try the tokenizer actually paired with that model when you estimate capacity.

Token length matters to throughput, cost, and truncation. Compare the same content in two languages and keep policy IDs and code in a separate group. A shorter sequence can still be a poor fit if the processing pipeline drops distinctions that the model needs for the task.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
corpus = "PTO PTO accrual XR-9000 XR-9000 policy"
words = corpus.split()
pairs = {}
for w in words:
    for i in range(len(w)-1):
        p = w[i:i+2]
        pairs[p] = pairs.get(p, 0) + 1
merge = max(pairs, key=pairs.get)
print("most frequent pair:", merge, "count:", pairs[merge])
print("word token count:", len(words))
```

## Engineering practice

Follow the toy pair counts. Change one repeated pair and predict which pair wins. Keep a tie-breaking rule you can apply by hand.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 3.3](../../labs/0303-tokenization.md) for the local commands and test scaffold.

## Knowledge check

1. The toy tokenizer counts four occurrences of 00. What becomes a merge candidate?
2. Does the tokenizer's toy output tell you the token count for a hosted model?
3. What would you measure when comparing two tokenizers on English and Finnish examples?

??? question "Answer guidance"
    1. The adjacent symbols 0 and 0.
    2. No. Counts depend on the deployed model's vocabulary and rules.
    3. Run both real tokenizers on the same examples and compare token counts and preservation of relevant words or identifiers.

## Failure clinic

**Diagnosis exercise:** Does the tokenizer's toy output tell you the token count for a hosted model?

??? question "Diagnosis guidance"
    No. Counts depend on the deployed model's vocabulary and rules.

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← Corpora and Text Pipelines](02-corpora-and-text-pipelines.md) · [Course outline](index.md#course-outline){ .study-overview } · [From Sparse Features to Embeddings →](04-from-sparse-features-to-embeddings.md)
{: .study-directions .study-directions--footer }
