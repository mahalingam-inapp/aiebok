# The Agent Loop

**Lesson ID:** `09-agents-02`

## Objective

Connect goal, state, planning, action, observation, reflection, and termination into a bounded state machine.

## Read

- Primary: [The Agent Loop](../books/08-agent-systems/02-the-agent-loop.md)

## Core concepts

- [plan-act-observe](../concepts/cards/plan-act-observe.md)
- [state](../concepts/cards/state.md)
- [reflection](../concepts/cards/reflection.md)

## Exercise

Run the loop with its original budget and then with a smaller budget. Make the completion status distinguish goal reached from budget spent.

## Practice

- [Run the matching lab](../labs/0802-the-agent-loop.md).

## Check yourself

1. The loop has budget three. May it take a fourth action after three failures?
2. A tool denies an action because approval is missing. When is retry appropriate?
3. Which fields let an operator distinguish success from budget exhaustion?

??? question "Answer guidance"
    1. No. End with a resource-limit result and a fallback.
    2. Only when the missing approval has been supplied and verified.
    3. Record the goal status, the number of attempts, and a distinct termination reason.
