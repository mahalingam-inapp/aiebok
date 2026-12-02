"""Lab 9.3: AI-Native Development Workflow"""

REPO_RULES = ["run tests before commit", "use internal SDK docs", "no new deps without ADR"]
task = "add checkpoint resume"
checklist = [rule for rule in REPO_RULES]
print({"task": task, "agent_checklist": checklist})
