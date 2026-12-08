"""Audit of Z-04 (first audit): independent resolution of identifiers.

Written by the auditor without reusing checks/Z-04_identifier_check.py.
1. Extract every arXiv identifier and DOI cited in the Z-04 note, the hand-in and the
   entries B-020 to B-022 (regular expressions, not a hand-made list).
2. Resolve arXiv ids through the arXiv Atom API, DOIs through doi.org content negotiation
   (CSL JSON), which serves Crossref and DataCite alike.
3. Print title, first author family name, year; and report identifiers that the scout's
   script did not cover.
4. Resolve the two identifiers found by the audit: the DataCite DOI of the
   OpenAI preprint (recorded in notes/a/A-08-novelty-search.md) and the Liston deposit.

Run: python3 -I checks/audit_Z-04_identifiers.py   (network needed)
Log: checks/audit_Z-04_identifiers.log
"""
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
FILES = [
    "notes/z/Z-04-affine-exception.md",
    "ledger/2026-12-07-Z-04-scout-1.md",
    "catalogue/entries/B-020-csp-proof-systems-gap-theorem.md",
    "catalogue/entries/B-021-temporal-csp-fpc.md",
    "catalogue/entries/B-022-cpt-hyperplanes-support.md",
]
UA = {"User-Agent": "research-client"}
EXTRA_DOIS = ["10.83295/w6f2-js7n", "10.5281/zenodo.24048227"]


def get(url, accept=None):
    h = dict(UA)
    if accept:
        h["Accept"] = accept
    req = urllib.request.Request(url, headers=h)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def collect():
    arx, dois = set(), set()
    for f in FILES:
        t = (ROOT / f).read_text()
        for m in re.finditer(r"(?<![\d.])(\d{4}\.\d{4,5})(v\d+)?", t):
            arx.add(m.group(1))
        for m in re.finditer(r"10\.\d{4,5}/[^\s|,;)`]+", t):
            dois.add(m.group(0).rstrip(".:"))
    return sorted(arx), sorted(dois)


def scout_lists():
    t = (ROOT / "checks/Z-04_identifier_check.py").read_text()
    return set(re.findall(r'"(\d{4}\.\d{4,5})"', t)), set(re.findall(r'"(10\.[^"]+)"', t))


def arxiv(ids):
    xml = get("https://export.arxiv.org/api/query?max_results=100&id_list=" + ",".join(ids))
    out = {}
    for e in xml.split("<entry>")[1:]:
        i = re.search(r"<id>http://arxiv.org/abs/([^<]+)</id>", e).group(1)
        ti = " ".join(re.search(r"<title>(.*?)</title>", e, re.S).group(1).split())
        au = re.search(r"<name>(.*?)</name>", e).group(1)
        yr = re.search(r"<published>(\d{4})", e).group(1)
        out[re.sub(r"v\d+$", "", i)] = (i, ti, au, yr)
    return out


def doi(d):
    try:
        m = json.loads(get("https://doi.org/" + d, "application/vnd.citationstyles.csl+json"))
    except Exception as ex:  # noqa: BLE001
        return ("UNRESOLVED", str(ex)[:80], "", "")
    au = (m.get("author") or [{}])[0]
    fam = au.get("family") or au.get("literal") or ""
    yr = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    ti = m.get("title")
    if isinstance(ti, list):
        ti = ti[0] if ti else ""
    return ("ok", ti, fam, yr)


def main():
    arx, dois = collect()
    s_arx, s_doi = scout_lists()
    print("arXiv ids cited:", len(arx), " DOIs cited:", len(dois))
    print("cited but not in the scout's script (arXiv):", sorted(set(arx) - s_arx))
    print("cited but not in the scout's script (DOI):", sorted(set(dois) - s_doi))
    print("in the scout's script but not cited in the five files (arXiv):", sorted(s_arx - set(arx)))
    res = arxiv(arx)
    for i in arx:
        r = res.get(i)
        print("arXiv", i, "|", " | ".join(r[1:]) if r else "NOT RETURNED")
    for d in dois + EXTRA_DOIS:
        st, ti, fam, yr = doi(d)
        print("doi", d, "|", st, "|", ti, "|", fam, "|", yr)


if __name__ == "__main__":
    sys.exit(main())
