# Tool Success

## Core explanation

Tool success rate tracks correct schema, auth, execution, and useful results from tool calls. It isolates integration failures from model reasoning.

## Example

60% tool success with high answer quality still blocks reliable agents.

## Check your understanding

Log tool error taxonomy—validation, timeout, 403—and set minimum success rate gate.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Component Evals](../../concepts/cards/component-evals.md)
- [End To End Evals](../../concepts/cards/end-to-end-evals.md)
- [Faithfulness](../../concepts/cards/faithfulness.md)
- [Retrieval Metrics](../../concepts/cards/retrieval-metrics.md)

## Related chapters

- [03 Evaluation By System Stage](../../books/10-evaluation-safety-and-governance/03-evaluation-by-system-stage.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
