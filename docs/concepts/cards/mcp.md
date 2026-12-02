# Mcp

## Core explanation

Model Context Protocol standardizes how clients discover tools, resources, and prompts from servers. It reduces bespoke integration code but not trust decisions.

## Example

An MCP server exposes filesystem read tools; the client still enforces path allowlists.

## Check your understanding

Connect a hostile client and verify server rejects out-of-scope resource requests.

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
- [Resources](../../concepts/cards/resources.md)
- [Tool Discovery](../../concepts/cards/tool-discovery.md)
- [Transports](../../concepts/cards/transports.md)

## Related chapters

- [05 Mcp And Integration Protocols](../../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
