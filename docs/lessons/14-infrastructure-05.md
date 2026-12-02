# Post-Training Methods

**Lesson ID:** `14-infrastructure-05`

## Objective

Understand supervised fine-tuning, LoRA, QLoRA, preference data, RLHF, DPO, distillation, and model merging.

## Read

- Primary: [Post-Training Methods](../books/11-training-serving-and-ai-operations/02-post-training-methods.md)

## Core concepts

- [SFT](../concepts/cards/sft.md)
- [LoRA](../concepts/cards/lora.md)
- [QLoRA](../concepts/cards/qlora.md)

## Exercise

Create one example reference answer and one preferred/rejected pair for the same synthetic request. Explain which method would use each and define a held-out regression case.

## Practice

- [Run the matching lab](../labs/1102-post-training-methods.md).

## Check yourself

1. You have correct reference responses for many requests. Which training signal can use them directly?
2. What extra data does preference training need?
3. What should be checked before deploying either adapted model?

??? question "Answer guidance"
    1. Supervised fine-tuning.
    2. Pairs or rankings with documented preferences for the same input.
    3. Evaluate the same held-out target tasks and unrelated capabilities for regression.
