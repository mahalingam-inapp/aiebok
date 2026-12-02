# Lab 9.5 — Human-Centered AI UX

## Objective

Sketch a confirmation panel for one proposed change. Show its exact target and source, a cancel path, and either undo or a clear explanation that the effect is permanent.

## Prerequisites

Book [AI Software and Product Engineering](../books/09-ai-software-and-product-engineering/index.md), chapter 5.

## Run

```bash
python labs/0905-human-centered-ai-ux/main.py
python -m pytest labs/0905-human-centered-ai-ux/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A user is about to approve a generated record. Where should they see supporting evidence?
2. If the action cannot be undone, what should the interface expose before confirmation?
3. What could a usability test record?

??? question "Answer guidance"
    1. Place it next to the claim and approval decision.
    2. The precise effect, target, and relevant uncertainty. Offer review or cancel before applying it.
    3. Whether users catch a plausible error and can reverse or stop the action without help.
