# Authentication

## Core explanation

Authentication verifies identity of users, clients, and services before access to models, tools, or data. It applies equally to MCP sessions, enterprise assistants, and REST APIs.

## Example

OAuth tokens gate MCP server access; SSO identifies employees before internal doc retrieval.

## Check your understanding

Reject unauthenticated requests and verify token expiry across MCP and HTTP entry points.

## When to use

Use for any system combining untrusted user content, tools, or external retrieval.

## Limits

Do not treat a single prompt rule as sufficient without tests and monitoring.

## Common failure modes

- Prompt injection via retrieved or pasted content
- Tool abuse exfiltrating secrets
- Missing authorization on retrieval paths


## Related concepts

- [Mcp](../../concepts/cards/mcp.md)
- [Resources](../../concepts/cards/resources.md)
- [Tool Discovery](../../concepts/cards/tool-discovery.md)
- [Transports](../../concepts/cards/transports.md)

## Related chapters

- [05 Mcp And Integration Protocols](../../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
