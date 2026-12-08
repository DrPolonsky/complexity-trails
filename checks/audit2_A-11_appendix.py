"""Second audit of A-11: is Appendix A a verbatim copy of A-07 §4?

Takes the lines of A-11 after the line "**The text of A-07 §4.**" and matches them, in
order, against A-07 §4 (from "## 4. The program" to "## 5. Bounds"). Reports each maximal
run of consecutive A-07 lines reproduced, every appendix line not found in order, and
which parts of A-07 §4 are not copied. Also checks the code block line for line.
Run: python3 -I checks/audit2_A-11_appendix.py > checks/audit2_A-11_appendix.log
"""
import hashlib

R = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/a/notes/a/"
a07 = open(R + "A-07-choiceless-program.md", encoding="utf-8").read()
a11 = open(R + "A-11-hypercube-theorem.md", encoding="utf-8").read()
print("md5 A-07:", hashlib.md5(a07.encode()).hexdigest())
print("md5 A-11:", hashlib.md5(a11.encode()).hexdigest())

L7 = a07.split("\n")
s = next(i for i, l in enumerate(L7) if l.startswith("## 4. The program"))
e = next(i for i, l in enumerate(L7) if l.startswith("## 5. Bounds"))
sec = L7[s + 1:e]
L11 = a11.split("\n")
k = next(i for i, l in enumerate(L11) if l.strip() == "**The text of A-07 §4.**")
app = L11[k + 1:]

# greedy in-order matching of non-empty appendix lines to section lines
pos = 0
runs, missing = [], []
cur = None
for j, line in enumerate(app):
    if line.strip() == "":
        continue
    try:
        i = sec.index(line, pos)
    except ValueError:
        missing.append((k + 2 + j, line))
        cur = None
        continue
    if cur is not None and i == cur[1] + 1:
        cur[1] = i
    else:
        cur = [i, i]
        runs.append(cur)
    # skip blank lines in the section
    pos = i + 1
print("appendix lines after the marker:", len(app), " non-empty:", sum(1 for l in app if l.strip()))
print("appendix lines not found in order in A-07 §4:", len(missing))
for ln, l in missing:
    print("  A-11 line", ln, ":", l[:110])
# merge runs that are separated only by blank lines in the section
merged = []
for r in runs:
    if merged and all(sec[t].strip() == "" for t in range(merged[-1][1] + 1, r[0])):
        merged[-1][1] = r[1]
    else:
        merged.append(list(r))
print("copied runs of A-07 §4 (line numbers in A-07):")
for a, b in merged:
    print(f"  A-07 l. {s + 2 + a}-{s + 2 + b}: starts '{sec[a][:60]}' ends '{sec[b][:60]}'")
copied = set()
for a, b in merged:
    copied.update(range(a, b + 1))
skipped = [(s + 2 + i, sec[i]) for i in range(len(sec)) if i not in copied and sec[i].strip()]
print("non-empty A-07 §4 lines not copied:", len(skipped))
first, last = skipped[:1], skipped[-1:]
# print the skipped stretches compactly
stretch = []
for ln, l in skipped:
    if stretch and ln == stretch[-1][1] + 1 or (stretch and all(
            L7[t - 1].strip() == "" for t in range(stretch[-1][1] + 1, ln))):
        stretch[-1][1] = ln
    else:
        stretch.append([ln, ln])
for a, b in stretch:
    print(f"  not copied: A-07 l. {a}-{b}: '{L7[a - 1][:70]}'")

# the code block, line for line
def code(lines):
    i = lines.index("```")
    j = lines.index("```", i + 1)
    return lines[i + 1:j]
c7, c11 = code(sec), code(app)
print("code block: A-07", len(c7), "lines; Appendix", len(c11), "lines; identical:", c7 == c11)
