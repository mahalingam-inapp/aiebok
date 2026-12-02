"""Render the worked cases, demonstrations, and lesson checks."""

import re

from chapter_catalog import get_chapter_hook, get_knowledge_check
from lecture_illustrations import DEMONSTRATION_NOTES


def check_parts(book_no, chapter_no, topics):
    *questions, guidance = get_knowledge_check(book_no, chapter_no, topics)
    answers = re.split(r"\s+Q[23]:\s+", guidance.removeprefix("Q1: "))
    return list(zip(questions, answers, strict=True))


def failure_clinic(book_no, chapter_no, topics, investigation=None):
    question, answer = check_parts(book_no, chapter_no, topics)[1]
    prompt = f"""**Diagnosis exercise:** {question}

??? question "Diagnosis guidance"
    {answer}"""
    return f"{prompt}\n\n{investigation}" if investigation else prompt


def render_knowledge_check(book_no, chapter_no, topics):
    checks = check_parts(book_no, chapter_no, topics)
    questions = "\n".join(f"{i}. {question}" for i, (question, _) in enumerate(checks, 1))
    answers = "\n".join(f"    {i}. {answer}" for i, (_, answer) in enumerate(checks, 1))
    return f'{questions}\n\n??? question "Answer guidance"\n{answers}'


def render_chapter_hook(title, topics, book_no, chapter_no):
    code = get_chapter_hook(book_no, chapter_no, title, topics)
    explanation = DEMONSTRATION_NOTES.get((book_no, chapter_no))
    observation = f"\n\n**Read the result.** {explanation}" if explanation else ""
    return f"""## Follow the code

Run the Python example and compare its output with your prediction.

```python
{code}
```{observation}"""
