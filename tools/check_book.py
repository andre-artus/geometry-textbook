"""Check the textbook's structure; run with Python 3 from any directory.

This checks files and conventions, not the truth of mathematical proofs.
Uses only the Python standard library.
"""

from collections import Counter
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from theme_diagrams import theme_style
from markdown_links import heading_ids, without_fences


ROOT = Path(__file__).resolve().parents[1]
ERRORS = []
NS = {"s": "http://www.w3.org/2000/svg"}
THEOREM_ID = r"(?:T|L)-[A-Z]\d{2}-\d{2}"


def check(condition, message):
    if not condition:
        ERRORS.append(message)


def read(path):
    return path.read_text(encoding="utf-8")


def prose(text):
    return re.sub(r"```.*?```|`[^`]*`", "", text, flags=re.S)


def anchors(text):
    # Custom HTML IDs are not recognised by every Markdown reader. Require
    # a destination that still exists when a reader removes those HTML tags.
    return heading_ids(text)


def numbered(text):
    return re.findall(r"^(\d+)\. ", text, re.M)


docs = sorted(ROOT.rglob("*.md"))
svgs = sorted((ROOT / "diagrams").rglob("*.svg"))
link_count = 0
linked_diagrams = set()
for doc in docs:
    text = read(doc)
    clean = prose(text)
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", clean):
        if target.startswith(("http:", "https:", "mailto:")):
            continue
        link_count += 1
        path, _, anchor = target.partition("#")
        dest = (doc.parent / path).resolve() if path else doc
        check(dest.is_file(), f"{doc.relative_to(ROOT)}: missing {target}")
        if dest.is_file() and anchor:
            check(anchor in anchors(read(dest)),
                  f"{doc.relative_to(ROOT)}: missing Markdown heading {target}")
        if dest.suffix == ".svg":
            linked_diagrams.add(dest)
    explicit = re.findall(r'<a\s+id="([^"]+)"', without_fences(text))
    check(len(explicit) == len(set(explicit)), f"Duplicate anchors: {doc}")
    check(not set(explicit) & heading_ids(text),
          f"HTML alias duplicates a generated heading ID: {doc}")
    # Each contiguous Markdown table must keep its column count.
    columns = None
    for row in re.sub(r"```.*?```", "", text, flags=re.S).splitlines():
        if row.startswith("|"):
            count = len(re.findall(r"(?<!\\)\|", row))
            if columns is None:
                columns = count
            check(count == columns, f"Inconsistent table columns: {doc}: {row}")
        else:
            columns = None

roadmap = read(ROOT / "CURRICULUM.md")
order = re.findall(r"^\| ([A-Z]\d{2}) \|", roadmap, re.M)
check(len(order) == len(set(order)) == 48, "Roadmap needs 48 distinct chapter IDs")
positions = {chapter: i for i, chapter in enumerate(order)}
for row in roadmap.splitlines():
    match = re.match(r"^\| ([A-Z]\d{2}) \|.*\| ([^|]+) \|$", row)
    if match:
        chapter, prerequisites = match.groups()
        for prerequisite in re.findall(r"\b[A-Z]\d{2}\b", prerequisites):
            check(prerequisite in positions and positions[prerequisite] < positions[chapter],
                  f"Forward/missing roadmap prerequisite: {chapter} -> {prerequisite}")

chapters = sorted((ROOT / "chapters").rglob("*.md"))
solutions = sorted((ROOT / "solutions").rglob("*.md"))
check(len(chapters) == len(solutions) == len(order), "Chapter/solution totals differ")
chapter_ids = []
exercise_count = 0
for chapter in chapters:
    relative = chapter.relative_to(ROOT / "chapters")
    solution = ROOT / "solutions" / relative
    check(solution.is_file(), f"Missing matching solutions: {relative}")
    if not solution.is_file():
        continue
    text, answers = read(chapter), read(solution)
    match = re.match(r"# ([A-Z]\d{2})\b", text)
    check(match is not None, f"Missing chapter identifier: {relative}")
    if match:
        chapter_id = match.group(1)
        chapter_ids.append(chapter_id)
        check(bool(re.search(rf"\b{chapter_id}\b", answers.splitlines()[0])),
              f"Solution ID mismatch: {relative}")
    if relative.name == "04-cumulative-assessments-and-onward-study.md":
        questions = re.split(r"^## [^\n]*Optional onward study", text.split("## 2. Set A", 1)[1],
                             maxsplit=1, flags=re.M)[0]
    else:
        section = re.search(r"^## [^\n]*Exercises\b[^\n]*\n(.*?)(?=^## |\Z)",
                            text, re.M | re.S)
        check(section is not None, f"Missing exercise section: {relative}")
        questions = section.group(1) if section else ""
    numbers = numbered(questions)
    check(bool(numbers) and numbers == [str(i) for i in range(1, len(numbers) + 1)],
          f"Exercise numbering gap/duplicate: {relative}")
    check(numbers == numbered(answers), f"Exercise/answer coverage mismatch: {relative}")
    exercise_count += len(numbers)
    check(bool(re.search(r"^## [^\n]*Diagnostic", text, re.M)),
          f"Missing diagnostic: {relative}")
    for content, label in [(text, "questions"), (answers, "answers")]:
        tail = content[content.lower().rfind("exit check"):]
        check(set(re.findall(r"\bE([1-4])(?:\.|:)", tail)) == set("1234"),
              f"Incomplete exit {label}: {relative}")
check(Counter(chapter_ids) == Counter(order), "Roadmap/file chapter IDs differ")

register = read(ROOT / "reference/theorems.md")
registered = re.findall(rf"^\| ({THEOREM_ID})(?:, optional)? \|", register, re.M)
check(len(registered) == len(set(registered)), "Duplicate theorem-register IDs")
used = set()
for doc in chapters + solutions:
    used.update(re.findall(rf"\b{THEOREM_ID}\b", read(doc)))
check(not used - set(registered), f"Unregistered theorem IDs: {sorted(used - set(registered))}")
for identifier in registered:
    chapter_id = identifier.split("-")[1]
    homes = [p for p in chapters if read(p).startswith(f"# {chapter_id}")]
    check(len(homes) == 1 and identifier in read(homes[0]),
          f"Theorem ID missing from its chapter: {identifier}")

# Check the explicit theorem-ID edges recorded in the dependency column.
# This is a register check, not an extraction or verification of the proofs.
dependencies = {}
for row in register.splitlines():
    match = re.match(rf"^\| ({THEOREM_ID})(?:, optional)? \|.*\| ([^|]+) \|$", row)
    if match:
        dependencies[match[1]] = set(re.findall(THEOREM_ID, match[2]))
active, visited = set(), set()


def visit(identifier):
    if identifier in active:
        ERRORS.append(f"Cycle in registered theorem dependencies: {identifier}")
        return
    if identifier in visited:
        return
    active.add(identifier)
    for dependency in dependencies.get(identifier, set()):
        check(dependency in registered, f"Unknown registered dependency: {dependency}")
        visit(dependency)
    active.remove(identifier)
    visited.add(identifier)


for identifier in dependencies:
    visit(identifier)


def check_text_fonts(element, inherited, path):
    family = element.get("font-family", inherited)
    if element.tag == "{" + NS["s"] + "}text":
        label = "".join(element.itertext())
        check(family.startswith(("Cambria,", "Cambria Math,")),
              f"Text font convention: {path.name}: {label}")
        check(not re.search(r"\\[A-Za-z]+|\b(?:ell|alpha|beta|gamma)\b", label),
              f"Raw mathematical label: {path.name}: {label}")
    for child in element:
        check_text_fonts(child, family, path)


for path in svgs:
    try:
        element = ET.parse(path).getroot()
    except ET.ParseError as error:
        ERRORS.append(f"Invalid SVG {path.name}: {error}")
        continue
    title, desc = element.find("s:title", NS), element.find("s:desc", NS)
    check(element.get("viewBox") and element.get("role") == "img", f"SVG root metadata: {path}")
    check(title is not None and bool(title.text) and desc is not None and bool(desc.text),
          f"SVG title/description: {path}")
    ids = [node.get("id") for node in element.iter() if node.get("id")]
    check(len(ids) == len(set(ids)), f"Duplicate SVG IDs: {path}")
    labelled = element.get("aria-labelledby", "").split()
    check(len(labelled) >= 2 and all(key in ids for key in labelled), f"SVG accessibility: {path}")
    check("Arial" not in read(path), f"Unexpected Arial font: {path}")
    style = element.find('s:style[@id="diagram-theme"]', NS)
    expected_style = ET.fromstring(theme_style(read(path))).text
    check(style is not None and style.text == expected_style,
          f"SVG light/dark theme missing or stale: {path}")
    for node in element.iter():
        check(node.tag.rsplit("}", 1)[-1] not in ("script", "foreignObject"), f"SVG active content: {path}")
        for key, value in node.attrib.items():
            check(not key.lower().startswith("on"), f"SVG event handler: {path}")
            if key.endswith("href"):
                check(value.startswith("#"), f"External SVG dependency: {path}: {value}")
            for target in re.findall(r"url\(([^)]+)\)", value):
                check(target.startswith("#") and target[1:] in ids,
                      f"Missing/external SVG resource: {path}: {target}")
    check_text_fonts(element, "", path)
check(set(p.resolve() for p in svgs) <= linked_diagrams, "Unlinked diagram files")

print(f"Chapters: {len(chapters)}; matching solution files: {len(solutions)}")
print(f"Numbered exercises/assessment questions with answers: {exercise_count}")
print(f"Exit checks: {4 * len(chapters)}; registered theorems/lemmas: {len(registered)}")
print(f"Markdown files: {len(docs)}; local links/anchors: {link_count}; SVGs: {len(svgs)}")
print(f"Errors: {len(ERRORS)}")
for error in ERRORS:
    print(error)
raise SystemExit(bool(ERRORS))
