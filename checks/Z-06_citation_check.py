"""Z-06: resolve every identifier cited in notes/z/Z-06-unrestricted-bridges.md.

For each DOI: query Crossref, print title, first author, year, container.
For each arXiv identifier: query the arXiv API, print title, first author, year.
The expected (title fragment, first author, year) are those of the citation in the note.
A row is OK only if all three match. Run: python3 -I checks/Z-06_citation_check.py
"""
import json
import re
import sys
import urllib.request
import urllib.parse

UA = {"User-Agent": "citation-check/1.0 (scripted; no contact)"}

DOIS = [
    # (doi, expected title fragment, expected first-author family name, expected year)
    ("10.1145/3519935.3519976", "circuit lower bounds for explicit functions", "Li", 2022),
        ("10.1016/S0019-9958(82)90382-5", "Circuit-size lower bounds", "Kannan", 1982),
    ("10.1145/800141.804678", "nonuniform and uniform", "Karp", 1980),
    ("10.1016/S0022-0000(02)00024-7", "easy witness", "Impagliazzo", 2002),
    ("10.1145/2559903", "ACC", "Williams", 2014),
    ("10.1007/s00037-008-0248-y", "Time-space tradeoffs for counting", "Williams", 2008),
    ("10.1007/s00037-015-0104-9", "alternation trading proofs", "Buss", 2015),
    ("10.1145/375827.375835", "Short proofs are narrow", "Ben-Sasson", 2001),
    ("10.1145/7531.8928", "Hard examples for resolution", "Urquhart", 1987),
    ("10.1073/pnas.2108492118", "overlap gap property", "Gamarnik", 2021),
    ("10.1145/3564246.3585144", "Unprovability of strong complexity lower bounds", "Li", 2023),
    # Run 2: the six DOIs that run 1 only found by query, now matched; and Find et al.
    ("10.1109/FOCS52979.2021.00079", "Amortized Circuit Complexity", "Robere", 2022),
    ("10.1109/FOCS52979.2021.00038", "Random k-SAT for Low Degree Polynomials", "Bresler", 2022),
    ("10.1145/3188745.3188910", "easy witness lemma for NP and NQP", "Murray", 2018),
    ("10.1137/18M1195887", "New Easy Witness Lemma", "Murray", 2020),
    ("10.23638/LMCS-13(1:4)2017", "circuit upper bounds in Cook's theory PV", "Kraj", 2017),
    ("10.1016/j.jcss.2018.04.005", "limits of gate elimination", "Golovnev", 2018),
    ("10.1109/FOCS.2016.19", "Better-Than-3n Lower Bound", "Find", 2016),
]

ARXIV = [
    ("2109.14409", "Overlap Gap Property", "Gamarnik", 2021),
    ("2106.02129", "Random $k$-SAT for Low Degree Polynomials", "Bresler", 2021),
    ("2004.12063", "Hardness of Random Optimization Problems for Boolean Circuits", "Gamarnik", 2020),
    ("1605.00263", "Unprovability of circuit upper bounds", "Krajicek", 2016),
    ("2305.15235", "Unprovability of Strong Complexity Lower Bounds", "Li", 2023),
    ("1001.0746", "Alternation-Trading Proofs", "Williams", 2010),
    ("2404.17775", "Limits of Sequential Local Algorithms on the Random", "Yung", 2024),
]

# Crossref bibliographic queries for items whose DOI is not known in advance.
QUERIES = [
    ("Robere Zuiddam Amortized circuit complexity formal complexity measures catalytic algorithms", "Robere"),
    ("Bresler Huang algorithmic phase transition random k-SAT low degree polynomials", "Bresler"),
    ("Murray Williams circuit lower bounds nondeterministic quasi-polytime easy witness lemma", "Murray"),
    ("Krajicek Oliveira unprovability of circuit upper bounds in Cook's theory PV", "Kraj"),
    ("Find Golovnev Hirsch Kulikov better-than-3n lower bound circuit complexity explicit function", "Find"),
    ("Golovnev Hirsch Knop Kulikov on the limits of gate elimination journal of computer and system sciences", "Golovnev"),
    ("Karp Lipton Turing machines that take advice", "Karp"),
]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def norm(t):
    t = re.sub(r"<[^>]+>", "", t)
    t = t.replace("\u2010", "-").replace("\u2013", "-").replace("\u2014", "-")
    return re.sub(r"\s+", " ", t).strip()


def datacite_doi(doi):
    m = json.loads(get("https://api.datacite.org/dois/" + urllib.parse.quote(doi)))["data"]["attributes"]
    return (m["titles"][0]["title"], m["creators"][0].get("familyName", m["creators"][0].get("name", "")),
            m.get("publicationYear"), m.get("publisher", ""))


DATACITE = [
    ("10.4230/LIPIcs.MFCS.2016.46", "limits of gate elimination", "Golovnev", 2016),
    # Run 2: the journal version of Karp-Lipton at e-periodica (registered at DataCite or Crossref)
    ("10.5169/seals-52237", "Turing machines that take advice", "Karp", 1982),
]


def crossref_doi(doi):
    m = json.loads(get("https://api.crossref.org/works/" + urllib.parse.quote(doi)))["message"]
    title = norm(" ".join(m.get("title", [])))
    auth = m.get("author", [{}])
    first = auth[0].get("family", "") if auth else ""
    year = None
    for k in ("published-print", "published-online", "issued", "created"):
        if k in m and m[k].get("date-parts") and m[k]["date-parts"][0][0]:
            year = m[k]["date-parts"][0][0]
            break
    cont = " ".join(m.get("container-title", []))
    return title, first, year, cont


def arxiv(aid):
    x = get("https://export.arxiv.org/api/query?id_list=" + aid)
    entry = x.split("<entry>", 1)[1]
    title = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", entry, re.S).group(1))
    first = re.search(r"<name>(.*?)</name>", entry).group(1)
    year = int(re.search(r"<published>(\d{4})", entry).group(1))
    return title, first, year


def main():
    ok_all = True
    print("== DOIs (Crossref) ==")
    import time
    for doi, tfrag, auth, yr in DOIS:
        time.sleep(1)
        try:
            t, a, y, c = crossref_doi(doi)
            ok = (tfrag.lower() in t.lower()) and (auth.lower() in a.lower()) and (y == yr)
        except Exception as e:  # noqa: BLE001
            t, a, y, c, ok = f"ERROR {e}", "", None, "", False
        ok_all &= ok
        print(f"{'OK ' if ok else 'BAD'} {doi} | {t} | {a} | {y} | {c}")
    print("== DOIs (DataCite) ==")
    for doi, tfrag, auth, yr in DATACITE:
        try:
            try:
                t, a, y, c = datacite_doi(doi)
            except Exception:  # noqa: BLE001
                t, a, y, c = crossref_doi(doi)
                c = "Crossref: " + c
            ok = (tfrag.lower() in t.lower()) and (auth.lower() in a.lower()) and (int(y) == yr)
        except Exception as e:  # noqa: BLE001
            t, a, y, c, ok = f"ERROR {e}", "", None, "", False
        ok_all &= ok
        print(f"{'OK ' if ok else 'BAD'} {doi} | {t} | {a} | {y} | {c}")
    print("== arXiv ==")
    for aid, tfrag, auth, yr in ARXIV:
        try:
            t, a, y = arxiv(aid)
            ok = (tfrag.lower() in t.lower()) and (auth.lower() in a.lower()) and (y == yr)
        except Exception as e:  # noqa: BLE001
            t, a, y, ok = f"ERROR {e}", "", None, False
        ok_all &= ok
        print(f"{'OK ' if ok else 'BAD'} arXiv:{aid} | {t} | {a} | {y}")
    print("== Crossref bibliographic queries (top 3; for finding DOIs, not for matching) ==")
    import time
    for q, auth in QUERIES:
        time.sleep(4)
        try:
            items = json.loads(get("https://api.crossref.org/works?rows=3&query.bibliographic="
                                   + urllib.parse.quote(q)))["message"]["items"]
            for it in items:
                t = " ".join(it.get("title", []))
                a = (it.get("author") or [{}])[0].get("family", "")
                y = (it.get("issued", {}).get("date-parts") or [[None]])[0][0]
                c = " ".join(it.get("container-title", []))
                print(f"  [{q[:40]}] {it.get('DOI')} | {t} | {a} | {y} | {c}")
        except Exception as e:  # noqa: BLE001
            print(f"  [{q[:40]}] ERROR {e}")
    print("ALL DOI/arXiv OK" if ok_all else "SOME ROWS BAD: see above")


if __name__ == "__main__":
    sys.exit(main())
