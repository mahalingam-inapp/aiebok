# Model Families and Selection

**Lesson ID:** `03-transformers-06`

## Objective

Compare base, instruction, reasoning, code, embedding, reranking, reward, safety, speech, vision, and diffusion models.

## Read

- Primary: [Model Families and Selection](../books/04-transformers-and-foundation-models/06-model-families-and-selection.md)

## Core concepts

- [instruction tuning](../concepts/cards/instruction-tuning.md)
- [reasoning models](../concepts/cards/reasoning-models.md)
- [multimodal models](../concepts/cards/multimodal-models.md)

## Exercise

Write down the example router's costs for its low- and high-risk cases. Add a case where the cheapest option misses a required behavior and define a measurement that would establish whether it is eligible.

## Practice

- [Run the matching lab](../labs/0406-model-families-and-selection.md).

## Check yourself

1. A routing example sends the low-risk request to a cheaper model. Does the example measure its quality?
2. A feature only needs to rank the three best policy passages. Which kind of model can you try first?
3. What evidence would justify changing the router?

??? question "Answer guidance"
    1. No. Its cost table and rules illustrate the decision.
    2. A retrieval model such as an embedding encoder, with a reranker if the evaluation supports it.
    3. Compare candidate routes on the same cases, including critical errors, cost, latency, and fallback decisions.
