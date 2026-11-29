# 6.5 — RAG Generation and Citations

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="05-rag-generation-and-citations.md">Grounded answers and enterprise constraints · Lecture 5 of 6</p>

[← Ranking and Context Selection](04-ranking-and-context-selection.md) · [Course outline](index.md#course-outline){ .study-overview } · [Advanced and Enterprise RAG →](06-advanced-and-enterprise-rag.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - [Knowledge Outside the Model](01-knowledge-outside-the-model.md)
    - [Document Ingestion](02-document-ingestion.md)

    **Retrieval and reranking**

    - [Retrieval](03-retrieval.md)
    - [Ranking and Context Selection](04-ranking-and-context-selection.md)

    **Grounded answers and enterprise constraints**

    - **RAG Generation and Citations** (current)
    - [Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Construct grounded prompts, handle missing evidence, attribute claims, validate citations, and avoid unsupported synthesis.

## A citation can point to the wrong paragraph

The answer quotes $80 and cites the correct document title. The linked paragraph is from the new revision and says $60.

Verify the claim against the exact passage and revision. If the retrieved evidence does not establish what applied on Sunday, make that uncertainty visible and hand the case to Imani.

### Debug the answer in three passes

The purchase happened on Sunday. Imani opens the trace and finds that retrieval returned only the Monday revision. Adding stricter wording to the prompt will not restore evidence the model never received. She writes three checks.

1. **Temporal retrieval** · The same query returns the Friday revision for Sunday and the Monday revision for Tuesday. Record the sources before generation.
2. **Claim support** · Both amounts appear in the corpus. Before showing an answer, verify that the exact quoted passage supports the amount and the effective date together.
3. **Handoff** · In a broken index with only the Monday document, the assistant says it cannot confirm the Sunday limit and gives the employee a route to staff review.

These checks isolate a missing source, a wrong conclusion, and a poor fallback. The learner can now test each change separately. Change the case so that the purchase includes approved field work. Which additional evidence must the answer include before it can cite the exception?

## Learning objectives

- Explain why rag generation and citations matters using the chapter scenario, not abstract definitions alone.
- Trace how **grounded generation** and **abstention** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to answer validation.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    A citation is useful only when it supports the nearby claim and resolves to source evidence.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Claim and retrieved passages</li><li>Check source ID and support</li><li>Answer or abstain</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

### Grounded Generation

Grounded generation conditions answers strictly on provided evidence, refusing when support is insufficient. Prompts and validators enforce cite-or-abstain behavior. See the [Grounded Generation concept card](../../concepts/cards/grounded-generation.md).

**Example:** The model quotes section 4.2 for refund rules instead of inventing a 30-day window.

**Evidence of understanding:** Score faithfulness and abstention rate on cases with and without supporting passages.

### Abstention

Abstention lets a system refuse or defer when confidence is insufficient, routing cases to humans or safer paths. It prevents forced wrong answers on ambiguous inputs. See the [Abstention concept card](../../concepts/cards/abstention.md).

**Example:** A benefits bot abstains on incomplete forms instead of guessing eligibility that triggers appeals.

**Evidence of understanding:** Measure coverage (non-abstain rate) versus accuracy on handled cases and set abstention to hit a risk target.

### Citation Precision

Citation precision measures whether cited sources actually support the adjacent claims. Wrong citations destroy trust faster than no citations. See the [Citation Precision concept card](../../concepts/cards/citation-precision.md).

**Example:** Linking a harassment policy to answer a parking question is high-recall citation but zero precision.

**Evidence of understanding:** Manually audit 50 claim–citation pairs and report precision and unsupported-claim rate.

### Faithfulness

Faithfulness checks that generated statements are entailed by retrieved evidence, not hallucinated additions. It is separate from fluency or user satisfaction. See the [Faithfulness concept card](../../concepts/cards/faithfulness.md).

**Example:** Correct tone but wrong deductible amount is unfaithful despite readable prose.

**Evidence of understanding:** Use NLI or human rubric on 100 answers; require faithfulness ≥ threshold for release.

### Answer Validation

Answer validation runs programmatic checks—schema, arithmetic, citation alignment—on model outputs before display. It catches errors sampling alone misses. See the [Answer Validation concept card](../../concepts/cards/answer-validation.md).

**Example:** Verify cited policy IDs exist and quoted numbers match source tables.

**Evidence of understanding:** Report validation failure rate by category on production sample weekly.

## Worked example

**Book scenario:** An enterprise assistant must answer from authorized policies and cite the exact passages used.

**Situation:** Legal requires every assistant answer to cite the exact policy passage; unsupported synthesis triggers compliance review.

**Baseline:** Model adds footnotes that do not match retrieved text.

**Application:** Ground generation on packed context only, abstain when evidence insufficient, validate each claim against cited chunk with string overlap and entailment check, reject misaligned citations.

**Test cases:** (1) Normal: answer fully supported by one chunk. (2) Boundary: partial support—should qualify or abstain. (3) Adversarial: model cites correct doc but claims opposite meaning.

**Measurement:** Citation precision/recall, faithfulness score, abstention rate on unanswerable queries.

**Design question:** What validator catches correct-doc wrong-claim citations?

## Follow the code

Run this short Python demonstration of **rag generation and citations**. Identify the input, the decision or calculation, and the printed result.

```python
# Fixture of structured claims extracted from a single policy field.
source = {"id": "leave-v2", "section": "accrual_cap", "value": 240, "unit": "hours"}

def supported(claim, evidence):
    keys = ("id", "section", "value", "unit")
    return all(key in claim and claim[key] == evidence[key] for key in keys)

fixtures = [source, {**source, "value": 300}, {**source, "unit": "days"}]
assert [supported(claim, source) for claim in fixtures] == [True, False, False]
print([supported(claim, source) for claim in fixtures])
```

**Read the result.** The changed value and changed unit both fail. The fixture checks one structured policy field. It does not verify an unrestricted paraphrase.

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/06-hybrid-rag.py). Documents appearing high in both rankings receive the strongest reciprocal-rank-fusion scores.

## Engineering practice

**Build:** Build a citation validator that checks claim-to-source alignment.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without grounded generation and record quality, latency, and failure cases.
2. **Mechanism:** Add abstention while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when rag generation and citations earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Define pass cases for authorized evidence, no relevant evidence, and a citation to the wrong passage.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

### Evaluate grounded answers against an access boundary

Read the labeled cases before you run the cell. Predict which sources an employee should see. Then add a case for a user who has no authorized role. Check source IDs separately from answer text. The generator here returns a passage extract, so you can inspect the retrieval and citation behavior directly.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Passage:
    source: str
    tags: set[str]
    text: str
    roles: set[str]


corpus = [
    Passage("travel", {"travel", "receipt"}, "Attach travel receipts to the expense form.", {"employee", "payroll"}),
    Passage("rates", {"payroll", "rate"}, "Use the current internal payroll rate table.", {"payroll"}),
]


def grounded_answer(query_terms, role):
    allowed = [passage for passage in corpus if role in passage.roles]
    ranked = sorted(allowed, key=lambda passage: len(query_terms & passage.tags), reverse=True)
    if not ranked or not query_terms & ranked[0].tags:
        return "No authorized matching evidence.", []
    evidence = ranked[0]
    return evidence.text, [evidence.source]


cases = [
    ({"travel", "receipt"}, "employee", ["travel"]),
    ({"payroll", "rate"}, "employee", []),
    ({"weather"}, "employee", []),
    ({"payroll", "rate"}, "payroll", ["rates"]),
]
for terms, role, expected_sources in cases:
    answer, sources = grounded_answer(terms, role)
    assert sources == expected_sources, (terms, role, sources)
    if not expected_sources:
        assert answer == "No authorized matching evidence."
    print(role, sorted(terms), answer, sources)
```

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 6.5 — rag generation and citations:

1. Draft cases in `test_lab.py` or `specs/lab-0605.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 6.5](../../labs/0605-rag-generation-and-citations.md)


## Architecture lens

For a production design in **Knowledge and Retrieval Systems**, make the following explicit for **rag generation and citations**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns grounded generation versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the citation precision boundary expose? |
| **Evidence** | Which eval slices prove rag generation and citations meets requirements before and after each release? |
| **Security** | What untrusted data crosses the answer validation boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How should the system behave with missing evidence?

??? question "Diagnosis guidance"
    Abstain or ask clarifying question—never invent.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover grounded generation or abstention | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | rag generation and citations is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in answer validation without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream grounded generation behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Construct grounded prompts, handle missing evidence, attribute claims, validate citations, and avoid unsupported synthesis. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of rag generation and citations without explicit grounded generation.
- **Today:** Engineering teams implement rag generation and citations as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but answer validation and governance constraints will still require explicit design.
- **What survives:** A citation is useful only when it supports the nearby claim and resolves to source evidence.

## Knowledge check

1. When is a citation useful versus decorative?
2. How should the system behave with missing evidence?
3. What generation baseline skips citation validation?

??? question "Answer guidance"
    Q1: When nearby claim is entailed by cited span with correct pointer. Q2: Abstain or ask clarifying question—never invent. Q3: Free generation with post-hoc footnotes unverified.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain grounded generation without jargon and give a counterexample.**
       *Proficient answer:* grounded generation conditions answers strictly on provided evidence, refusing when support is insufficient. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare abstention with answer validation using quality, cost, latency, and risk.**
       *Proficient answer:* abstention lets a system refuse or defer when confidence is insufficient, routing cases to humans or safer paths; answer validation runs programmatic checks—schema, arithmetic, citation alignment—on model outputs before display. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after abstention; authorization before any side effect or retrieval of restricted data; observability at the transition rag generation and citations introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* A citation is useful only when it supports the nearby claim and resolves to source evidence.

## Self-assessment rubric

| Level | Evidence |
|---|---|
| Not yet | Can repeat terms but cannot trace the visual or predict the sample. |
| Developing | Can explain the mechanism and complete the normal case with help. |
| Proficient | Can implement the exercise, diagnose a failure, and compare a baseline. |
| Transfer | Can defend an architecture choice in a new domain with evaluation evidence. |

## Evidence and further study

- Lewis et al. — Retrieval-Augmented Generation
- Karpukhin et al. — Dense Passage Retrieval

## Continue

[← Ranking and Context Selection](04-ranking-and-context-selection.md) · [Course outline](index.md#course-outline){ .study-overview } · [Advanced and Enterprise RAG →](06-advanced-and-enterprise-rag.md)
{: .study-directions .study-directions--footer }
