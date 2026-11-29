"""Audit instructional coverage and run core examples from the lecture text."""
import json
from pathlib import Path
import re
import subprocess
import sys

from applied_courses import APPLIED_COURSES
from generate_learning_paths import lecture_filename
from no_code_courses import NO_CODE_COURSES
from practicum_code import lecture_cells

ROOT = Path(__file__).resolve().parents[1]
chapters = sorted((ROOT / "docs" / "books").glob("[0-9][0-9]-*/*[0-9]-*.md"))
required = {
    "motivation": "## Why this chapter exists",
    "objectives": "## Learning objectives",
    "prerequisites": "## Before you begin",
    "mechanism illustration": '<ol class="lecture-flow"',
    "core explanation": "## Core concepts",
    "worked example": "## Worked example",
    "code": "## Follow the code",
    "code block": "```python",
    "practice": "## Engineering practice",
    "architecture": "## Architecture lens",
    "failures": "## Failure clinic",
    "evolution": "## Evolution lens",
    "mastery": "## Mastery questions",
    "knowledge check": "## Knowledge check",
    "self assessment": "## Self-assessment rubric",
    "evidence route": "## Evidence and further study",
}
failures = []
diagrams = {}
python_source = re.compile(r"^## Follow the code\n[\s\S]*?^```python\n([\s\S]*?)^```", re.MULTILINE)


def audit_diagram(path, text):
    diagram = re.search(r'<ol class="lecture-flow"[^>]*>(.*?)</ol>', text)
    if not diagram or diagram[1].count("<li>") < 3:
        failures.append(f"{path.relative_to(ROOT)}: missing a mechanism with at least three stages")
        return
    if other := diagrams.get(diagram[1]):
        failures.append(f"{path.relative_to(ROOT)}: duplicates mechanism in {other.relative_to(ROOT)}")
    diagrams[diagram[1]] = path


def audit_code(path, text, expected=None):
    block = python_source.search(text)
    if block is None:
        failures.append(f"{path.relative_to(ROOT)}: no Python block found in Follow the code")
        return
    source = block[1].strip()
    if expected is not None:
        if source != expected:
            failures.append(f"{path.relative_to(ROOT)}: the lecture and notebook code differ")
        return
    try:
        result = subprocess.run([sys.executable, "-c", source], capture_output=True, text=True, timeout=10)
        if result.returncode:
            failures.append(f"{path.relative_to(ROOT)}: example failed: {result.stderr.strip()}")
    except subprocess.TimeoutExpired:
        failures.append(f"{path.relative_to(ROOT)}: example timed out")


for chapter in chapters:
    text = chapter.read_text(encoding="utf-8")
    for label, marker in required.items():
        if marker not in text:
            failures.append(f"{chapter.relative_to(ROOT)}: missing {label}")
    audit_diagram(chapter, text)
    audit_code(chapter, text)
    if len(text.split()) < 850:
        failures.append(f"{chapter.relative_to(ROOT)}: fewer than 850 words")

if len(chapters) != 78:
    failures.append(f"expected 78 chapters, found {len(chapters)}")

additional = 0
for course in (*APPLIED_COURSES, *NO_CODE_COURSES):
    examples = lecture_cells(course)
    if course.workbook:
        notebook_path = ROOT / "docs" / "assets" / "notebooks" / f"{course.slug}.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        notebook_code = tuple("".join(cell["source"]).strip() for cell in notebook["cells"] if cell["cell_type"] == "code")
        if notebook_code != examples:
            failures.append(f"{notebook_path.relative_to(ROOT)}: generated code differs from the practicum cells")
    lectures = (lecture for _, section in course.sections for lecture in section)
    for number, lecture in enumerate(lectures, 1):
        path = ROOT / "docs" / "courses" / course.slug / lecture_filename(number, lecture)
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        markers = ["## What you will learn", "## How it works", "## Worked example", "## Try it yourself"]
        markers += ["## Follow the code", "```python"] if course.workbook else ["### Follow the example"]
        for marker in markers:
            if marker not in text:
                failures.append(f"{path.relative_to(ROOT)}: missing {marker}")
        audit_diagram(path, text)
        if course.workbook:
            audit_code(path, text, examples[number - 1])
        extra = re.search(r"^## How it works\n([\s\S]+?)^## Worked example", text, re.MULTILINE)
        if not extra or len(extra[1].split()) < 90:
            failures.append(f"{path.relative_to(ROOT)}: explanation is shorter than 90 words")
        additional += 1

if failures:
    print("Lecture coverage audit failed:")
    print("\n".join(f"- {failure}" for failure in failures))
    sys.exit(1)
print(f"Lecture coverage audit passed for {len(chapters)} book chapters and {additional} other lectures. Executed {len(chapters)} core snippets and checked {len(diagrams)} distinct illustrations.")
