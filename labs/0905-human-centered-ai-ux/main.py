"""Lab 9.5: Human-Centered AI UX"""

risk = "high"
ux = {"preview": True, "approval": risk == "high", "undo_sec": 30 if risk == "high" else 0}
print(ux)
