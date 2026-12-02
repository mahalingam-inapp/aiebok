"""Lab 1.1: What Intelligence Means"""

import re

def route(report):
    words = set(re.findall(r"[a-z]+", report.lower()))
    return "inspect" if "outage" in words else "ordinary queue"

reports = [
    ("Lift outage at North Pier", "inspect"),
    ("No outage; lift working", "ordinary queue"),
]
for text, expected in reports:
    print(f"{text} -> {route(text)} (dispatcher: {expected})")
assert route(reports[1][0]) != reports[1][1]
