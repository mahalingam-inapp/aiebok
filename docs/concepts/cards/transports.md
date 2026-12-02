# Transports

## Core explanation

MCP transports—stdio, SSE, HTTP—carry protocol messages between clients and servers. Choice affects latency, deployment, and security boundaries.

## Example

Stdio suits local IDE agents; SSE suits remote servers behind auth proxies.

## Check your understanding

Measure round-trip latency for tool call over each transport in your deployment.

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
- [Resources](../../concepts/cards/resources.md)
- [Tool Discovery](../../concepts/cards/tool-discovery.md)

## Related chapters

- [05 Mcp And Integration Protocols](../../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
