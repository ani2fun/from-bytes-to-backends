#!/usr/bin/env python3
"""Prove that every ```java run program prints the output its page shows.

    python3 _tooling/prove.py [lesson.md …]          check the programs already marked `run`
    python3 _tooling/prove.py --mark [lesson.md …]   mark each ```java program that passes

A program passes when it compiles as Main.java, exits 0 twice with no arguments and no input, and
both times prints exactly the next output block. The sandbox renames the first top-level class to
Main (synapse java_rewriter.rs), so this does too. Needs JDK 25: JAVA25_HOME, or java_home on macOS.

A program containing `TODO` is a faded example, and the next ```java program is its completed version.
The pair passes when the faded one compiles, does not print the expected output yet, and is the
completed one except for its TODO lines and the stubs that end in `// replace this line`. A completed
version may end in an uncaught exception, as long as the page shows it.
"""

import argparse
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

BOOK = Path(__file__).resolve().parent.parent
FENCE = re.compile(r"^```([^\n]*)\n(.*?)^```[ \t]*$", re.S | re.M)
MAIN_METHOD = re.compile(r"(?:(?:public|protected|private|static|final)\s+)*void\s+main\s*\(")
TOP_CLASS = re.compile(
    r"^(?:public\s+)?(?:(?:final|abstract|static|sealed|non-sealed)\s+)*class\s+(\w+)\b", re.M
)


def jdk_bin() -> Path:
    home = os.environ.get("JAVA25_HOME")
    if not home:
        home = subprocess.run(
            ["/usr/libexec/java_home", "-v", "25"], capture_output=True, text=True, check=True
        ).stdout.strip()
    return Path(home) / "bin"


def as_main(source: str) -> str:
    """The source the sandbox compiles."""
    if re.search(r"\bclass\s+Main\b", source):
        return source
    for m in MAIN_METHOD.finditer(source):
        before = source[: m.start()]
        if before.count("{") == before.count("}"):
            return source  # a compact source file is already Main
    first = TOP_CLASS.search(source)
    return re.sub(rf"\b{first.group(1)}\b", "Main", source) if first else source


def lines(text: str) -> list[str]:
    return [line.rstrip() for line in text.strip("\n").split("\n")]


def code_lines(source: str) -> list[str]:
    """The source without its gaps: no TODOs, stubs, trailing comments or blank lines."""
    kept = [x for x in source.split("\n") if "TODO" not in x and not x.endswith("// replace this line")]
    return [y for y in (re.sub(r"(^|\s)//.*", "", x).strip() for x in kept) if y]


def faded_failure(
    faded: str, shown: str | None, completed: str | None, completed_shown: str | None, java: Path
) -> str | None:
    """Why a faded example does not match its completed version, or None when it does."""
    if completed is None:
        return "faded, but no completed program follows it"
    if shown is None or completed_shown is None or lines(shown) != lines(completed_shown):
        return "its expected output differs from the completed program's"
    rest = iter(code_lines(completed))
    for line in code_lines(faded):
        if line not in rest:  # consumes `rest`, so the order counts too
            return f"not in the completed program: {line}"
    why = failure(completed, completed_shown, java, may_crash=True)
    if why:
        return f"its completed program {why}"
    why = failure(faded, shown, java, may_crash=True)
    if why is None:
        return "already prints the expected output, so nothing is left to do"
    return why if why.startswith(("does not compile", "still running")) else None


def failure(source: str, shown: str | None, java: Path, may_crash: bool = False) -> str | None:
    """Why the program does not prove its page, or None when it does."""
    if shown is None:
        return "no output block follows it"
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "Main.java").write_text(as_main(source), encoding="utf-8")
        build = subprocess.run(
            [java / "javac", "-encoding", "UTF-8", "Main.java"], cwd=tmp, capture_output=True, text=True
        )
        if build.returncode:
            return f"does not compile: {build.stderr.splitlines()[0]}"
        for _ in range(2):
            try:
                run = subprocess.run(
                    [java / "java", "-Dstdout.encoding=UTF-8", "-cp", ".", "Main"],
                    cwd=tmp, capture_output=True, encoding="utf-8", timeout=25, stdin=subprocess.DEVNULL,
                )
            except subprocess.TimeoutExpired:
                return "still running after 25 s"
            expected = lines(shown)
            if run.returncode:
                crash = next((i for i, x in enumerate(expected) if x.startswith("Exception in thread")), None)
                if not may_crash or crash is None or lines(run.stderr)[0] != expected[crash]:
                    return f"exits {run.returncode}"
                expected = expected[:crash]  # the frames name Main.java here, so only the first line is compared
            if lines(run.stdout) != (expected or [""]):
                return "prints something other than the output shown"
    return None


def shown_output(text: str, fences: list[re.Match[str]], i: int) -> str | None:
    """The next fence, when it is an output block in the same section."""
    if i + 1 == len(fences):
        return None
    between = text[fences[i].end() : fences[i + 1].start()]
    if fences[i + 1].group(1).strip() not in ("", "text") or re.search(r"^#+ |</?details", between, re.M):
        return None
    return fences[i + 1].group(2)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lessons", nargs="*", type=Path)
    ap.add_argument("--mark", action="store_true", help="add `run` to each program that passes")
    args = ap.parse_args()

    java, proved, failed = jdk_bin(), 0, 0
    for path in args.lessons or sorted(BOOK.glob("[0-9]*/U*.md")):
        text = path.read_text(encoding="utf-8")
        fences = list(FENCE.finditer(text))
        marks: list[int] = []
        programs = [i for i, f in enumerate(fences) if f.group(1).split()[:1] == ["java"]]
        faded = {i for i in programs if "TODO" in fences[i].group(2)}
        completed = {i: next((j for j in programs if j > i), None) for i in faded}
        for i, fence in enumerate(fences):
            info = fence.group(1).split()
            marked = info[:1] == ["java"] and "run" in info
            candidate = args.mark and info == ["java"] and MAIN_METHOD.search(fence.group(2))
            if not marked and not candidate:
                continue
            shown = shown_output(text, fences, i)
            if i in faded:
                j = completed[i]
                full = (None, None) if j is None else (fences[j].group(2), shown_output(text, fences, j))
                why = faded_failure(fence.group(2), shown, *full, java)
            else:
                why = failure(fence.group(2), shown, java, may_crash=i in completed.values())
            if why is None:
                proved += 1
                if candidate:
                    marks.append(fence.start() + len("```java"))
            else:
                failed += marked
                line = text.count("\n", 0, fence.start()) + 1
                print(f"{'✗' if marked else '·'} {path.name}:{line} {why}")
        for at in reversed(marks):
            text = f"{text[:at]} run{text[at:]}"
        if marks:
            path.write_text(text, encoding="utf-8")
    print(f"{proved} proved, {failed} failed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
