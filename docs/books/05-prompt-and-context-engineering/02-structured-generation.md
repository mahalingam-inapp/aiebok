# 5.2 — Structured Generation

<p class="study-position" data-course="05-prompt-and-context-engineering" data-lecture="02-structured-generation.md">Instructions and output contracts · Lecture 2 of 6</p>

[← Instructions That Work](01-instructions-that-work.md) · [Course outline](index.md#course-outline){ .study-overview } · [Context Construction →](03-context-construction.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instructions and output contracts**

    - [Instructions That Work](01-instructions-that-work.md)
    - **Structured Generation** (current)

    **Context and memory**

    - [Context Construction](03-context-construction.md)
    - [Conversation and Memory](04-conversation-and-memory.md)

    **Trust and prompt operations**

    - [Context Failure and Security](05-context-failure-and-security.md)
    - [Prompt and Context Operations](06-prompt-and-context-operations.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Why this chapter exists

Use schemas, constrained decoding, validation, repair, retries, and typed application boundaries.

## A valid field can still be a false commitment

An output includes a valid date format and the right room number. The date came from the assistant’s guess.

Use schema validation for required fields and format. Separately verify assertions against the source. An explicit unknown value lets the reviewer distinguish a pending date from one that the schedule confirms.

!!! note "Enduring principle"
    Free-form model output must become validated data before software trusts it.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Model output</li><li>Parse the structure</li><li>Validate fields and rules</li><li>Accept or fall back</li></ol>

## Core concepts

### Json Schema

JSON Schema declares required fields, types, and constraints that validators enforce after model generation. It turns free-form text into typed data boundaries. See the [Json Schema concept card](../../concepts/cards/json-schema.md).

**Example:** Rejecting payloads where 'total' is a string prevents silent accounting errors from plausible JSON.

**Evidence of understanding:** Validate three intentionally invalid payloads and confirm distinct error reasons.

### Structured Output

Structured output forces models to emit machine-parseable formats—JSON, XML, tool calls—via prompting or constrained decoding. Parsers must still validate because models can violate schema. See the [Structured Output concept card](../../concepts/cards/structured-output.md).

**Example:** An invoice extractor returns JSON fields consumed directly by ERP ingestion.

**Evidence of understanding:** Measure schema pass rate on 200 adversarial and normal inputs post-generation.

### Validation

Validation checks model outputs against schemas, business rules, and safety policies before downstream use. It belongs in application code, not trust in model compliance. See the [Validation concept card](../../concepts/cards/validation.md).

**Example:** A date field must parse as ISO-8601 and fall within contract term bounds.

**Evidence of understanding:** Define ten validation rules and report pass rate on production sample weekly.

### Repair

Repair loops attempt to fix invalid model outputs—re-prompting with errors, partial parsing, or constrained retries. They improve yield but add latency and cost. See the [Repair concept card](../../concepts/cards/repair.md).

**Example:** When JSON is malformed, a repair prompt includes the parse error and asks for correction.

**Evidence of understanding:** Track repair success rate and average extra tokens per successful repair.

### Retries

Retries re-invoke models or tools after transient failures or validation misses, with backoff and limits. Unbounded retries cause runaway cost and duplicate side effects. See the [Retries concept card](../../concepts/cards/retries.md).

**Example:** Three retries with exponential backoff on 429 rate limits recover most requests without overload.

**Evidence of understanding:** Cap retries at N and measure success rate versus total token spend.

## Worked example

**Situation:** Finance wants invoice fields extracted from email text into ERP JSON; free-form model output breaks downstream automation.

**Baseline:** Ask model to "return JSON" without schema—malformed keys and string amounts.

**Application:** Define JSON Schema, use constrained decoding or parse-repair loop, validate types, retry with error feedback, wrap in typed application boundary raising on invalid payloads.

**Test cases:** (1) Normal: well-formed invoice email. (2) Boundary: missing optional field. (3) Adversarial: extra fields attempting SQL injection in string values.

**Measurement:** Schema validation pass rate, repair attempts per doc, ERP import error rate.

**Design question:** Where should validation live—inside the model prompt or in application code after generation?

## Worked walkthrough

### Walk a response through three independent checks

The processing path begins with text, while the next component needs a value with a declared type. First parse the response. A missing brace is a syntax failure. Then apply the contract. A numeric string, boolean where a number is expected, or unexpected field can be valid JSON and still fail that contract.

Finally test the value against the authorized source and workflow rule. A well-formed decimal can describe the wrong amount. A schema that says amount must be a number cannot establish that it matches the invoice. Keep that failure distinct so the operator can trace whether the problem is parsing, field shape, or factual support.

A bounded repair can reformat a recoverable response and then rerun the same checks. Set a limit before invoking the model. If the only evidence is an invalid or unsupported value, report the failure and route to review before any write. A retry that changes both shape and meaning needs to be checked for both.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import isfinite

def validate(payload):
    if not isinstance(payload, dict) or set(payload) != {"total"}:
        return False
    total = payload["total"]
    return type(total) in (int, float) and isfinite(total)

cases = [(12.5, True), ("12.50", False), (True, False), (float("inf"), False)]
for total, expected in cases:
    assert validate({"total": total}) == expected
assert not validate({"total": 12.5, "unexpected": 1})
print("validated", len(cases) + 1, "cases")
```

**Read the result.** The validator rejects a numeric string, a boolean, a non-finite value, and an extra field. Parsing JSON and enforcing a contract are separate steps.

## Engineering practice

Run the validator against a valid response, invalid JSON, and a wrong field type. Add a valid value with a wrong source and identify the separate factual check it needs.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 5.2](../../labs/0502-structured-generation.md) for the local commands and test scaffold.

## Knowledge check

1. A response is valid JSON but gives a date as a list. Which check catches it?
2. The date is a string but conflicts with the policy. Which check catches that?
3. What should happen when a bounded repair cannot produce a valid result?

??? question "Answer guidance"
    1. Validate against the output schema.
    2. Compare the parsed value with the authoritative policy. A type check cannot establish factual support.
    3. Return a failure or review outcome and avoid applying the invalid response.

## Failure clinic

**Diagnosis exercise:** The date is a string but conflicts with the policy. Which check catches that?

??? question "Diagnosis guidance"
    Compare the parsed value with the authoritative policy. A type check cannot establish factual support.

## Evidence and further study

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

## Continue

[← Instructions That Work](01-instructions-that-work.md) · [Course outline](index.md#course-outline){ .study-overview } · [Context Construction →](03-context-construction.md)
{: .study-directions .study-directions--footer }
