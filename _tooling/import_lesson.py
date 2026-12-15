#!/usr/bin/env python3
"""Bring one finished lesson from java-labs into this book.

    python3 _tooling/import_lesson.py U01-L09 --summary "One line for the catalog card."

The source is read, never written. It may be a flat file (reference_notes/U01-L09-topic.md) or a
folder holding the file and its images/U01-L09/ directory. Images land in _assets/U01-L09/ beside
the lesson, because Synapse serves lesson-local images only from _assets/ (synapse ADR RS013).

Afterwards run prove.py --mark on the lesson, then validate-book (see AGENTS.md).
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
STUDY = Path.home() / "Development/homelab/java-labs/docs/study"

# The alt text may hold brackets of its own (`scores[0] = 1`), so it runs to the first `](images/`.
IMAGE = re.compile(r"(!\[.*?\]\()(?:\./)?images/([^)\s]+)(\))")


def die(message: str) -> None:
    sys.exit(f"✗ {message}")


def find_source(notes: Path, lesson: str) -> Path:
    found = sorted([*notes.glob(f"{lesson}-*.md"), *notes.glob(f"{lesson}-*/{lesson}-*.md")])
    if len(found) != 1:
        die(f"expected one file for {lesson} in {notes}, found {len(found)}: {[str(p) for p in found]}")
    return found[0]


def unit_dir(plans: Path, unit: str) -> str:
    """`## U01 Java from zero` → `01-java-from-zero`. An existing folder for the unit wins."""
    number = unit[1:]
    existing = sorted(p.name for p in BOOK.glob(f"{number}-*") if p.is_dir())
    if existing:
        return existing[0]
    heading = re.search(rf"^## {unit} (.+)$", plans.read_text(encoding="utf-8"), re.M)
    if not heading:
        die(f"no `## {unit} …` heading in {plans}")
    return f"{number}-{re.sub(r'[^a-z0-9]+', '-', heading.group(1).lower()).strip('-')}"


def drop_viewing_tip(text: str) -> str:
    """Remove the `Viewing tip` quote line, and the empty `>` line that set it apart."""
    text = re.sub(r"^>[ \t]*\n(?=> \*\*Viewing tip:\*\*)", "", text, flags=re.M)
    return re.sub(r"^> \*\*Viewing tip:\*\*.*\n", "", text, flags=re.M)


def untag_output_fences(text: str) -> str:
    """```text straight after another tagged fence → an untagged fence.

    Synapse folds adjacent tagged fences into one card with language tabs, which would hide a
    program's output behind a tab. Untagged fences are left alone.
    """
    out: list[str] = []
    open_tag: str | None = None  # the info string of the fence we are inside
    previous: str | None = None  # the fence that just closed, if only blank lines followed it
    for line in text.split("\n"):
        fence = re.match(r"^( *)```(.*)$", line)
        if fence and open_tag is None:
            open_tag = fence.group(2).strip()
            if open_tag == "text" and previous:
                line = f"{fence.group(1)}```"
        elif fence and not fence.group(2).strip():
            previous, open_tag = open_tag, None
        elif open_tag is None and line.strip():
            previous = None
        out.append(line)
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lesson", help="lesson id, such as U01-L09")
    ap.add_argument("--summary", required=True, help="one line for the catalog card")
    ap.add_argument("--study", type=Path, default=STUDY, help="folder with reference_notes/ and LESSON-PLANS.md")
    ap.add_argument("--force", action="store_true", help="replace a lesson that is already in the book")
    args = ap.parse_args()

    if not re.fullmatch(r"U\d\d-L\d\d[a-z]?", args.lesson):
        die(f"{args.lesson} is not a lesson id like U01-L09")

    source = find_source(args.study / "reference_notes", args.lesson)
    text = source.read_text(encoding="utf-8")
    heading = re.match(r"# (.+)\n", text)
    if not heading:
        die(f"{source.name} does not open with a `# Title` line")

    chapter = BOOK / unit_dir(args.study / "LESSON-PLANS.md", args.lesson[:3])
    target = chapter / source.name
    if target.exists() and not args.force:
        die(f"{target.relative_to(BOOK)} exists. --force replaces it, and its hand edits are lost")

    # Every image must exist before anything is written, so a failed import leaves no half lesson.
    prefix = f"{args.lesson}/"
    copies: dict[Path, Path] = {}

    def relink(m: re.Match[str]) -> str:
        name = m.group(2).removeprefix(prefix)
        image = source.parent / "images" / m.group(2)
        if not image.is_file():
            die(f"{source.name} shows a missing image: {image}")
        copies[image] = chapter / "_assets" / args.lesson / name
        return f"{m.group(1)}_assets/{prefix}{name}{m.group(3)}"

    text = IMAGE.sub(relink, untag_output_fences(drop_viewing_tip(text)))
    if "](images/" in text:
        die(f"{source.name} has an image link this script did not rewrite")
    title = heading.group(1).replace("`", "").replace("*", "")
    front = "\n".join(
        ["---", f"title: {json.dumps(title, ensure_ascii=False)}",
         f"summary: {json.dumps(args.summary, ensure_ascii=False)}", "---", "", ""]
    )

    for image, copy in copies.items():
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(image, copy)
    chapter.mkdir(exist_ok=True)
    target.write_text(front + text, encoding="utf-8")
    print(f"✓ {target.relative_to(BOOK)} ({len(copies)} images)")


if __name__ == "__main__":
    main()
