# Sequence Models Before Transformers

**Lesson ID:** `03-transformers-01`

## Objective

Understand n-grams, recurrent networks, LSTMs, encoder–decoder models, bottlenecks, and why long-range dependencies and serial computation were difficult.

## Read

- Primary: [Sequence Models Before Transformers](../books/04-transformers-and-foundation-models/01-sequence-models-before-transformers.md)

## Core concepts

- [n-grams](../concepts/cards/n-grams.md)
- [RNNs](../concepts/cards/rnns.md)
- [LSTMs](../concepts/cards/lstms.md)

## Exercise

List the candidates returned from the bigram example. Construct two prefixes with the same final token but different required next tokens and show why a bigram cannot distinguish them.

## Practice

- [Run the matching lab](../labs/0401-sequence-models-before-transformers.md).

## Check yourself

1. A bigram model conditions on one previous token. Can it distinguish two different histories ending in the same token?
2. Why might a recurrent model still struggle to use a fact from much earlier in a long ticket?
3. How would you compare the models on that limitation?

??? question "Answer guidance"
    1. It assigns both histories the same next-token distribution.
    2. Its hidden state must carry that information across many updates. Early details can be lost.
    3. Evaluate on the same held-out cases where the answer depends on an early fact and control for corpus and final context.
