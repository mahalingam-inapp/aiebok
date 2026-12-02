# Context Poisoning

## Core explanation

Context poisoning inserts false or misleading evidence into retrieval or memory stores to manipulate outputs. Integrity controls on indexes and ingestion are defenses.

## Example

An attacker uploads a fake policy PDF to skew answers about refund eligibility.

## Check your understanding

Monitor ingest sources, sign documents, and detect anomalous embedding clusters post-ingest.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Authorization](../../concepts/cards/authorization.md)
- [Instruction Conflict](../../concepts/cards/instruction-conflict.md)
- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Provenance](../../concepts/cards/provenance.md)

## Related chapters

- [05 Context Failure And Security](../../books/05-prompt-and-context-engineering/05-context-failure-and-security.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
