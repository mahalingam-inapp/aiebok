# Conversation and Memory

**Lesson ID:** `05-prompt-context-04`

## Objective

Separate transcript, session state, summaries, semantic memory, episodic memory, user preferences, and source-of-truth data.

## Read

- Primary: [Conversation and Memory](../books/05-prompt-and-context-engineering/04-conversation-and-memory.md)

## Core concepts

- [working memory](../concepts/cards/working-memory.md)
- [session memory](../concepts/cards/session-memory.md)
- [long-term memory](../concepts/cards/long-term-memory.md)

## Exercise

Give the memory selector a newer stale summary and an authoritative database entry. Explain how the two records should be ranked, then test the policy for an unavailable authoritative source.

## Practice

- [Run the matching lab](../labs/0504-conversation-and-memory.md).

## Check yourself

1. The current database record disagrees with a summary. Which is the authority in the example?
2. What should happen if the database record is no longer available?
3. What trace would help a reviewer explain why a memory was used?

??? question "Answer guidance"
    1. The approved database record.
    2. Mark the fact unverified and ask for confirmation if it controls a decision.
    3. Record the selected source, date or version, and reason for selection, within the permitted retention policy.
