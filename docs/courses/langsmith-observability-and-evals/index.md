# LangSmith Observability and Evaluation

Project practicum · 2 sections · 4 lectures · 3–4 hours, plus the project

Trace a model-backed workflow, build reproducible offline evaluations, and turn production feedback into a regression case.

[Start the first lecture](01-langsmith-traces-projects-and-data-boundaries.md){ .md-button .md-button--primary .study-start data-course="langsmith-observability-and-evals" }

## Practice case · A policy answer cites last month's rules

HarborLink's pilot answers employee questions from dated policies. Meera receives a report that a citation was stale. Her team needs a way to distinguish bad source retrieval from a prompt error without sharing the original employee message.

This fictional case continues through the lectures.

## Entry prerequisites

Python dictionaries and functions, plus a model-backed workflow or an equivalent synthetic fixture. The local workbook needs no account.

## Course outline

### Instrument the workflow and collect evaluation evidence

- [01 · LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md){ .study-lecture data-lecture="01-langsmith-traces-projects-and-data-boundaries.md" } — Identify what a trace and its runs contain, and design safe trace instrumentation.
- [02 · Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md){ .study-lecture data-lecture="02-freeze-datasets-and-validate-evaluators.md" } — Separate examples, reference outputs, evaluators, and experiment results so scores are reproducible.

### Evaluate and act on feedback

- [03 · Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md){ .study-lecture data-lecture="03-offline-experiments-and-release-decisions.md" } — Run paired comparisons and evaluate overall quality, critical cases, and missing evidence separately.
- [04 · Online evaluation, annotation, and feedback](04-online-evaluation-annotation-and-feedback.md){ .study-lecture data-lecture="04-online-evaluation-annotation-and-feedback.md" } — Sample live behavior, review failures, and turn approved examples into reproducible offline regression tests.

## Workbook

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download }. Run the exercises in lecture order using the bundled sample data. Each lecture includes checks and a suggested variation.

## Course project

### Start here

Use the local trace and dataset fixtures before trying a hosted project. Replay a wrong source, a correct abstention, and an unreviewed feedback item. Show which fields reach the trace and which case blocks release.

### What to submit

Deliver a trace tree, a versioned evaluation dataset, a comparison with critical-slice gating, and a reviewer loop for operational feedback.

### How to check your work

Show how the same request can fail during retrieval, response validation, or the final policy check. Keep private content out of the exported trace and require human review when promoting a sampled case.

## Further study

- [LangSmith observability quickstart](https://docs.langchain.com/langsmith/observability-quickstart)
- [LangSmith evaluation quickstart](https://docs.langchain.com/langsmith/evaluate-llm-application)
- [Online evaluations](https://docs.langchain.com/langsmith/online-evaluations)
- [Annotation queues](https://docs.langchain.com/langsmith/annotation-queues)
- [OpenTelemetry GenAI semantic conventions](https://github.com/open-telemetry/semantic-conventions-genai)
- [LangSmith concept](../../concepts/cards/langsmith.md)
- [Trace-to-dataset feedback](../../concepts/cards/trace-to-dataset.md)
- [LangSmith hands-on quickstart](../../guides/langsmith-enterprise-quickstart.md)

[All courses](../index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
