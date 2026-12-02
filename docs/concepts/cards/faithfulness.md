# Faithfulness

## Core explanation

Faithfulness checks that generated statements are entailed by retrieved evidence, not hallucinated additions. It is separate from fluency or user satisfaction.

## Example

Correct tone but wrong deductible amount is unfaithful despite readable prose.

## Check your understanding

Use NLI or human rubric on 100 answers; require faithfulness ≥ threshold for release.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Abstention](../../concepts/cards/abstention.md)
- [Answer Validation](../../concepts/cards/answer-validation.md)
- [Citation Precision](../../concepts/cards/citation-precision.md)
- [Component Evals](../../concepts/cards/component-evals.md)

## Related chapters

- [05 Rag Generation And Citations](../../books/06-knowledge-and-retrieval-systems/05-rag-generation-and-citations.md)
- [03 Evaluation By System Stage](../../books/10-evaluation-safety-and-governance/03-evaluation-by-system-stage.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
