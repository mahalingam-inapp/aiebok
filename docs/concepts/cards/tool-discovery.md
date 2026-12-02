# Tool Discovery

## Core explanation

Tool discovery lets clients list available tools and schemas at runtime instead of hardcoding integrations. Discovery responses must be filtered by permission.

## Example

A client sees only search_docs, not admin_delete, when connected with read-only scope.

## Check your understanding

Compare discovered tool list across role configurations in automated tests.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Authentication](../../concepts/cards/authentication.md)
- [Mcp](../../concepts/cards/mcp.md)
- [Resources](../../concepts/cards/resources.md)
- [Transports](../../concepts/cards/transports.md)

## Related chapters

- [05 Mcp And Integration Protocols](../../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
