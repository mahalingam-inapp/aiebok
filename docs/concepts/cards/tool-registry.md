# Tool Registry

## Core explanation

Tool registry catalogs approved agent tools with schemas, owners, and security review status.

## Example

Registry entry for create_jira_ticket includes schema v2 and pentest date.

## Check your understanding

Agents may only bind tools present in registry with current approval.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Ai Gateways](../../concepts/cards/ai-gateways.md)
- [Model Catalog](../../concepts/cards/model-catalog.md)
- [Platform Engineering](../../concepts/cards/platform-engineering.md)
- [Shared Retrieval](../../concepts/cards/shared-retrieval.md)

## Related chapters

- [01 Enterprise Ai Building Blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
