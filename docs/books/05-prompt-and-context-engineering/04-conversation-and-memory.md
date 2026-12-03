# 5.4 — Conversation and Memory

<p class="study-position" data-course="05-prompt-and-context-engineering" data-lecture="04-conversation-and-memory.md">Context and memory · Lecture 4 of 6</p>

[← Context Construction](03-context-construction.md) · [Course outline](index.md#course-outline){ .study-overview } · [Context Failure and Security →](05-context-failure-and-security.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instructions and output contracts**

    - [Instructions That Work](01-instructions-that-work.md)
    - [Structured Generation](02-structured-generation.md)

    **Context and memory**

    - [Context Construction](03-context-construction.md)
    - **Conversation and Memory** (current)

    **Trust and prompt operations**

    - [Context Failure and Security](05-context-failure-and-security.md)
    - [Prompt and Context Operations](06-prompt-and-context-operations.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Why this chapter exists

Separate transcript, session state, summaries, semantic memory, episodic memory, user preferences, and source-of-truth data.

## Memory needs a way to forget

A coordinator cancels a closure mentioned in a previous turn. The assistant repeats the old closure the next day as though it were a live decision.

Store confirmed, tentative, and superseded items differently. Retrieve by effective date and preserve who made a change. Provide correction and expiry paths instead of treating every prior statement as persistent truth.

!!! note "Enduring principle"
    Memory is selected state reconstructed for the next decision.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Current turn and stored history</li><li>Select relevant memory</li><li>Update within retention policy</li></ol>

## Core concepts

### Working Memory

Working memory holds transient state for the current turn—scratchpad notes, intermediate calculations—not durable across sessions. It clears when the task completes. See the [Working Memory concept card](../../concepts/cards/working-memory.md).

**Example:** A calculator agent keeps running totals in working memory while parsing a multi-step word problem.

**Evidence of understanding:** Verify working memory resets between unrelated tasks in the same session.

### Session Memory

Session memory persists within a conversation—recent turns, pending clarifications—without long-term storage. TTL and summarization policies prevent unbounded growth. See the [Session Memory concept card](../../concepts/cards/session-memory.md).

**Example:** Remembering the user's chosen account ID this session avoids re-asking on every message.

**Evidence of understanding:** Measure token growth over 20-turn dialogues with and without rolling summarization.

### Long-Term Memory

Long-term memory stores durable facts—preferences, past resolutions—retrieved selectively for future sessions. It requires consent, expiry, and correction paths. See the [Long-Term Memory concept card](../../concepts/cards/long-term-memory.md).

**Example:** Storing preferred language and timezone reduces friction but must be deletable on request.

**Evidence of understanding:** Test memory write, retrieval, update, and deletion with audit logs for GDPR requests.

### Summarization

Summarization compresses dialogue or documents into shorter forms for memory or display. Summaries lose detail; critical constraints may need structured extraction instead. See the [Summarization concept card](../../concepts/cards/summarization.md).

**Example:** Rolling summaries of support chats preserve issue status but may drop exact error codes.

**Evidence of understanding:** Compare task success using full transcript versus summary after 30 turns.

### Memory Retrieval

Memory retrieval selects relevant past facts given the current query—vector search, keyword, or structured lookup. Irrelevant memories pollute context and cause confabulation. See the [Memory Retrieval concept card](../../concepts/cards/memory-retrieval.md).

**Example:** Retrieving only memories tagged with the current project ID avoids cross-project contamination.

**Evidence of understanding:** Measure precision@5 of retrieved memories on labeled session continuations.

## Worked example

**Situation:** An employee asks whether a stipend was approved. A database record says approved on day 3. A later cached summary says pending.

**Baseline:** Use the most recent text record regardless of source.

**Application:** Use the database as the authority for approval. With both records the answer is approved. With only the summary, mark the fact unverified.

**Test cases:** Test both sources present, summary only, and a newer authoritative database entry.

**Measurement:** Each answer carries an explicit status. If evidence is absent, the selector does not invent an approval.

**Design question:** When would you allow a summary to supply a preference, even though it cannot supply an approval?

## Worked walkthrough

### Decide what is still true on the next turn

An approval was entered in the database on day 3, while a day 4 summary says pending. Newer text wins a pure recency rule. The fixture instead selects an authoritative database entry first and compares versions within that source. With both records it returns approved. With only the summary it marks the approval unverified.

Different information needs different rules. A preferred writing style might be safe to store as a user-editable preference. Approval status needs an owner, version, and verification policy. Session memory can help interpret “that claim” during a conversation. Long-term memory should retain only facts with a purpose, allowed scope, and lifecycle.

Test a missing source and a corrected source. On one query, save the version selected and the reason. On another, remove the authority and observe the explicit uncertainty. Do not treat persistence as truth or summarize away a correction that matters to a decision.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
memories = [
    {"topic": "stipend", "value": "approved", "source": "db", "day": 3},
    {"topic": "stipend", "value": "pending", "source": "summary", "day": 4},
]

def verified_stipend(records):
    authoritative = [r for r in records if r["topic"] == "stipend" and r["source"] == "db"]
    latest = max(authoritative, key=lambda record: record["day"], default=None)
    return latest["value"] if latest else "unverified"

assert verified_stipend(memories) == "approved"
assert verified_stipend(memories[1:]) == "unverified"
print("Both records:", verified_stipend(memories))
print("Summary only:", verified_stipend(memories[1:]))
```

## Engineering practice

Give the memory selector a newer stale summary and an authoritative database entry. Explain how the two records should be ranked, then test the policy for an unavailable authoritative source.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 5.4](../../labs/0504-conversation-and-memory.md) for the local commands and test scaffold.

## Knowledge check

1. The current database record disagrees with a summary. Which is the authority in the example?
2. What should happen if the database record is no longer available?
3. What trace would help a reviewer explain why a memory was used?

??? question "Answer guidance"
    1. The approved database record.
    2. Mark the fact unverified and ask for confirmation if it controls a decision.
    3. Record the selected source, date or version, and reason for selection, within the permitted retention policy.

## Failure clinic

**Diagnosis exercise:** What should happen if the database record is no longer available?

??? question "Diagnosis guidance"
    Mark the fact unverified and ask for confirmation if it controls a decision.

## Evidence and further study

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

## Continue

[← Context Construction](03-context-construction.md) · [Course outline](index.md#course-outline){ .study-overview } · [Context Failure and Security →](05-context-failure-and-security.md)
{: .study-directions .study-directions--footer }
