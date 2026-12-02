# Language and Representation

Technical course 03 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand how language becomes computable representations and why embeddings enable semantic systems.

[Start the first lecture](01-why-language-is-hard.md){ .md-button .md-button--primary .study-start data-course="03-language-and-representation" }
[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ .md-button download }

## Practice case · The library card that goes by three names

Marisol runs a library’s multilingual help desk. Patrons call the same borrowing card a reader card, a library pass, or the local-language equivalent. A policy search that works for staff using official terms returns an unrelated event pass for visitors. The librarian asks the engineering team to preserve regional variation while giving patrons a source they can verify.

This fictional case continues through the lectures.

For a documented comparison, read [Who gets left out of a transcript?](../../casebook/speech-recognition.md).

## Entry prerequisites

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Course outline

### Language and corpus preparation

- [01 · Why Language Is Hard](01-why-language-is-hard.md){ .study-lecture data-lecture="01-why-language-is-hard.md" }
- [02 · Corpora and Text Pipelines](02-corpora-and-text-pipelines.md){ .study-lecture data-lecture="02-corpora-and-text-pipelines.md" }

**Checkpoint**

Write an ambiguous search query. Normalize two spelling variants without discarding their original source text.

??? success "Compare your answer"
    For “Can I roll PTO?”, record whether the user means carryover or cash-out. Use NFC for composed and decomposed accents and retain the original records.

### Tokens and representations

- [03 · Tokenization](03-tokenization.md){ .study-lecture data-lecture="03-tokenization.md" }
- [04 · From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md){ .study-lecture data-lecture="04-from-sparse-features-to-embeddings.md" }

**Checkpoint**

Compare the visible tokens for two search queries. Identify a distinct word that should retrieve the same policy.

??? success "Compare your answer"
    Record the units emitted by the same tokenizer. “Credentials” can mean something close to “password” for retrieval even when the lexical tokens differ.

### Search and indexing

- [05 · Similarity and Vector Search](05-similarity-and-vector-search.md){ .study-lecture data-lecture="05-similarity-and-vector-search.md" }
- [06 · Embedding Systems in Production](06-embedding-systems-in-production.md){ .study-lecture data-lecture="06-embedding-systems-in-production.md" }

**Checkpoint**

Record the top document for a token-overlap query and a synonym-only query. Explain the difference.

??? success "Compare your answer"
    The exact terms can match the password document. A synonym-only query gives zero lexical overlap in the fixture, so any first result is a tie-break.

## Notebook workshop

Compare a direct password query with an alternate wording that shares no indexed terms. Use the scores to motivate a dense retrieval baseline.

The outage document should rank highest because it shares the query's weighted terms; the example also exposes the limits of lexical features. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/03-tokenization-vectors.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook policy snippets, the direct password query, and the query 'credentials forgotten'. Add a dated decoy policy with overlapping keywords. [Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download }.

### What to submit

Submit an indexing and search notebook with a lexical baseline and a second ranking rule. A synonym dictionary is sufficient as a first comparison. Include a table with the expected and actual top result for each query.

### How to check your work

The password policy should remain first for its exact terms. Show how the lexical baseline behaves when there is no overlap and how the second rule handles that case and the decoy.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
