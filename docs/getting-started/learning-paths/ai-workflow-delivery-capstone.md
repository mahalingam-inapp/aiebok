# AI Workflow Delivery Capstone

HarborLink needs a bounded intake queue. Build the same contract in a visual tool or through a reviewed coding-agent change. The workflow creates only a draft or review disposition. Keep any real notification or record update outside the exercise.

## Deliver

1. **Specify.** Write the trigger, allowed inputs, four possible dispositions, one review owner, and the boundary around external effects.
2. **Implement.** Choose n8n, Zapier, Make, Power Automate, or a coding agent. Keep the workflow in a disabled sandbox or run locally. Save the workflow definition or the patch and the exact revision reviewed.
3. **Check.** Replay the five supplied cases in order. A malformed event must be rejected without reserving its ID. A valid replay should produce one duplicate disposition and no second draft. Add a separate retry case where the destination cannot confirm the first write.
4. **Hand off.** Name who owns failed runs, how to restore the stable definition, and what evidence makes review complete. For a cross-platform extension, compare both versions case by case.

A paper walkthrough is enough for the no-code entry project. The technical extension submits a verified patch or sandbox run results. [Return to the path](ai-workflow-delivery.md) · [Shared fixture and tools](../../guides/workflow-automation/index.md)
