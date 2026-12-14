#!/usr/bin/env python3
"""Audit K-22 (run 304): independent check of the scout's manifest of the saved copy
of github.com/openai/math at commit 0a7d702ba7.

Reads the saved files as bytes only (nothing in them is executed or parsed as code).
For every row of MANIFEST-K22-scout.sha256: recompute sha256, the git blob sha1
(sha1 of b"blob <size>\\0" + content) and the size, and compare. Also count the files
on disk under lean/OAI/Hierarchy/ and list files on disk that have no manifest row.

Usage: python3 -I audit_K-22_manifest.py <folder of the saved copy>
Memory: one file in memory at a time (largest file below 2 MB).
"""
import hashlib
import os
import sys


def main(root):
    man = os.path.join(root, "MANIFEST-K22-scout.sha256")
    rows = []
    with open(man, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("#") or not line.strip():
                continue
            parts = line.rstrip("\n").split("  ")
            if len(parts) != 4:
                print("BAD ROW", repr(line[:120]))
                continue
            rows.append(parts)
    print("manifest rows:", len(rows))
    paths = [r[3] for r in rows]
    dup = len(paths) - len(set(paths))
    print("duplicate paths in manifest:", dup)
    bad = 0
    missing = 0
    for sha, blob, size, path in rows:
        fp = os.path.join(root, path)
        if not os.path.isfile(fp):
            missing += 1
            print("MISSING", path)
            continue
        with open(fp, "rb") as fh:
            data = fh.read()
        s = hashlib.sha256(data).hexdigest()
        b = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        if s != sha or b != blob or int(size) != len(data):
            bad += 1
            print("MISMATCH", path, s == sha, b == blob, int(size) == len(data))
    print("rows checked:", len(rows), "mismatches:", bad, "missing:", missing)
    on_disk = []
    for dp, dn, fn in os.walk(root):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), root)
            on_disk.append(rel)
    on_disk_set = set(on_disk)
    extra = sorted(on_disk_set - set(paths) - {"MANIFEST-K22-scout.sha256"})
    print("files on disk:", len(on_disk), "without a manifest row:", len(extra))
    for e in extra[:20]:
        print("  EXTRA", e)
    hier = [p for p in on_disk if p.startswith("lean/OAI/Hierarchy/")]
    print("files on disk under lean/OAI/Hierarchy/:", len(hier))
    hier_lean = [p for p in hier if p.endswith(".lean")]
    print("  of which .lean:", len(hier_lean))
    sub = sorted({os.path.dirname(p) for p in hier})
    print("  directories:", len(sub))
    nlines = 0
    nbytes = 0
    for p in hier:
        with open(os.path.join(root, p), "rb") as fh:
            data = fh.read()
        nlines += data.count(b"\n")
        nbytes += len(data)
    print("  newline count:", nlines, "bytes:", nbytes)


if __name__ == "__main__":
    main(sys.argv[1])
