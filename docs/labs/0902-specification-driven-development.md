# Lab 9.2 — Specification-Driven Development

## Objective

Add a missing-evidence acceptance example to the workbook. Show a permissive implementation failing it and a conservative implementation passing it.

## Prerequisites

Book [AI Software and Product Engineering](../books/09-ai-software-and-product-engineering/index.md), chapter 2.

## Run

```bash
python labs/0902-specification-driven-development/main.py
python -m pytest labs/0902-specification-driven-development/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).

### Lab 9.2 — executable contract sample

This lab is the canonical spec-driven exercise. Keep acceptance cases in version control:

```yaml
# specs/lab-0902-acceptance.yaml
cases:
  - input: "grant admin access"
    expect_contains: "require approval"
  - input: "unknown policy"
    expect_contains: "abstain"
```

```bash
python labs/0902-specification-driven-development/main.py
python -m pytest labs/0902-specification-driven-development/test_lab.py -q
openspec validate   # when openspec/ is initialized
```


## Check your understanding

1. A requirement says to refuse approvals without evidence. What sample would make it testable?
2. Where do accepted input types and permission rules belong?
3. How would you tell the test is capable of failing?

??? question "Answer guidance"
    1. Provide a request with missing supporting records and expect a review outcome with no write.
    2. In the validated tool or API contract and its enforcement.
    3. Run it against an intentionally incorrect implementation that approves the unsupported request.
