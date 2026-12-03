# 3.2 — Corpora and Text Pipelines

<p class="study-position" data-course="03-language-and-representation" data-lecture="02-corpora-and-text-pipelines.md">Language and corpus preparation · Lecture 2 of 6</p>

[← Why Language Is Hard](01-why-language-is-hard.md) · [Course outline](index.md#course-outline){ .study-overview } · [Tokenization →](03-tokenization.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Language and corpus preparation**

    - [Why Language Is Hard](01-why-language-is-hard.md)
    - **Corpora and Text Pipelines** (current)

    **Tokens and representations**

    - [Tokenization](03-tokenization.md)
    - [From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md)

    **Search and indexing**

    - [Similarity and Vector Search](05-similarity-and-vector-search.md)
    - [Embedding Systems in Production](06-embedding-systems-in-production.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Why this chapter exists

Learn how collection, encoding, normalization, language detection, segmentation, privacy, and provenance shape every downstream model.

## Preserve the distinction the source author made

A cleanup job strips accents and punctuation from each policy title. Deduplication now collapses two distinct records, and one community group loses its language edition.

Keep original source text and use normalized copies for lookup. Record language, revision, and transformations as provenance. Compare cases before and after normalization so a gain in matching does not hide a loss of access.

!!! note "Enduring principle"
    Representation quality cannot recover information destroyed during ingestion.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Raw document</li><li>Normalize and deduplicate</li><li>Split by source</li><li>Record lineage</li></ol>

## Core concepts

### Unicode

Unicode assigns code points to characters across scripts; mishandling causes mojibake, broken tokens, and security bypasses via homoglyphs. See the [Unicode concept card](../../concepts/cards/unicode.md).

**Example:** Normalizing NFC versus NFD changes string equality for accented characters in user names.

**Evidence of understanding:** Run ingestion on ten multilingual samples and verify round-trip display matches source glyphs.

### Normalization

Text normalization lowercases, strips diacritics, standardizes whitespace, and canonicalizes equivalents before indexing or tokenization. Over-normalization destroys discriminative identifiers. See the [Normalization concept card](../../concepts/cards/normalization.md).

**Example:** Collapsing hyphens in SKUs merges distinct product codes; preserving case matters for camelCase APIs.

**Evidence of understanding:** Compare retrieval recall with and without aggressive normalization on identifier-heavy queries.

### Corpora

Corpora are curated text collections whose composition, licensing, and bias shape every downstream model. Provenance and consent determine legal and ethical use. See the [Corpora concept card](../../concepts/cards/corpora.md).

**Example:** Training on public forums without filtering includes toxic threads that surface in generations.

**Evidence of understanding:** Document source, license, date range, and language distribution in a corpus card.

### Segmentation

Segmentation splits text into sentences, paragraphs, or utterances for processing pipelines. Wrong boundaries merge unrelated content or split entities across chunks. See the [Segmentation concept card](../../concepts/cards/segmentation.md).

**Example:** Legal documents need section-aware segmentation so clauses are not cut mid-sentence.

**Evidence of understanding:** Measure boundary error rate on 50 manually segmented pages including tables and lists.

### Data Provenance

Data provenance records origin, transformations, timestamps, and responsible parties for each document. It enables audit, takedown, and debugging retrieval mistakes. See the [Data Provenance concept card](../../concepts/cards/data-provenance.md).

**Example:** Knowing a policy chunk came from v3.2 PDF page 14—not an outdated wiki—fixes wrong answers.

**Evidence of understanding:** Every retrieved chunk should carry source URI, version, and ingest timestamp in metadata.

## Worked example

**Situation:** The policy corpus mixes UTF-8 PDFs, legacy Windows-1252 exports, and chat logs pasted into tickets. Search quality varies wildly by source.

**Baseline:** Lowercase and split on whitespace only—breaks on composed characters and mojibake.

**Application:** Build normalization pipeline: NFC Unicode normalization, language detection, sentence segmentation, PII redaction logging, and provenance tags (source system, ingest time, author).

**Test cases:** (1) Normal: clean UTF-8 markdown policy. (2) Boundary: Turkish dotted/dotless I casing. (3) Adversarial: zero-width joiners hiding banned terms from indexers.

**Measurement:** Character preservation rate, false language-detection rate, and downstream retrieval MRR before/after pipeline.

**Design question:** Which normalization step is irreversible and therefore requires archived raw copies?

## Worked walkthrough

### Normalize a copy and keep the evidence

The character é can be stored as one code point or as e followed by a combining accent. Both can look identical in the interface. The two café strings in the code have different original lengths and become equal under NFC. That is canonical equivalence: there is a well-defined transformation preserving their Unicode meaning.

The third input contains a zero-width character inside PTO. NFC leaves it in place because canonical composition does not remove format characters. A team might deliberately remove certain invisible characters for searching machine-generated policy IDs, but some scripts use such characters meaningfully. Make that a documented transformation with test cases rather than applying it to all text.

Keep the input record and an indexed copy with the normalization version, language, and source locator. After a transformation change, rerun a set of known identifiers and multilingual terms and compare ranks. If an exact reference stopped matching, inspect the serialized text and token sequence before changing the embedding model.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
import unicodedata

samples = ("caf\u00e9", "cafe\u0301", "PT\u200bO policy")
normalized = [unicodedata.normalize("NFC", text) for text in samples]
assert samples[0] != samples[1] and normalized[0] == normalized[1]
assert "\u200b" in normalized[2]
for raw, nfc in zip(samples, normalized):
    print(ascii(raw), "->", ascii(nfc), len(raw), len(nfc))
```

**Read the result.** The two representations of café become equal under NFC. The zero-width separator in the third string survives, so normalization is one step of a text policy.

## Engineering practice

Run the normalization example with composed and decomposed café. Add a format character case. Store the original alongside the normalized form and record which changes are deliberate.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 3.2](../../labs/0302-corpora-and-text-pipelines.md) for the local commands and test scaffold.

## Knowledge check

1. One copy of café uses a combining accent. What does NFC do to the two spellings in the example?
2. Why does the zero-width character in the PTO example survive?
3. What would you store so another reader can reproduce what happened?

??? question "Answer guidance"
    1. It converts both canonically equivalent strings to the same form.
    2. NFC composes equivalent Unicode sequences. Removing format characters requires a separate, deliberate policy.
    3. Preserve the original text and record the normalization rule or version used for indexing.

## Failure clinic

**Diagnosis exercise:** Why does the zero-width character in the PTO example survive?

??? question "Diagnosis guidance"
    NFC composes equivalent Unicode sequences. Removing format characters requires a separate, deliberate policy.

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← Why Language Is Hard](01-why-language-is-hard.md) · [Course outline](index.md#course-outline){ .study-overview } · [Tokenization →](03-tokenization.md)
{: .study-directions .study-directions--footer }
