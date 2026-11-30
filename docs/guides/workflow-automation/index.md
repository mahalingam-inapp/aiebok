# Visual workflow automation tools

Use one intake contract to compare a visual platform with a coding-agent implementation. Start with a manual or test trigger and end at an inspectable disposition. The [learning path](../../getting-started/learning-paths/ai-workflow-delivery.md) includes both approaches.

| Tool | Build with | Inspect |
| --- | --- | --- |
| [n8n](n8n.md) | Manual Trigger, Code, optional Switch | Node output and workflow execution |
| [Zapier](zapier.md) | Test trigger, Paths, sandbox table | Selected trigger sample, test result, Zap History |
| [Make](make.md) | Run once, Router and route filters | Input and output bundles per module |
| [Power Automate](power-automate.md) | Manual cloud flow, Condition or Switch, Compose | Flow run details and an optional sandbox approval |

## Acceptance contract

Each request has a nonempty string ID without surrounding whitespace, a category of `fare` or `access`, and urgency of `routine` or `urgent`. Validate first. Within the demonstrated batch, a previously accepted ID returns `duplicate`. A new urgent request returns `review`. A new routine request returns `draft`.

| Case | ID | Category | Urgency | Expected |
| --- | --- | --- | --- | --- |
| Routine | HL-101 | fare | routine | draft |
| Urgent | HL-102 | access | urgent | review |
| Malformed | HL-103 | billing | routine | reject |
| Corrected | HL-103 | access | routine | draft |
| Replay | HL-101 | fare | routine | duplicate |

Replay rows in order. A rejected row must leave its ID available for the corrected event. Download the [five JSON fixtures](../../assets/workflows/intake-cases.json){ download }. The [Coding Agent Delivery notebook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } implements the same contract in Python.

The n8n import and notebook keep the set of seen IDs within one batch. The other guides explain how to test across separate runs using sandbox state. An effect that must survive retries needs durable uniqueness or a destination idempotency contract. A visual lookup followed by an insert does not make the operation atomic.

## Add optional AI after the baseline

In a separate sandbox, have an approved model propose a category from synthetic text. Treat its output as a suggestion. Whitelist the allowed values, route an invalid result to review, and check the same batch with the model enabled and disabled. Compare the actual dispositions and review burden before connecting any destination.
