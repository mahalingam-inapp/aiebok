"""Compare the published learning cards with the lecture Markdown and HTML.

This audit reads the build output. It does not import the card renderer or use
its intermediate data structures.
"""
from argparse import ArgumentParser
from dataclasses import dataclass, field
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from topic_knowledge import TOPIC_FACTS, normalize


ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
SECTIONS = re.compile(r"^## (.+)\n([\s\S]*?)(?=^## |\Z)", re.MULTILINE)
CODE = re.compile(r"^```python\n([\s\S]*?)^```", re.MULTILINE)
FLOW = re.compile(r'<ol class="lecture-flow"[^>]*>(.*?)</ol>')


@dataclass
class Card:
    role: str
    content: list[str] = field(default_factory=list)
    code: list[str] = field(default_factory=list)
    steps: list[str] = field(default_factory=list)
    source: str = ""


class Document(HTMLParser):
    def __init__(self, path):
        super().__init__(convert_charrefs=True)
        self.ids = set()
        self.cards = []
        self.links = []
        self.illustrations = []
        self.card = None
        self.code = False
        self.step = None
        self.flow = False
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "section" and "slide" in attrs.get("class", "").split():
            self.card = Card(attrs.get("data-card-role", ""))
            self.cards.append(self.card)
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
            if self.card and "data-lecture-section" in attrs:
                self.card.source = attrs["href"]
        if tag == "img" and "assets/illustrations/" in attrs.get("src", ""):
            self.illustrations.append((attrs["src"], attrs.get("alt", "")))
        if self.card:
            if tag == "code":
                self.code = True
            if tag == "ol" and attrs.get("class") == "lecture-flow":
                self.flow = True
            if tag == "li" and self.flow:
                self.step = []

    def handle_endtag(self, tag):
        if self.card:
            if tag == "section":
                self.card = None
            elif tag == "code":
                self.code = False
            elif tag == "li" and self.step is not None:
                self.card.steps.append("".join(self.step).strip())
                self.step = None
            elif tag == "ol":
                self.flow = False

    def handle_data(self, data):
        if self.card:
            self.card.content.append(data)
            if self.code:
                self.card.code.append(data)
            if self.step is not None:
                self.step.append(data)


def plain(text):
    return " ".join(text.split())


def resolve(path, href):
    parts = urlsplit(href)
    target = (path.parent / unquote(parts.path)).resolve() if parts.path else path.resolve()
    return (target / "index.html" if target.is_dir() else target), parts.fragment


def audit(site, flat=False):
    errors = []
    verified = 0
    illustrated = 0
    directory_name = "concept-decks"
    concept_index = site / directory_name / "index.html"
    concept_links = {}
    for href in Document(concept_index).links:
        _, _, anchor = href.partition("#concept-")
        if anchor:
            if anchor in concept_links:
                errors.append(f"{anchor}: repeated directory entry")
            concept_links[anchor] = href
    if set(concept_links) != TOPIC_FACTS.keys():
        errors.append("The concept directory does not match the published concept inventory.")
    card_ids = {}

    def ids(path):
        if path not in card_ids:
            card_ids[path] = Document(path).ids
        return card_ids[path]

    for key, href in concept_links.items():
        target, anchor = resolve(concept_index, href)
        if not target.is_file() or anchor not in ids(target):
            errors.append(f"{key}: unresolved concept card link")

    for source in sorted((*DOCS.glob("books/*/[0-9][0-9]-*.md"), *DOCS.glob("courses/*/[0-9][0-9]-*.md"))):
        uri = source.relative_to(DOCS)
        sections = dict(SECTIONS.findall(source.read_text(encoding="utf-8")))
        lecture_path = (site / uri.with_suffix(".html") if flat else
                        site / uri.with_suffix("") / "index.html").resolve()
        card_path = site / "slides" / uri.with_suffix(".html")
        if not lecture_path.is_file() or not card_path.is_file():
            errors.append(f"{uri}: missing lecture or card set")
            continue
        lecture = Document(lecture_path)
        deck = Document(card_path)
        if not any(resolve(lecture_path, href)[0] == card_path for href in lecture.links if "slides/" in href):
            errors.append(f"{uri}: missing link to its card set")
        if not any(resolve(card_path, href) == (lecture_path, "") for href in deck.links):
            errors.append(f"{uri}: missing return link to the lecture")
        roles = {}
        for card in deck.cards:
            roles.setdefault(card.role, []).append(card)
            if card.source:
                target, anchor = resolve(card_path, card.source)
                if target != lecture_path or anchor not in lecture.ids:
                    errors.append(f"{uri}: broken card-to-section link for {card.role}")
            elif card.role not in {"", "case"}:
                errors.append(f"{uri}: missing section link for {card.role}")
        if 'class="lecture-figure"' in sections.get("Worked example", "") + sections.get("Follow the mechanism", ""):
            lecture_figures = [(resolve(lecture_path, src)[0], alt) for src, alt in lecture.illustrations]
            card_figures = [(resolve(card_path, src)[0], alt) for src, alt in deck.illustrations]
            if (len(lecture_figures) != 1 or lecture_figures != card_figures
                    or len(roles.get("illustration", [])) != 1
                    or not all(path.is_file() and alt.strip() for path, alt in lecture_figures)):
                errors.append(f"{uri}: missing or mismatched illustrated card")
            else:
                illustrated += 1
        required = {"outcome", "case", "mechanism", "example", "practice"}
        core = uri.parts[0] == "books"
        required |= {"concept", "evaluation", "check", "failure"} if core else {"explanation", "reading"}
        if "Worked walkthrough" in sections:
            required.add("reading")
        if "Follow the code" in sections:
            required.add("code")
        if "### Follow the example" in sections.get("Worked example", ""):
            required.add("worked-trace")
        if missing := required - roles.keys():
            errors.append(f"{uri}: missing card roles {sorted(missing)}")
            continue

        def expect(role, text):
            if plain(text) not in plain(" ".join(chunk for card in roles[role] for chunk in card.content)):
                errors.append(f"{uri}: {role} card omitted lecture content {plain(text)[:90]!r}")

        expected_case = next((body for title, body in sections.items()
                              if title not in {"Before you begin", "Why this chapter exists", "What you will learn"}), "")
        if expected_case:
            expect("case", expected_case.strip().split("\n\n")[0])
        outcome = "Why this chapter exists" if core else "What you will learn"
        expect("outcome", sections[outcome].strip())
        illustration = FLOW.search(sections["Follow the mechanism"])[1]
        expected_steps = [unescape(item) for item in re.findall(r"<li>(.*?)</li>", illustration)]
        if roles["mechanism"][0].steps != expected_steps:
            errors.append(f"{uri}: card diagram does not match the lecture")
        if "code" in required:
            snippet = CODE.search(sections["Follow the code"])[1]
            if "".join(roles["code"][0].code).strip() != snippet.strip():
                errors.append(f"{uri}: card code does not match the lecture")

        if core:
            if walkthrough := sections.get("Worked walkthrough"):
                title, _, body = walkthrough.strip().partition("\n\n")
                expect("reading", title.removeprefix("### "))
                expect("reading", body.split("\n\n", 1)[0])
            fields = dict(re.findall(r"^\*\*([^\n]+?):\*\* (.+)$", sections["Worked example"], re.MULTILINE))
            for key in ("Situation", "Baseline", "Application"):
                expect("example", fields[key])
            for key in ("Test cases", "Measurement"):
                expect("evaluation", fields[key])
            for title in re.findall(r"^### (.+)$", sections["Core concepts"], re.MULTILINE):
                if "concept-" + normalize(title) not in deck.ids:
                    errors.append(f"{uri}: missing anchored concept card for {title}")
            for question in re.findall(r"^\d+\. (.+)$", sections["Knowledge check"], re.MULTILINE):
                expect("check", question)
            for answer in re.findall(r"^    \d+\. (.+)$", sections["Knowledge check"], re.MULTILINE):
                expect("check", answer)
            diagnosis = re.search(r"^\*\*Diagnosis exercise:\*\* (.+)$", sections["Failure clinic"], re.MULTILINE)
            if diagnosis:
                expect("failure", diagnosis[1])
        else:
            expect("example", sections["Worked example"].strip().split("\n\n")[0])
            parts = re.split(r"^### (.+)\n", sections["How it works"].strip(), flags=re.MULTILINE)
            expect("explanation", parts[0].strip())
            for title, body in zip(parts[1::2], parts[2::2], strict=True):
                expect("reading", title)
                expect("reading", body.strip().split("\n\n")[0])
            if "worked-trace" in required:
                for field in re.findall(r"^\*\*(?:Given|Walkthrough):\*\* (.+)$",
                                        sections["Worked example"], re.MULTILINE):
                    expect("worked-trace", field)
            feedback = re.search(r'\?\?\? success "Compare your answer"\n\s+([^\n]+)', sections["Try it yourself"])
            if feedback:
                expect("practice", feedback[1])
        verified += 1

    if errors:
        for error in errors:
            print(error)
        raise SystemExit(f"Learning card audit failed with {len(errors)} issue(s).")
    print(f"Learning card audit passed for {verified} published lecture/card pairs, including {illustrated} "
          f"with matching figures, and {len(concept_links)} concept links.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("site", nargs="?", type=Path, default=ROOT / "site")
    parser.add_argument("--flat", action="store_true", help="Check a build produced with --no-directory-urls.")
    args = parser.parse_args()
    audit(args.site.resolve(), args.flat)
