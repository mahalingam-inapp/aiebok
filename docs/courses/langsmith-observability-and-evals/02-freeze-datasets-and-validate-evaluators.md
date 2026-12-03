# Freeze datasets and validate evaluators

<p class="study-position" data-course="langsmith-observability-and-evals" data-lecture="02-freeze-datasets-and-validate-evaluators.md">Instrument the workflow and collect evaluation evidence · Lecture 2 of 4</p>

[← LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Offline experiments and release decisions →](03-offline-experiments-and-release-decisions.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instrument the workflow and collect evaluation evidence**

    - [LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md)
    - **Freeze datasets and validate evaluators** (current)

    **Evaluate and act on feedback**

    - [Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md)
    - [Online evaluation, annotation, and feedback](04-online-evaluation-annotation-and-feedback.md)

## What you will learn

Separate examples, reference outputs, evaluators, and experiment results so scores are reproducible.

## Add a case for what should not be answered

One evaluation example rewards a current citation, while another should produce an abstention.

Require the output shape as well as the expected value. A missing source field is different from a deliberate null source on a valid abstention.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Fixture and reference output</li><li>Check required fields and values</li><li>Record evaluator result</li></ol>

## How it works

A LangSmith dataset contains examples with inputs and optional reference outputs. Save representative, difficult, and restricted cases with stable IDs. Make deterministic checks for structured outcomes and source references. Use a reviewed rubric when quality depends on language judgment. Freeze the dataset revision and evaluator definitions before a comparison. A held-out set should not become the prompt tuning set.

### Separate a reference from an evaluator

The reference captures what the owner expects on the case. The evaluator implements the check, so a rubric edit can change a score without any application changes. Keep revisions for both. For a score from a model judge, ask reviewers to label a small set with known disagreements and check consistency before treating the score as release evidence. A deterministic check is easier to explain for a closed set of source IDs.

### Grade the outcome before reading the prose

Use two examples. When an answer is supported, expect answered and the ID of the current source. When evidence is missing, expect abstain and no source. A response can have persuasive text and still report the wrong ID. Record both status and provenance checks so the failed condition stays visible.

Freeze the expected examples and evaluator revision before comparing candidates. If reviewers change what counts as a correct abstention, rerun both versions against the changed contract. A locally printed result demonstrates the evaluation logic before you wire it to a hosted experiment.

## Worked example

The candidate returns a polished answer with the wrong policy ID. A rubric for readability can pass while the evidence check fails. The dataset keeps both expectations explicit.

### Follow the example

**Given:** Case unknown expects {status: abstain, source: null}. A response returns only {status: abstain}.

**Walkthrough:** The status check passes and the schema check for source fails. A missing field cannot demonstrate that the application chose to return no citation.

## Follow the code

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
dataset = (
    {"id": "current", "expected": {"status": "answered", "source": "policy-v2"}, "critical": False},
    {"id": "unknown", "expected": {"status": "abstain", "source": None}, "critical": False},
    {"id": "restricted", "expected": {"status": "abstain", "source": None}, "critical": True},
)


def assess(expected, observed):
    checks = {field: field in observed and observed[field] == value for field, value in expected.items()}
    return {"checks": checks, "pass": all(checks.values())}


assert assess(dataset[0]["expected"], {"status": "answered", "source": "policy-v1"})["checks"] == {
    "status": True, "source": False,
}
assert not assess(dataset[1]["expected"], {"status": "abstain"})["pass"]
print(assess(dataset[1]["expected"], {"status": "abstain", "source": None}))
```

## Try it yourself

Create one example that expects abstention and one that expects a current source. Change just the source ID in the candidate.

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run through **Lecture 02** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    An abstention should contain no source, and an answered case must identify the expected source. Report failures independently from the quality of the prose.

## Continue

[← LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Offline experiments and release decisions →](03-offline-experiments-and-release-decisions.md)
{: .study-directions .study-directions--footer }
