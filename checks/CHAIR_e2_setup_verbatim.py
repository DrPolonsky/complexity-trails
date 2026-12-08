#!/usr/bin/env python3
"""Checks of the setup of expedition 2 (EXPEDITION-2.md, section 2). Written by the chair.

The kit is read at the tag `expedition-1-final`, where the owner placed it. The copies
are read in the working tree, or at a git revision given by --rev.

 1. e2/CHARTER.md, e2/TRAILS.md, e2/STATE.md and e2/BOARD.md each hold their section of
    the kit as one contiguous block, line for line. The only change allowed in a copied
    line is the heading level: '### ' in the kit is '## ' in the copy. Every line of a
    copy outside its block is printed: those lines are the chair's.
 2. prompts/chair_opening.md is the block of Appendix A, and nothing else.
 3. ops/PROTOCOL.md holds the rules of Appendix B and the gates table of section 7,
    each as a contiguous block.
 4. README.md holds the paragraph at the end of section 3.
 5. catalogue/TEMPLATE.md holds the wording of the two added tests and of the added
    field, as section 3 gives it (white space and the final full stop aside).
 6. The root CHARTER.md, STATE.md and BOARD.md are byte for byte those of the tag.
 7. No model name occurs in the e2 files (rule 10 of CLAUDE.md).

After setup the board changes row by row, so check 1 fails for e2/BOARD.md in the
working tree once work starts. To recheck the copy, give the setup commit:

    python3 checks/CHAIR_e2_setup_verbatim.py --rev <commit>

Exit status 0 if every check passes.
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TAG = "expedition-1-final"


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, check=True).stdout


def read(path, rev):
    if rev is None:
        return (ROOT / path).read_text(encoding="utf-8")
    return git("show", f"{rev}:{path}").decode("utf-8")


def promote(line):
    return "## " + line[4:] if line.startswith("### ") else line


def find_block(hay, needle):
    """Index of the first place where the list needle occurs in the list hay, or -1."""
    n = len(needle)
    for i in range(len(hay) - n + 1):
        if hay[i:i + n] == needle:
            return i
    return -1


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rev", default=None, help="git revision of the copies (default: working tree)")
    args = ap.parse_args()
    rev = args.rev

    kit = git("show", f"{TAG}:EXPEDITION-2.md").decode("utf-8").split("\n")
    kit_lines = lambda a, b: kit[a - 1:b]  # 1-based, inclusive

    results = []

    def record(name, ok, detail=""):
        results.append(ok)
        print(("PASS  " if ok else "FAIL  ") + name + (("  [" + detail + "]") if detail else ""))

    print(f"kit: EXPEDITION-2.md at tag {TAG} ({len(kit) - 1} lines)")
    print("copies: " + ("working tree" if rev is None else f"revision {rev}"))
    print()

    # 1. The control files.
    control = [
        ("e2/CHARTER.md", 160, 276, "section 3 without its last part, 'Paragraph for README.md'"),
        ("e2/TRAILS.md", 292, 425, "section 4"),
        ("e2/STATE.md", 433, 814, "section 5"),
        ("e2/BOARD.md", 823, 965, "section 6 from 'Teams:' to the end of 6.3"),
    ]
    for path, a, b, what in control:
        copy = read(path, rev).split("\n")
        want = [promote(l) for l in kit_lines(a, b)]
        i = find_block(copy, want)
        record(f"1. {path} holds kit lines {a} to {b} ({what})", i >= 0,
               f"{len(want)} lines at line {i + 1} of the copy" if i >= 0 else "block not found")
        if i >= 0:
            extra = copy[:i] + copy[i + len(want):]
            print(f"      lines of {path} outside the block (the chair's):")
            for l in extra:
                if l.strip():
                    print("      | " + l)
        else:
            # Say where the copy first departs from the kit.
            first = want[0]
            j = copy.index(first) if first in copy else -1
            if j >= 0:
                for k, w in enumerate(want):
                    if j + k >= len(copy) or copy[j + k] != w:
                        print(f"      first difference at kit line {a + k}:")
                        print("      kit : " + w)
                        print("      copy: " + (copy[j + k] if j + k < len(copy) else "<end of file>"))
                        break
    print()

    # 2. The chair opening.
    assert kit[986 - 1] == "```" and kit[1063 - 1] == "```", "Appendix A fences moved"
    want = "\n".join(kit_lines(987, 1062)).strip("\n")
    got = read("prompts/chair_opening.md", rev).strip("\n")
    record("2. prompts/chair_opening.md is the block of Appendix A (kit lines 987 to 1062)", got == want)

    # 3. The protocol.
    proto = read("ops/PROTOCOL.md", rev).split("\n")
    i = find_block(proto, kit_lines(1071, 1090))
    record("3a. ops/PROTOCOL.md holds the five rules of Appendix B (kit lines 1071 to 1090)", i >= 0,
           f"at line {i + 1}" if i >= 0 else "block not found")
    i = find_block(proto, kit_lines(971, 975))
    record("3b. ops/PROTOCOL.md holds the gates table of section 7 (kit lines 971 to 975)", i >= 0,
           f"at line {i + 1}" if i >= 0 else "block not found")
    i = find_block(proto, kit_lines(977, 978))
    record("3c. ops/PROTOCOL.md holds the sentence after the gates table (kit lines 977 to 978)", i >= 0,
           f"at line {i + 1}" if i >= 0 else "block not found")

    # 4. The README paragraph.
    para = [l[2:] if l.startswith("> ") else l for l in kit_lines(280, 286)]
    i = find_block(read("README.md", rev).split("\n"), para)
    record("4. README.md holds the paragraph at the end of section 3 (kit lines 280 to 286)", i >= 0,
           f"at line {i + 1}" if i >= 0 else "block not found")

    # 5. The catalogue template.
    template = squash(read("catalogue/TEMPLATE.md", rev))
    items = [
        ("Locality test", 214, 217, "5. **Locality test.** "),
        ("Composition test", 218, 220, "6. **Composition test.** "),
        ("Analysis counterpart", 224, 226, "- **Analysis counterpart.** "),
    ]
    for name, a, b, label in items:
        text = squash(" ".join(l.strip() for l in kit_lines(a, b)))
        assert text.startswith(label), (name, text[:40])
        body = text[len(label):]
        if body.endswith("."):
            body = body[:-1]
        cell = f"| {name} | {body} |"
        record(f"5. catalogue/TEMPLATE.md has the row '{name}' with the kit's wording (kit lines {a} to {b})",
               cell in template)
    order = [template.find("| " + n + " |") for n in
             ("Cost-sensitivity test", "Locality test", "Composition test", "Analysis counterpart", "Reach")]
    record("5. the three rows follow 'Cost-sensitivity test' in order, before 'Reach'",
           all(x >= 0 for x in order) and order == sorted(order))
    print()

    # 6. The frozen files.
    for path in ("CHARTER.md", "STATE.md", "BOARD.md"):
        old = git("show", f"{TAG}:{path}")
        new = (ROOT / path).read_bytes() if rev is None else git("show", f"{rev}:{path}")
        record(f"6. root {path} is byte for byte that of the tag", old == new, f"{len(new)} bytes")
    print()

    # 7. Model names.
    names = re.compile(r"\b(Opus|Sonnet|Haiku|Fable|Mythos|GPT|Gemini|ChatGPT|Llama|Mistral)\b")
    for path, *_ in control:
        hits = [(n + 1, l) for n, l in enumerate(read(path, rev).split("\n")) if names.search(l)]
        record(f"7. no model name in {path}", not hits, "; ".join(f"line {n}" for n, _ in hits))

    print()
    print(f"{sum(results)} of {len(results)} checks pass")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
