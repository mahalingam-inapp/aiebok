# RAG Generation and Citations

**Lesson ID:** `06-knowledge-systems-05`

## Objective

Construct grounded prompts, handle missing evidence, attribute claims, validate citations, and avoid unsupported synthesis.

## Read

- Primary: [RAG Generation and Citations](../books/06-knowledge-and-retrieval-systems/05-rag-generation-and-citations.md)

## Core concepts

- [grounded generation](../concepts/cards/grounded-generation.md)
- [abstention](../concepts/cards/abstention.md)
- [citation precision](../concepts/cards/citation-precision.md)

## Exercise

Change the answer in the citation fixture while keeping its source ID. Test a wrong number and a wrong unit, and show the abstention when the source is absent.

## Practice

- [Run the matching lab](../labs/0605-rag-generation-and-citations.md).

## Check yourself

1. A source states 30 days. The answer says 30 hours. Should the citation pass?
2. Does a valid source ID prove the cited passage supports the answer?
3. What is the appropriate behavior when there is no usable source?

??? question "Answer guidance"
    1. No. The unit changes the meaning.
    2. No. Check the precise passage and its revision against the claim.
    3. Abstain or ask for the missing information without inventing a source.
