# LangSmith traces, projects, and data boundaries

<p class="study-position" data-course="langsmith-observability-and-evals" data-lecture="01-langsmith-traces-projects-and-data-boundaries.md">Instrument the workflow and collect evaluation evidence · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [Freeze datasets and validate evaluators →](02-freeze-datasets-and-validate-evaluators.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instrument the workflow and collect evaluation evidence**

    - **LangSmith traces, projects, and data boundaries** (current)
    - [Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md)

    **Evaluate and act on feedback**

    - [Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md)
    - [Online evaluation, annotation, and feedback](04-online-evaluation-annotation-and-feedback.md)

## What you will learn

Identify what a trace and its runs contain, and design safe trace instrumentation.

## Start with the failing stage

The request succeeded at the API boundary, although the reference source was an old policy revision.

Use a small trace tree to distinguish retrieval, output validation and final outcome. Keep employee input and unrestricted tool payloads out of the trace.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Request and nested stages</li><li>Record approved trace fields</li><li>Diagnose the failing run</li></ol>

## How it works

In LangSmith, a trace is a tree of runs for one operation, with nested runs for stages such as retrieval, model inference, or validation. Use tracing projects to organize runs by application and environment. Keep user and tenant authorization in the application. Put stable release and step identifiers on traces. Mask or avoid exporting prompt and output content; raw errors, metadata and attachments need the same scrutiny.

### Decide what telemetry can leave the service

Use the parent run to align nested operations with the request outcome. Status, version and duration often explain where a problem occurred without recording payloads. Allowlist values and fields before export; a safe-looking metadata field can otherwise carry a full prompt or an exception with query text. Set environment-specific access and retention. Compare with pinned OpenTelemetry GenAI conventions if your organization needs portable spans. Inspect how your exporter handles each field before assuming equivalent semantics.

### Read a trace from the parent into its stages

The example records parent run r1 for answer_policy, then children r2 for retrieval and r3 for validation. Parent IDs let a reviewer find the children for that request. The recorded durations are 90 ms for the parent, 33 ms for retrieval, and 4 ms for validation. The children are a partial breakdown and need not sum to the parent time.

Inspect the exported fields rather than assuming instrumentation omits content. The local records contain identifiers, stage, release, elapsed time, and an outcome label. A real tracing project also needs scoped read access and rules for when traces expire.

## Worked example

A ticket with a stale citation came from the latest prompt version. Its retrieval run contains the old source revision, while the validator did its job. This points to the evidence service and gives the operator a narrower investigation than timing the request as one block.

### Follow the example

**Given:** Run r1 takes 90 ms. Retrieval r2 and validation r3 both point to r1 and take 33 and 4 ms respectively.

**Walkthrough:** Use the parent ID to reconstruct the tree. Check retrieval and validation separately. The remaining time is unattributed in this fixture, and real children can overlap.

## Follow the code

Run this cell in Python 3.10 or later. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
# Local trace fixtures illustrate the shape of LangSmith runs.
# Export values are derived from controlled IDs and enums, not arbitrary user fields.
def safe_run(run_id, parent_id, stage, duration_ms, raw_event):
    return {"run_id": run_id, "parent_id": parent_id, "stage": stage,
            "duration_ms": duration_ms, "release": "policy-pilot-r1",
            "outcome": "ok" if raw_event.get("result") == "ok" else "failed"}


event = {"result": "ok", "email": "rider@example.invalid", "body": "private text"}
trace = [
    safe_run("r1", None, "answer_policy", 90, event),
    safe_run("r2", "r1", "retrieve", 33, event),
    safe_run("r3", "r1", "validate", 4, event),
]
assert all("email" not in run and "body" not in run for run in trace)
for run in trace:
    print(run)
```

## Try it yourself

Add an email address and raw body to the input fixture. Inspect which fields reach the local trace record.

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run through **Lecture 01** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    The exported record contains only approved IDs, versions, duration and a controlled outcome label. Trace access and retention still need project-level review.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Freeze datasets and validate evaluators →](02-freeze-datasets-and-validate-evaluators.md)
{: .study-directions .study-directions--footer }
