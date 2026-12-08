"""Second audit of A-11: wording checks.

1. The three passages that the A-13 audit allows for A-11 (its item 5: for §3, §8 and
   question 9) are compared, whitespace-normalised, with the text of A-11.
2. Every sentence of A-11 that names the September 2026 preprints or their DOIs is listed,
   with whether it lies inside an allowed passage.
3. Rule 6 and rule 10 scans over the whole of A-11.
Run: python3 -I checks/audit2_A-11_wording.py > checks/audit2_A-11_wording.log
"""
import re

W = "/Users/andrewpolonsky/ai/CT/complexity-trails/.wt/a/"
a11 = open(W + "notes/a/A-11-hypercube-theorem.md", encoding="utf-8").read()
aud = open(W + "ledger/2026-12-07-A-13-auditor-1.md", encoding="utf-8").read()


def norm(s):
    s = re.sub(r"^\s*>\s?", "", s, flags=re.M)
    return re.sub(r"\s+", " ", s).strip()


item5 = aud[aud.index("### Item 5."):aud.index("**The text already in A-11.**")]
heads = ["**A-11 §3,", "**A-11 §8,", "**A-11 §11, question 9"]
allowed = []
for k, h in enumerate(heads):
    i = item5.index(h)
    j = item5.index(heads[k + 1]) if k + 1 < len(heads) else len(item5)
    block = item5[i:j]
    quote = "\n".join(l for l in block.split("\n") if l.lstrip().startswith(">"))
    allowed.append(norm(quote))
n11 = norm(a11.replace('"Do you know', 'Do you know').replace('first?"', 'first?'))
for h, q in zip(heads, allowed):
    print(h, "allowed passage found verbatim in A-11:", q in n11, f"({len(q)} chars)")

# sentences naming the preprints
flat = re.sub(r"\s+", " ", a11)
sents = re.split(r"(?<=[.?!])\s+", flat)
keys = ["10.83295", "September 2026", "preprint"]
print("\nSentences of A-11 naming the preprints:")
for s in sents:
    if any(k in s for k in keys):
        inside = any(norm(s).strip('> "') in q for q in allowed)
        print(("  [allowed] " if inside else "  [OTHER]   ") + s[:230])

# rule 6 and rule 10
print("\nRule 6 scan (whole words):")
for w in ["new", "novel", "first time", "not in the literature", "unknown", "original",
          "breakthrough", "for the first", "has not been", "no one", "nobody"]:
    hits = [m.start() for m in re.finditer(r"\b" + re.escape(w) + r"\b", a11, flags=re.I)]
    for h in hits:
        ln = a11.count("\n", 0, h) + 1
        print(f"  '{w}' line {ln}: {a11.splitlines()[ln - 1][:150]}")
print("Rule 10 scan (model names):")
for w in ["GPT", "Claude", "Gemini", "Llama", "Opus", "Sonnet", "Haiku", "ChatGPT", "o3",
          "o1", "Anthropic", "DeepSeek", "Grok", "OpenAI"]:
    for m in re.finditer(r"\b" + re.escape(w) + r"\b", a11):
        ln = a11.count("\n", 0, m.start()) + 1
        print(f"  '{w}' line {ln}: {a11.splitlines()[ln - 1][:150]}")
