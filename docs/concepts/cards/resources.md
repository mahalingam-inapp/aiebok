# Resources

## Core explanation

MCP resources expose readable data—files, records, configs—to clients with URI identifiers. Resource access must respect same authorization as APIs.

## Example

resource://policy/2024 exposes the PDF bytes; listing must not leak unauthorized URIs.

## Check your understanding

Enumerate resources as unprivileged user and confirm restricted URIs are absent.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Authentication](../../concepts/cards/authentication.md)
- [Mcp](../../concepts/cards/mcp.md)
- [Tool Discovery](../../concepts/cards/tool-discovery.md)
- [Transports](../../concepts/cards/transports.md)

## Related chapters

- [05 Mcp And Integration Protocols](../../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
