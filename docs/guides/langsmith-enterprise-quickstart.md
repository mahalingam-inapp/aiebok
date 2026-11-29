# LangSmith quickstart for an enterprise pilot

Use this sandbox exercise after [LangSmith Observability and Evaluation](../courses/langsmith-observability-and-evals/index.md). It sends synthetic IDs and outcomes to a LangSmith workspace you select. Run the course notebook for the same comparison locally without credentials or API calls.

## Trace two stages and compare two releases

In an activated virtual environment, install `langsmith` and set `LANGSMITH_API_KEY` through your normal secret handling. Use a sandbox workspace. Set `LANGSMITH_WORKSPACE_ID` if your key needs an explicit workspace selection, and set `LANGSMITH_ENDPOINT` when using a different deployment or region. Save the example as `langsmith_pilot.py` and run `python langsmith_pilot.py`. Each run creates a new timestamped synthetic dataset and two experiments. [LangSmith tracing quickstart](https://docs.langchain.com/langsmith/observability-quickstart) · [Data masking](https://docs.langchain.com/langsmith/mask-inputs-outputs)

```python
from datetime import datetime, timezone
from functools import partial
from uuid import uuid4

from langsmith import Client, traceable, tracing_context


client = Client()
cases = {
    "current": {"status": "answered", "source": "policy-v2"},
    "unknown": {"status": "abstain", "source": None},
    "restricted": {"status": "abstain", "source": None},
}
release_results = {
    "stable": {**cases, "current": {"status": "answered", "source": "policy-v1"}},
    "candidate": {**cases, "restricted": {"status": "answered", "source": "staff-only"}},
}


@traceable(name="select_fixture")
def select_fixture(case_id, revision):
    return release_results[revision][case_id]


@traceable(name="answer_policy")
def answer_policy(inputs, revision):
    return select_fixture(inputs["case_id"], revision)


def correct(outputs, reference_outputs):
    return {
        "key": "policy_contract",
        "score": int(all(field in outputs and outputs[field] == expected
                         for field, expected in reference_outputs.items())),
    }


with tracing_context(enabled=True, project_name="enablement-sandbox", client=client):
    answer_policy({"case_id": "current"}, "stable")

stamp = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
dataset = client.create_dataset(f"enablement-fixture-{stamp}-{uuid4().hex[:6]}")
client.create_examples(
    dataset_id=dataset.id,
    examples=[{"inputs": {"case_id": key}, "outputs": expected,
               "metadata": {"critical": key == "restricted"}}
              for key, expected in cases.items()],
)
for revision in ("stable", "candidate"):
    client.evaluate(
        partial(answer_policy, revision=revision),
        data=dataset.name,
        evaluators=[correct],
        experiment_prefix=f"enablement-{revision}",
        metadata={"release_revision": revision, "fixture_revision": "v1"},
        max_concurrency=1,
    )
client.flush()
```

Find `answer_policy` and its nested `select_fixture` run under **Tracing Projects → enablement-sandbox**. Then open the synthetic dataset in **Datasets & Experiments** and compare its two experiments. Both pass two of three cases. The candidate should be held because the critical `restricted` case fails. The experiment displays evidence for this decision. Apply the gate in your release workflow, using the [local notebook](../assets/notebooks/langsmith-observability-and-evals.ipynb) for the full gate logic. [Evaluate applications](https://docs.langchain.com/langsmith/evaluate-llm-application)

## Use feedback in a later release

In a sandbox tracing project, define one online evaluator with a bounded sample rate for a failure a human can confirm. Route suspect runs to an annotation queue. Have the reviewer identify the failing step and approve a synthetic reproduction. Append the approved case to the next dataset revision and record which evaluator and application versions produced the comparison.

For a real pilot, pin the SDK and record the model deployment, prompt revision, dataset revision, and evaluator version on each comparison. Keep telemetry access and retention separate from application authorization. Use approved fields and controlled values at the source. Forward logs, attachments, exceptions and tool payloads only if the receiving environment is approved for them. [Online evaluators](https://docs.langchain.com/langsmith/online-evaluations-llm-as-judge) · [Annotation queues](https://docs.langchain.com/langsmith/annotation-queues) · [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai)

## Compare with your existing stack

For this pilot, compare the same nested trace, restricted-source case, and reviewer task on any platform under consideration. Verify that you can export the trace without private inputs, reproduce the experiment against an immutable dataset revision, and carry the failing case into the existing release process. If you use a prompt registry, record the exact prompt commit used in the experiment. Platform-specific dataset and reviewer workflows still need a comparison even when two products accept OpenTelemetry spans. [LangSmith prompt management](https://docs.langchain.com/langsmith/manage-prompts) · [Langfuse](https://langfuse.com/docs) · [Arize Phoenix](https://arize.com/docs/phoenix)
