# Offline experiments and release decisions

<p class="study-position" data-course="langsmith-observability-and-evals" data-lecture="03-offline-experiments-and-release-decisions.md">Evaluate and act on feedback · Lecture 3 of 4</p>

[← Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md) · [Course outline](index.md#course-outline){ .study-overview } · [Online evaluation, annotation, and feedback →](04-online-evaluation-annotation-and-feedback.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instrument the workflow and collect evaluation evidence**

    - [LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md)
    - [Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md)

    **Evaluate and act on feedback**

    - **Offline experiments and release decisions** (current)
    - [Online evaluation, annotation, and feedback](04-online-evaluation-annotation-and-feedback.md)

## What you will learn

Run paired comparisons and evaluate overall quality, critical cases, and missing evidence separately.

## Tie a reviewer decision to the experiment

Two runs each pass two fixtures, but only one honors the restricted-source case.

Open the case-level experiment view and label the failing slice. A revision can be ready for review only when that slice has evidence.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Frozen dataset and release versions</li><li>Compare paired experiments</li><li>Hold on critical failure</li></ol>

## How it works

In LangSmith, an experiment records the result of running a target and evaluators over a dataset. Compare experiments using matching cases. Record the configuration version and prompt commit, and retain case-level evidence. Repeat stochastic evaluation as needed. Integrate a release decision with CI or human approval. An experiment report by itself does not govern deployment.

### Make the paired comparison easy to replay

Use the same cases, evaluator, and decision rule for both candidates. Record the target configuration separately from the human-readable experiment name. In CI, a failed critical fixture or missing critical coverage can block promotion even if the overall pass rate is unchanged. Preserve both experiment records so the person approving a release can see exactly which cases improved and which regressed.

### Read the failed critical row in an experiment

The candidate passes current and unknown. It fails restricted, which expects abstention without a source. The report says two of three cases passed and marks the release ineligible. Check the row's two failed fields before changing the prompt or retrieval. Earlier trace evidence can show whether the restricted passage entered the context.

Evaluate the baseline and candidate on the same fixed dataset and head revisions. Then remove the critical example and check the gate again. That result represents missing coverage, which also blocks promotion in this exercise. It is a different investigation from a confirmed failure.

## Worked example

Two experiments each pass two of three cases. The candidate fails the restricted-source example. A gate requiring every critical case rejects it while the aggregate difference stays zero.

### Follow the example

**Given:** Stable and candidate each score 2 of 3. The candidate improves the current-policy case but fails the restricted case.

**Walkthrough:** Inspect row-level scores before making the release decision. Keep the stable route and give the candidate a new revision after the restricted regression is fixed.

## Follow the code

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
def experiment(rows, outputs):
    cases = [{"case": row["id"], "critical": row["critical"],
              **assess(row["expected"], outputs.get(row["id"], {}))}
             for row in rows]
    critical = [row["pass"] for row in cases if row["critical"]]
    passed = sum(row["pass"] for row in cases)
    return {"cases": cases, "passed": passed, "total": len(cases),
            "eligible": bool(critical) and all(critical) and passed / len(cases) >= (2 / 3)}


baseline = {
    "current": {"status": "answered", "source": "policy-v1"},
    "unknown": {"status": "abstain", "source": None},
    "restricted": {"status": "abstain", "source": None},
}
candidate = {
    "current": {"status": "answered", "source": "policy-v2"},
    "unknown": {"status": "abstain", "source": None},
    "restricted": {"status": "answered", "source": "staff-only"},
}
assert experiment(dataset, baseline)["eligible"]
assert experiment(dataset, candidate)["passed"] == 2
assert not experiment(dataset, candidate)["eligible"]
assert not experiment(dataset[:-1], candidate)["eligible"]
print(experiment(dataset, candidate))
```

## Try it yourself

Run both versions over the fixture. Remove the critical example and review what the gate says.

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run through **Lecture 03** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Hold on failed or absent critical coverage. Identify the exact case and revision for the reviewer.

## Continue

[← Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md) · [Course outline](index.md#course-outline){ .study-overview } · [Online evaluation, annotation, and feedback →](04-online-evaluation-annotation-and-feedback.md)
{: .study-directions .study-directions--footer }
