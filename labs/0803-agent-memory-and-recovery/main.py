"""Lab 8.3: Agent Memory and Recovery"""

from pathlib import Path
from tempfile import TemporaryDirectory
import json

def apply_once(destination, request_id, value):
    if destination.exists():
        results = json.loads(destination.read_text())
    else:
        results = {}
    if request_id not in results:
        results[request_id] = value
        destination.write_text(json.dumps(results))
    return results[request_id]

with TemporaryDirectory() as folder:
    output = Path(folder) / "orders.json"
    checkpoint = Path(folder) / "checkpoint.json"
    checkpoint.write_text(json.dumps({"request_id": "req-1", "done": False}))
    apply_once(output, "req-1", "laptop assigned")
    # Simulate interruption before the checkpoint is marked done.
    restored = json.loads(checkpoint.read_text())
    assert not restored["done"]
    result = apply_once(output, restored["request_id"], "laptop assigned")
    assert len(json.loads(output.read_text())) == 1
    print("Restored result:", result)
# The file fixture assumes one worker and no interruption during a file write.
