# 11.3 — Dataset Engineering

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="03-dataset-engineering.md">Datasets and inference infrastructure · Lecture 3 of 6</p>

[← Post-Training Methods](02-post-training-methods.md) · [Course outline](index.md#course-outline){ .study-overview } · [Inference Infrastructure →](04-inference-infrastructure.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - [Choosing Adaptation](01-choosing-adaptation.md)
    - [Post-Training Methods](02-post-training-methods.md)

    **Datasets and inference infrastructure**

    - **Dataset Engineering** (current)
    - [Inference Infrastructure](04-inference-infrastructure.md)

    **Deployment and operations**

    - [Deployment and Routing](05-deployment-and-routing.md)
    - [LLMOps](06-llmops.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Curate, label, deduplicate, filter, balance, version, document, and protect training and evaluation data.

## Remove the answer from the training window

The submitted record contains both a draft and the later reviewer correction. Splitting by row puts variants of one supplier request into both training and evaluation.

Group by supplier and workflow before splitting. Version the transformation that decides which fields would have existed at inference time. Track excluded examples so the next run can reproduce the data decision.

!!! note "Enduring principle"
    Data design is model behavior design.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Raw records</li><li>Validate lineage and split by group</li><li>Publish versioned dataset</li></ol>

## Core concepts

### Data Curation

Data curation selects, cleans, and balances training examples for quality over quantity. Garbage data teaches garbage behavior. See the [Data Curation concept card](../../concepts/cards/data-curation.md).

**Example:** Removing toxic and duplicate examples improves fine-tune safety more than doubling raw size.

**Evidence of understanding:** Document inclusion rules and manual audit sample of 100 rows pre-training.

### Synthetic Data

Synthetic data generates training examples via models or rules—useful when real data is scarce but risks model collapse if overused. See the [Synthetic Data concept card](../../concepts/cards/synthetic-data.md).

**Example:** GPT generates varied phrasings of intent labels to augment small classifier set.

**Evidence of understanding:** Compare fine-tune with synthetic augmentation versus real-only on held-out real eval.

### Deduplication

Deduplication removes near-duplicate training examples that inflate metrics and memorization. See the [Deduplication concept card](../../concepts/cards/deduplication.md).

**Example:** Duplicate FAQ pairs in SFT data cause verbatim regurgitation in deployment.

**Evidence of understanding:** Report duplicate rate before/after MinHash dedup on training corpus.

### Contamination

Contamination occurs when eval examples leak into training data, inflating benchmark scores. See the [Contamination concept card](../../concepts/cards/contamination.md).

**Example:** Near-duplicate test questions in fine-tune set invalidate held-out claims.

**Evidence of understanding:** Run n-gram or embedding overlap check between train and eval; zero high overlap pairs.

### Data Cards

Data cards document dataset sources, collection, demographics, limitations, and recommended uses—parallel to model cards. See the [Data Cards concept card](../../concepts/cards/data-cards.md).

**Example:** Fine-tune data card lists languages, date range, PII handling, and opt-out process.

**Evidence of understanding:** Publish data card with every dataset version in registry.

## Worked example

**Situation:** Fine-tune dataset assembled from historical chats; legal discovers eval tickets leaked into training.

**Baseline:** Dump all logs into JSONL without dedup or contamination checks.

**Application:** Curate splits, deduplicate near-duplicates, filter PII, version dataset, write data card, run contamination scan against eval sets, document synthetic augmentation choices.

**Test cases:** (1) Normal: clean curated set. (2) Boundary: synthetic examples labeled as such. (3) Adversarial: near-duplicate paraphrases of eval cases in train.

**Measurement:** Contamination hits (target zero), dedup ratio, label error rate on audit sample.

**Design question:** Which check catches eval leakage that random splitting misses?

## Worked walkthrough

### Keep variants of one case on the same side of the split

Case 103 occurs in training and evaluation. This direct overlap is easy to detect by ID. If a second copy uses a different ID and abbreviated wording, an ID check alone passes. Compare lineage, normalized text, and near-duplicate signals, then group related records before splitting.

Reserve representative cases from later periods or held-out source families. A generated paraphrase of an evaluation prompt can contaminate it even if no original ID survives. Keep the prompt generator and source version in the dataset manifest so another reviewer can reconstruct how the case was made.

Describe the intended and absent populations in a data card. If a gap remains in a critical slice, report the missing evidence instead of inferring a result from the pooled set. Preserve labels and exclusions so a future rerun evaluates the same workload.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
train = {"case-101", "case-102", "case-103"}
eval = {"case-103", "case-200"}
leak = train & eval
print({"leaked_ids": sorted(leak)})
```

## Engineering practice

Find the overlapping case ID in the sample data. Add a copy with a new ID and devise a split that keeps the two records together.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 11.3](../../labs/1103-dataset-engineering.md) for the local commands and test scaffold.

## Knowledge check

1. Case 103 appears in training and evaluation. What must change before an honest evaluation?
2. Can unique IDs alone rule out leakage?
3. Why group records before splitting?

??? question "Answer guidance"
    1. Remove contamination and rerun on a split that the training process has not seen.
    2. No. Copies can have different IDs.
    3. It keeps near duplicates and records from the same underlying case on one side of the split.

## Failure clinic

**Diagnosis exercise:** Can unique IDs alone rule out leakage?

??? question "Diagnosis guidance"
    No. Copies can have different IDs.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[← Post-Training Methods](02-post-training-methods.md) · [Course outline](index.md#course-outline){ .study-overview } · [Inference Infrastructure →](04-inference-infrastructure.md)
{: .study-directions .study-directions--footer }
