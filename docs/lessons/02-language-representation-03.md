# Tokenization

**Lesson ID:** `02-language-representation-03`

## Objective

Understand character, word, and subword tokenization; BPE, WordPiece, and SentencePiece; and the impact on cost, latency, languages, and code.

## Read

- Primary: [Tokenization](../books/03-language-and-representation/03-tokenization.md)

## Core concepts

- [vocabulary](../concepts/cards/vocabulary.md)
- [subwords](../concepts/cards/subwords.md)
- [BPE](../concepts/cards/bpe.md)

## Exercise

Follow the toy pair counts. Change one repeated pair and predict which pair wins. Keep a tie-breaking rule you can apply by hand.

## Practice

- [Run the matching lab](../labs/0303-tokenization.md).

## Check yourself

1. The toy tokenizer counts four occurrences of 00. What becomes a merge candidate?
2. Does the tokenizer's toy output tell you the token count for a hosted model?
3. What would you measure when comparing two tokenizers on English and Finnish examples?

??? question "Answer guidance"
    1. The adjacent symbols 0 and 0.
    2. No. Counts depend on the deployed model's vocabulary and rules.
    3. Run both real tokenizers on the same examples and compare token counts and preservation of relevant words or identifiers.
