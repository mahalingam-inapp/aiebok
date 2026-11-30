# n8n intake workflow

[Download the n8n workflow JSON](../../assets/workflows/n8n-harborlink-intake.json){ download }

Open an n8n sandbox and choose **Import from File** from the workflow menu. Import the file, leave the workflow unpublished, and select **Execute Workflow**. The Manual Trigger feeds a Code node in JavaScript. The node emits one item for each of the five bundled cases and uses no credentials or external services. [Workflow imports](https://docs.n8n.io/workflows/export-import/) · [Manual Trigger](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.manualworkflowtrigger/)

Open the Code node output. Compare the `case` and `disposition` values with the [acceptance contract](index.md#acceptance-contract). The malformed and corrected rows share an ID. Only the corrected row reserves it. Run again and observe that the same batch produces the same results because it starts with an empty set of IDs.

## Extend the visual graph

1. Add a **Switch** after the Code node. Match `{{ $json.disposition }}` against `draft`, `review`, `reject`, and `duplicate`.
2. Connect each output to a separate **Edit Fields** node. Add a field that names the route. Inspect the output items to verify that only the expected cases reach each route.
3. Change the corrected case to urgent. Check that it moves to review and the malformed case still ends at reject.
4. Draw the boundary where a durable store would reserve IDs and confirm writes. Keep state outside the in-memory set if multiple workflow executions must share it. [Switch node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.switch/)
