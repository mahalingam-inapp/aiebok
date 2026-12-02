# Speculative Decoding

## Core explanation

Speculative decoding proposes continuation tokens and verifies them in a block with a target model. A greedy implementation can commit a matching prefix and correct the first mismatch, while stochastic equivalence requires the appropriate acceptance and correction distributions.

## Example

If the third of four draft tokens differs, a greedy check commits two matching tokens and the target token at the third position.

## Check your understanding

Measure accepted tokens per check, end-to-end latency, throughput and target decode equivalence on a fixed workload.

## When to use

Use when a cheap draft tends to predict several tokens the target can accept.

## Limits

Skip when low acceptance or saturated target batches erase gains.

## Common failure modes

- An incorrect sampling correction changes the target distribution.

## Implementation check

- Compare with target-only decoding on the same prompts and settings.


## Related study

- [Run the course practicum](../../courses/reasoning-efficient-inference/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
