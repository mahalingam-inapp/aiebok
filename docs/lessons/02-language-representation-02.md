# Corpora and Text Pipelines

**Lesson ID:** `02-language-representation-02`

## Objective

Learn how collection, encoding, normalization, language detection, segmentation, privacy, and provenance shape every downstream model.

## Read

- Primary: [Corpora and Text Pipelines](../books/03-language-and-representation/02-corpora-and-text-pipelines.md)

## Core concepts

- [Unicode](../concepts/cards/unicode.md)
- [normalization](../concepts/cards/normalization.md)
- [corpora](../concepts/cards/corpora.md)

## Exercise

Run the normalization example with composed and decomposed café. Add a format character case. Store the original alongside the normalized form and record which changes are deliberate.

## Practice

- [Run the matching lab](../labs/0302-corpora-and-text-pipelines.md).

## Check yourself

1. One copy of café uses a combining accent. What does NFC do to the two spellings in the example?
2. Why does the zero-width character in the PTO example survive?
3. What would you store so another reader can reproduce what happened?

??? question "Answer guidance"
    1. It converts both canonically equivalent strings to the same form.
    2. NFC composes equivalent Unicode sequences. Removing format characters requires a separate, deliberate policy.
    3. Preserve the original text and record the normalization rule or version used for indexing.
