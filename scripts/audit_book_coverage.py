"""Audit instructional coverage and run core examples from the lecture text."""
import json
from pathlib import Path
import re
import subprocess
import sys

from applied_courses import APPLIED_COURSES
from book_readings import BOOK_READINGS
from chapter_enrichments import render_knowledge_check
from course_checkpoints import CHECKPOINT_GUIDANCE
from course_projects import PROJECT_INPUTS, TECHNICAL_PROJECTS
from generate_books import BOOKS, chapter_filename, course_slug
from generate_learning_paths import lecture_filename
from no_code_courses import NO_CODE_COURSES
from practicum_code import lecture_cells
from supplemental_checks import SUPPLEMENTAL_CHECKS
from textbook_readings import READINGS

ROOT = Path(__file__).resolve().parents[1]
chapters = sorted((ROOT / "docs" / "books").glob("[0-9][0-9]-*/*[0-9]-*.md"))
required = {
    "motivation": "## Why this chapter exists",
    "prerequisites": "## Before you begin",
    "mechanism outline": '<ol class="lecture-flow"',
    "core explanation": "## Core concepts",
    "worked example": "## Worked example",
    "code": "## Follow the code",
    "code block": "```python",
    "practice": "## Engineering practice",
    "failures": "## Failure clinic",
    "knowledge check": "## Knowledge check",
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


def check_text(path, text, fragments):
    for fragment in fragments:
        if fragment not in text:
            failures.append(f"{path.relative_to(ROOT)}: missing {fragment[:80]!r}")


def notebook_text(course):
    path = ROOT / "docs" / "assets" / "notebooks" / f"{course}.ipynb"
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    return path, "\n".join("".join(cell["source"]) for cell in cells if cell["cell_type"] == "markdown")


project_headings = ("## Course project", "### Start here", "### What to submit", "### How to check your work")
for number, book in enumerate(BOOKS, 1):
    slug = course_slug(number, book["title"])
    directory = ROOT / "docs" / "books" / slug
    overview = directory / "index.md"
    readings = BOOK_READINGS.get(number)
    if number > 1 and (readings is None or len(readings) != len(book["chapters"])):
        raise ValueError(f"Missing authored chapter readings for {book['title']}")
    project = TECHNICAL_PROJECTS[number - 1]
    checkpoints = CHECKPOINT_GUIDANCE[number - 1]
    check_text(overview, overview.read_text(encoding="utf-8"), (*project_headings, *project, *checkpoints))
    workbook, workbook_text = notebook_text(slug)
    check_text(workbook, workbook_text, (*project_headings, *project, *checkpoints))
    for chapter, (title, _, topics, practice, _) in enumerate(book["chapters"], 1):
        path = directory / chapter_filename(chapter, title)
        check = render_knowledge_check(number, chapter, topics)
        check_text(path, path.read_text(encoding="utf-8"), (practice, check))
        check_text(workbook, workbook_text, (practice,))
        if readings:
            reading = readings[chapter - 1]
            check_text(path, path.read_text(encoding="utf-8"), (f"## Worked walkthrough\n\n{reading}",))
            check_text(workbook, workbook_text, (reading.replace("### ", "##### ", 1),))


for chapter in chapters:
    text = chapter.read_text(encoding="utf-8")
    for label, marker in required.items():
        if marker not in text:
            failures.append(f"{chapter.relative_to(ROOT)}: missing {label}")
    audit_diagram(chapter, text)
    audit_code(chapter, text)

if len(chapters) != 78:
    failures.append(f"expected 78 chapters, found {len(chapters)}")

additional = 0
for course in (*APPLIED_COURSES, *NO_CODE_COURSES):
    directory = ROOT / "docs" / "courses" / course.slug
    overview = directory / "index.md"
    project = (PROJECT_INPUTS[course.slug], course.project, course.standard)
    check_text(overview, overview.read_text(encoding="utf-8"), (*project_headings, *project))
    examples = lecture_cells(course)
    if course.workbook:
        workbook, workbook_text = notebook_text(course.slug)
        check_text(workbook, workbook_text, (*project_headings, *project))
        notebook_path = ROOT / "docs" / "assets" / "notebooks" / f"{course.slug}.ipynb"
        notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
        notebook_code = tuple("".join(cell["source"]).strip() for cell in notebook["cells"] if cell["cell_type"] == "code")
        if notebook_code != examples:
            failures.append(f"{notebook_path.relative_to(ROOT)}: generated code differs from the practicum cells")
    lectures = (lecture for _, section in course.sections for lecture in section)
    for number, lecture in enumerate(lectures, 1):
        path = directory / lecture_filename(number, lecture)
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        markers = ["## What you will learn", "## How it works", "## Worked example", "## Try it yourself"]
        markers += ["## Follow the code", "```python"] if course.workbook else ["### Follow the example"]
        for marker in markers:
            if marker not in text:
                failures.append(f"{path.relative_to(ROOT)}: missing {marker}")
        check_text(path, text, (lecture.practice, lecture.answer))
        audit_diagram(path, text)
        if course.workbook:
            audit_code(path, text, examples[number - 1])
            reading = re.sub(r"^### ", "##### ", READINGS[course.slug][number - 1], flags=re.MULTILINE)
            check_text(workbook, workbook_text, (reading, lecture.practice, lecture.answer))
        extra = re.search(r"^## How it works\n([\s\S]+?)^## Worked example", text, re.MULTILINE)
        if not extra or len(extra[1].split()) < 90:
            failures.append(f"{path.relative_to(ROOT)}: explanation is shorter than 90 words")
        additional += 1

guided_lessons = 0
for path in sorted((ROOT / "docs" / "lessons").glob("*.md")):
    if path.stem == "index":
        continue
    text = path.read_text(encoding="utf-8")
    slug = path.stem.removeprefix("sup-")
    expected = SUPPLEMENTAL_CHECKS[slug] if path.stem.startswith("sup-") else '??? question "Answer guidance"'
    check_text(path, text, ("## Check yourself", expected))
    guided_lessons += 1

if failures:
    print("Lecture coverage audit failed:")
    print("\n".join(f"- {failure}" for failure in failures))
    sys.exit(1)
print(f"Lecture coverage audit passed for {len(chapters)} book chapters and {additional} other lectures. Executed {len(chapters)} core snippets and checked {len(diagrams)} distinct mechanism outlines.")
print(f"Verified project briefs for {len(BOOKS) + len(APPLIED_COURSES) + len(NO_CODE_COURSES)} courses and completion checks for {guided_lessons} guided lessons.")
