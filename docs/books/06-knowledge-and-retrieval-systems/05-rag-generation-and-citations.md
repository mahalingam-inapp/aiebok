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

!!! note "Enduring principle"
    A citation is useful only when it supports the nearby claim and resolves to source evidence.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Claim and retrieved passages</li><li>Check source ID and support</li><li>Answer or abstain</li></ol>

## Core concepts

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

**Situation:** Legal requires every assistant answer to cite the exact policy passage; unsupported synthesis triggers compliance review.

**Baseline:** Model adds footnotes that do not match retrieved text.

**Application:** Ground generation on packed context only, abstain when evidence insufficient, validate each claim against cited chunk with string overlap and entailment check, reject misaligned citations.

**Test cases:** (1) Normal: answer fully supported by one chunk. (2) Boundary: partial support—should qualify or abstain. (3) Adversarial: model cites correct doc but claims opposite meaning.

**Measurement:** Citation precision/recall, faithfulness score, abstention rate on unanswerable queries.

**Design question:** What validator catches correct-doc wrong-claim citations?

## Worked walkthrough

### Check a claim where the number is right and the unit is wrong

One policy states that a claim must be filed within 30 days. An answer says 30 hours and cites the correct source ID. A link resolver passes this citation, and a number-only validator may pass it too. A meaningful claim check compares number, unit, condition, and revision with the precise passage.

The code uses a separate accrual-cap fixture of 240 hours. Its original statement passes, the changed number 300 fails, and the changed unit days fails. For a general paraphrase, validation also has to decide whether the wording preserves the same conditions. Treat this as another evaluated component. Ask a reviewer to inspect cases that are not simple structured comparisons.

Separate relevance from support. Retrieval can return the right paragraph and the generator still misstate it. If there is no authorized, current passage that supports the required claim, return an explicit abstention or a request for clarification. A graceful fallback keeps the unresolved outcome visible for future evaluation.

## Follow the code

Run the Python example and compare its output with your prediction.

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

## Engineering practice

Change the answer in the citation fixture while keeping its source ID. Test a wrong number and a wrong unit, and show the abstention when the source is absent.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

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

[Open lab 6.5](../../labs/0605-rag-generation-and-citations.md) for the local commands and test scaffold.

## Knowledge check

1. A source states 30 days. The answer says 30 hours. Should the citation pass?
2. Does a valid source ID prove the cited passage supports the answer?
3. What is the appropriate behavior when there is no usable source?

??? question "Answer guidance"
    1. No. The unit changes the meaning.
    2. No. Check the precise passage and its revision against the claim.
    3. Abstain or ask for the missing information without inventing a source.

## Failure clinic

**Diagnosis exercise:** Does a valid source ID prove the cited passage supports the answer?

??? question "Diagnosis guidance"
    No. Check the precise passage and its revision against the claim.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[← Ranking and Context Selection](04-ranking-and-context-selection.md) · [Course outline](index.md#course-outline){ .study-overview } · [Advanced and Enterprise RAG →](06-advanced-and-enterprise-rag.md)
{: .study-directions .study-directions--footer }
