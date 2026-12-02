# Inference and Sampling

**Lesson ID:** `03-transformers-05`

## Objective

Trace logits, softmax, temperature, top-k, top-p, streaming, batching, KV cache, prefix cache, and speculative decoding.

## Read

- Primary: [Inference and Sampling](../books/04-transformers-and-foundation-models/05-inference-and-sampling.md)

## Core concepts

- [logits](../concepts/cards/logits.md)
- [sampling](../concepts/cards/sampling.md)
- [temperature](../concepts/cards/temperature.md)

## Exercise

Keep logits fixed and print their probabilities at two temperatures. Compare the probabilities rather than comparing a single random draw.

## Practice

- [Run the matching lab](../labs/0405-inference-and-sampling.md).

## Check yourself

1. The logits are fixed. What happens to the leading token's probability when temperature falls?
2. What is cached during autoregressive decoding?
3. What is a deterministic token-selection baseline under fixed logits?

??? question "Answer guidance"
    1. It increases when there is a unique largest logit.
    2. Keys and values for prior tokens in the same sequence. Reusing prefixes across separate requests is an additional optimization.
    3. Greedy selection takes the maximum at each step with a defined tie-break.
