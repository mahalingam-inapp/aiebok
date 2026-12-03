# 5.3 — Context Construction

<p class="study-position" data-course="05-prompt-and-context-engineering" data-lecture="03-context-construction.md">Context and memory · Lecture 3 of 6</p>

[← Structured Generation](02-structured-generation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Conversation and Memory →](04-conversation-and-memory.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instructions and output contracts**

    - [Instructions That Work](01-instructions-that-work.md)
    - [Structured Generation](02-structured-generation.md)

    **Context and memory**

    - **Context Construction** (current)
    - [Conversation and Memory](04-conversation-and-memory.md)

    **Trust and prompt operations**

    - [Context Failure and Security](05-context-failure-and-security.md)
    - [Prompt and Context Operations](06-prompt-and-context-operations.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Why this chapter exists

Assemble instructions, user input, state, evidence, tools, and examples under priority and token constraints.

## Which sentence deserves the last token?

The room-closure notice and a three-month-old maintenance summary compete for context. The old note is longer and includes convenient dates.

Budget for the current policy and evidence before adding conversation history. The next shift needs facts they can verify. Test a tight context window with the older source present to see what was dropped and why.

!!! note "Enduring principle"
    Context is a scarce, ordered working set—not a dumping ground.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>System instructions and evidence</li><li>Allocate context by priority</li><li>Include complete supported passages</li></ol>

## Core concepts

### Context Windows

Context windows cap tokens the model attends to in one forward pass—prompt, evidence, tools, and output compete for this budget. See the [Context Windows concept card](../../concepts/cards/context-windows.md).

**Example:** A 128k window still requires prioritization when ten long documents are retrieved.

**Evidence of understanding:** Measure task quality versus tokens used and find the knee of the curve for your workload.

### Token Budgeting

Token budgeting allocates fixed slices of the context window to system, history, evidence, and completion. Explicit budgets prevent silent truncation of critical sections. See the [Token Budgeting concept card](../../concepts/cards/token-budgeting.md).

**Example:** Reserving 500 tokens for output ensures answers are not cut mid-sentence when evidence fills the window.

**Evidence of understanding:** Log per-section token usage and alert when system prompt exceeds 10% of window.

### Ranking

Ranking orders candidates—retrieved passages or context sections—by relevance, recency, or priority before the model sees them. Final order determines what fits in the token budget and what the model can cite. See the [Ranking concept card](../../concepts/cards/ranking.md).

**Example:** Reranking retrieved chunks by cross-encoder score beats vector order alone for policy QA.

**Evidence of understanding:** Compare nDCG@5 or answer faithfulness before and after reranking at equal token budget.

### Compression

Context compression summarizes, extracts, or prunes evidence to fit token limits while preserving decision-critical facts. Lossy compression can drop citations or qualifiers. See the [Compression concept card](../../concepts/cards/compression.md).

**Example:** Summarizing ten pages into bullet points may omit exception clauses unless extraction is structured.

**Evidence of understanding:** Measure citation recall and answer correctness before and after compression at fixed budget.

### Context Assembly

Context assembly is the pipeline that gathers instructions, state, evidence, tools, and examples into the final prompt. Order and separation affect model behavior. See the [Context Assembly concept card](../../concepts/cards/context-assembly.md).

**Example:** Placing evidence after instructions but before the user question reduces instruction drift in long contexts.

**Evidence of understanding:** Trace one request's assembly stages and verify each section matches the spec template.

## Worked example

**Situation:** The assistant must assemble instructions, retrieved policies, tool results, and chat history within an 8k token budget without dropping authorization context.

**Baseline:** Concatenate everything in arrival order until truncation.

**Application:** Implement context builder with section priorities (system > auth > evidence > user), per-section token budgets, compression for old turns, and explicit untrusted markers on retrieved text.

**Test cases:** (1) Normal: medium history and two policy chunks. (2) Boundary: exactly at budget limit. (3) Adversarial: oversized retrieved doc attempting to push out system instructions.

**Measurement:** Task success vs total tokens; which section got truncated in failures; latency of assembly step.

**Design question:** Which section would you never compress, even when over budget?

## Worked walkthrough

### Spend the context budget in order

The fixture gives system instructions 30 units, authorization information 20, and the user request 40. These required sections consume 90. At budget 100, an 80-unit passage cannot fit, but a 10-unit passage can. At budget 80 even the required sections do not fit, so a valid request cannot be assembled.

A top-ranked result can be too long or duplicate another passage. Ranking chooses relevance. Packing must also account for size and distinct evidence. For a model integration, count tokens using the actual tokenizer and serialized messages, and reserve room for the expected output. The fixture's additive units are simple enough to check by hand.

If optional history crowds out a current source, the final response may be polished and wrong. Log which authorized record IDs entered the request and which were skipped. Compare a tighter and a looser budget using the same cases, then decide whether compression removed a term that changes the answer.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def pack(budget, required, evidence):
    used = sum(size for _, size in required)
    if used > budget:
        return None
    selected = [name for name, _ in required]
    for name, size in evidence:
        if used + size <= budget:
            selected.append(name)
            used += size
    return selected, used

required = [("system", 30), ("authorization", 20), ("user request", 40)]
evidence = [("passage too large", 80), ("short passage", 10)]
assert pack(100, required, evidence) == (["system", "authorization", "user request", "short passage"], 100)
assert pack(80, required, evidence) is None
print(pack(100, required, evidence))
```

**Read the result.** The required fields take 90 units. The long passage is skipped and the 10-unit passage fits. If the required fields cannot fit together, the packer returns an explicit failure.

## Engineering practice

Run the packer twice. Change the budget enough to remove one optional passage, then go below the minimum required size. Record the retained IDs or the failure result.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 5.3](../../labs/0503-context-construction.md) for the local commands and test scaffold.

## Knowledge check

1. The required sections alone exceed the budget. What does the packer in the lesson return?
2. Why should the source text be counted using the deployed tokenizer before sizing production context?
3. What should stay fixed when comparing two packing strategies?

??? question "Answer guidance"
    1. It returns no valid packed result. A caller can shorten the request or hand off.
    2. Token counts vary by model and settings, and serialization adds overhead.
    3. Use the same budget, required fields, evidence set, and expected decisions.

## Failure clinic

**Diagnosis exercise:** Why should the source text be counted using the deployed tokenizer before sizing production context?

??? question "Diagnosis guidance"
    Token counts vary by model and settings, and serialization adds overhead.

## Evidence and further study

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

## Continue

[← Structured Generation](02-structured-generation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Conversation and Memory →](04-conversation-and-memory.md)
{: .study-directions .study-directions--footer }
