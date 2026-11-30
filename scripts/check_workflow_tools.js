const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const assets = path.join(__dirname, "../docs/assets/workflows");
const read = (name) => JSON.parse(fs.readFileSync(path.join(assets, name), "utf8"));
const workflow = read("n8n-harborlink-intake.json");
const cases = read("intake-cases.json");
assert.equal(workflow.active, false);
assert.deepEqual(workflow.nodes.map(({ type }) => type),
  ["n8n-nodes-base.manualTrigger", "n8n-nodes-base.code"]);
const [trigger, evaluator] = workflow.nodes;
assert.equal(workflow.connections[trigger.name].main[0][0].node, evaluator.name);
assert.ok(workflow.nodes.every((node) => !node.credentials));

// Exercise the shipped Code node with its bundled data, without n8n or any network calls.
const actual = new Function(evaluator.parameters.jsCode)().map(({ json }) => json);
assert.deepEqual(actual, cases.map(({ case: name, event, expected }) =>
  ({ case: name, id: event.id, disposition: expected })));
console.log("n8n fixture matches all five workflow outcomes.");
