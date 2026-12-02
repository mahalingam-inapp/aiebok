# Computer Use and Embodied Action

**Lesson ID:** `17-multimodal-04`

## Objective

Model perception–action loops, UI grounding, coordinate and semantic actions, recovery, permissions, and physical-world constraints.

## Read

- Primary: [Computer Use and Embodied Action](../books/13-multimodal-and-frontier-systems/04-computer-use-and-embodied-action.md)

## Core concepts

- [computer use](../concepts/cards/computer-use.md)
- [visual grounding](../concepts/cards/visual-grounding.md)
- [action spaces](../concepts/cards/action-spaces.md)

## Exercise

On a mock interface, specify a reversible preview and a state-changing confirmation. Show what information an approver sees and when an interrupted effect can be retried.

## Practice

- [Run the matching lab](../labs/1304-computer-use-and-embodied-action.md).

## Check yourself

1. A confirmation screen moves after a UI redesign. Should a dry-run harness replay saved coordinates?
2. What should happen before a synthetic confirmation would change state?
3. How can recovery avoid repeating an already completed action?

??? question "Answer guidance"
    1. No. Resolve the intended control again using its label or structure and verify the page.
    2. Show the target and proposed action, require explicit approval, and record the outcome.
    3. Inspect the resulting state or use a durable idempotency key before retrying.
