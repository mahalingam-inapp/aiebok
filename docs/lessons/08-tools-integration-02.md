# MCP and Integration Protocols

**Lesson ID:** `08-tools-integration-02`

## Objective

Understand clients, servers, tools, resources, prompts, discovery, transport, authentication, and protocol security.

## Read

- Primary: [MCP and Integration Protocols](../books/07-reasoning-and-tool-use/05-mcp-and-integration-protocols.md)

## Core concepts

- [MCP](../concepts/cards/mcp.md)
- [resources](../concepts/cards/resources.md)
- [tool discovery](../concepts/cards/tool-discovery.md)

## Exercise

For a mock MCP resource, record its schema, show one allowed read and one denied read, and identify where scope is derived from authenticated identity.

## Practice

- [Run the matching lab](../labs/0705-mcp-and-integration-protocols.md).

## Check yourself

1. An MCP server advertises a tool. Can any caller invoke it based on discovery alone?
2. Where does the decision about a user's allowed resources belong?
3. What would a safe integration test assert?

??? question "Answer guidance"
    1. No. Advertisement describes a capability.
    2. Enforce authorization at the service or resource boundary using the authenticated identity and trusted policy.
    3. An allowed call succeeds and the same valid input from an unauthorized caller returns no protected data.
