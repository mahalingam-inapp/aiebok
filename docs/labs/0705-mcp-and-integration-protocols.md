# Lab 7.5 — MCP and Integration Protocols

## Objective

For a mock MCP resource, record its schema, show one allowed read and one denied read, and identify where scope is derived from authenticated identity.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 5.

## Run

```bash
python labs/0705-mcp-and-integration-protocols/main.py
python -m pytest labs/0705-mcp-and-integration-protocols/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. An MCP server advertises a tool. Can any caller invoke it based on discovery alone?
2. Where does the decision about a user's allowed resources belong?
3. What would a safe integration test assert?

??? question "Answer guidance"
    1. No. Advertisement describes a capability.
    2. Enforce authorization at the service or resource boundary using the authenticated identity and trusted policy.
    3. An allowed call succeeds and the same valid input from an unauthorized caller returns no protected data.
