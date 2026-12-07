"""Audit Z-06: independent resolution of every identifier in notes/z/Z-06-unrestricted-bridges.md
and in catalogue entries B-030 to B-036, by a route different from the scout's script.

Route: DOIs by content negotiation at doi.org (CSL-JSON; registration agency independent),
arXiv by the arXiv export API, ECCC report numbers by the first page of the local PDF
(ECCC itself was not contacted), the MIT handle by the Handle.net REST API.
Includes the DOIs the scout found by Crossref query and did not match (Murray-Williams STOC
and SICOMP, Bresler-Huang FOCS, Robere-Zuiddam FOCS, Krajicek-Oliveira LMCS, Golovnev et al.
JCSS) and the DOI of the Karp-Lipton journal version found in this audit.
Run: python3 -I checks/audit_Z-06_identifiers.py   (needs network for DOIs and arXiv)
"""
import json
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "citation-audit/1.0 (scripted; no contact)",
      "Accept": "application/vnd.citationstyles.csl+json"}
PDF = "/Users/andrewpolonsky/ai/CT/complexity-trails/sources/pdf/"

# (doi, title fragment, first-author family name, year as cited in the note)
DOIS = [
    ("10.1145/3519935.3519976", "circuit lower bounds for explicit functions", "Li", 2022),
    ("10.4230/LIPIcs.MFCS.2016.46", "limits of gate elimination", "Golovnev", 2016),
    ("10.1016/j.jcss.2018.04.005", "limits of gate elimination", "Golovnev", 2018),
    ("10.1145/800141.804678", "nonuniform and uniform", "Karp", 1980),
    ("10.5169/seals-52237", "take advice", "Karp", 1982),
    ("10.1016/S0019-9958(82)90382-5", "circuit-size lower bounds", "Kannan", 1982),
    ("10.1016/S0022-0000(02)00024-7", "easy witness", "Impagliazzo", 2002),
    ("10.1145/2559903", "ACC", "Williams", 2014),
    ("10.1145/3188745.3188910", "quasi-polytime", "Murray", 2018),
    ("10.1137/18M1195887", "quasi-polytime", "Murray", 2020),
    ("10.1007/s00037-008-0248-y", "counting NP solutions", "Williams", 2008),
    ("10.1007/s00037-015-0104-9", "alternation trading", "Buss", 2015),
    ("10.1145/375827.375835", "short proofs are narrow", "Ben-Sasson", 2001),
    ("10.1145/7531.8928", "hard examples for resolution", "Urquhart", 1987),
    ("10.1109/FOCS52979.2021.00038", "random k-SAT", "Bresler", 2021),
    ("10.1073/pnas.2108492118", "overlap gap property", "Gamarnik", 2021),
    ("10.23638/LMCS-13(1:4)2017", "circuit upper bounds", "Kraj", 2017),
    ("10.1145/3564246.3585144", "strong complexity lower bounds", "Li", 2023),
    ("10.1109/FOCS52979.2021.00079", "amortized circuit complexity", "Robere", 2021),
]
ARXIV = [
    ("2109.14409", "overlap gap property", "Gamarnik", 2021),
    ("2106.02129", "low degree polynomials", "Bresler", 2021),
    ("2004.12063", "hardness of random optimization", "Gamarnik", 2020),
    ("1605.00263", "circuit upper bounds", "Kraj", 2016),
    ("2305.15235", "strong complexity lower bounds", "Li", 2023),
    ("1001.0746", "alternation-trading proofs", "Williams", 2010),
    ("2404.17775", "xorsat problem", "Yung", 2024),
]
# (local file, report string expected on page 1, title fragment expected on page 1)
ECCC = [
    ("Li-Yang-2021-3.1n-circuit-lower-bounds-affine-dispersers-ECCC-TR21-023.pdf", "Report No. 23 (2021)", "LowerBounds"),
    ("Murray-Williams-2018-NQP-easy-witness-lemma-ECCC-TR17-188.pdf", "Report No. 188 (2017)", "Quasi-Polytime"),
    ("Williams-2007-time-space-tradeoffs-counting-NP-modulo-integers-ECCC-TR07-036.pdf", "Report No. 36 (2007)", "Counting NP Solutions"),
    ("Robere-Zuiddam-2021-amortized-circuit-complexity-formal-measures-ECCC-TR21-035.pdf", "Report No. 35 (2021)", "Amortized"),
]


def get(url, headers=UA):
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.read().decode("utf-8", "replace")


def norm(s):
    s = re.sub(r"<[^>]+>", "", s or "")
    s = s.replace("‐", "-").replace("–", "-").replace("—", "-").replace("−", "-")
    return re.sub(r"\s+", " ", s).strip().lower()


def year_of(m):
    for k in ("issued", "published-print", "published-online", "published"):
        dp = (m.get(k) or {}).get("date-parts")
        if dp and dp[0] and dp[0][0]:
            return int(dp[0][0])
    return None


def first_family(m):
    a = (m.get("author") or [{}])[0]
    return a.get("family") or a.get("literal") or ""


ok_all = True
print("== DOIs by content negotiation at doi.org ==")
for doi, frag, auth, yr in DOIS:
    time.sleep(1)
    try:
        m = json.loads(get("https://doi.org/" + urllib.parse.quote(doi, safe="/():;")))
        t, a, y = m.get("title", ""), first_family(m), year_of(m)
        tt = t if isinstance(t, str) else " ".join(t)
        okt, oka, oky = frag.lower() in norm(tt), auth.lower() in norm(a), (y == yr)
        flag = "OK " if (okt and oka and oky) else ("YR?" if (okt and oka) else "BAD")
        if flag == "BAD":
            ok_all = False
        print(f"{flag} {doi} | {tt} | {a} | {y} (cited {yr}) | {m.get('container-title','')}")
    except Exception as e:  # noqa: BLE001
        ok_all = False
        print(f"ERR {doi} | {e}")

print("== arXiv export API ==")
for aid, frag, auth, yr in ARXIV:
    time.sleep(3)
    try:
        x = get("https://export.arxiv.org/api/query?id_list=" + aid, {"User-Agent": UA["User-Agent"]})
        e = x.split("<entry>", 1)[1]
        t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        a = re.search(r"<name>(.*?)</name>", e).group(1)
        y = int(re.search(r"<published>(\d{4})", e).group(1))
        ok = frag.lower() in norm(t) and auth.lower() in norm(a) and y == yr
        ok_all &= ok
        print(f"{'OK ' if ok else 'BAD'} arXiv:{aid} | {t} | {a} | {y}")
    except Exception as ex:  # noqa: BLE001
        ok_all = False
        print(f"ERR arXiv:{aid} | {ex}")

print("== ECCC report numbers, from page 1 of the local copies (gs txtwrite) ==")
for f, rep, frag in ECCC:
    try:
        txt = subprocess.run(["gs", "-q", "-dNOPAUSE", "-dBATCH", "-dSAFER", "-sDEVICE=txtwrite",
                              "-dFirstPage=1", "-dLastPage=1", "-o", "-", PDF + f],
                             capture_output=True, text=True, timeout=60).stdout
        flat = re.sub(r"\s+", " ", txt)
        ok = rep in flat and frag.replace(" ", "").lower() in flat.replace(" ", "").lower()
        ok_all &= ok
        print(f"{'OK ' if ok else 'BAD'} {f} | '{rep}' found: {rep in flat}")
    except Exception as ex:  # noqa: BLE001
        ok_all = False
        print(f"ERR {f} | {ex}")
print("ECCC TR99-022 (Ben-Sasson-Wigderson) has no text layer; checked by image in the hand-in, not here.")

print("== MIT handle 1721.1/149016 (Kannan, MIT-LCS-TM-205) ==")
try:
    h = json.loads(get("https://hdl.handle.net/api/handles/1721.1/149016", {"User-Agent": UA["User-Agent"]}))
    urls = [v["data"]["value"] for v in h.get("values", []) if v.get("type") == "URL"]
    print("handle resolves:", h.get("responseCode") == 1, urls)
except Exception as ex:  # noqa: BLE001
    print("ERR handle |", ex)

print("ALL IDENTIFIERS OK (YR? = year differs from citation, see log)" if ok_all else "SOME ROWS BAD OR ERR: see above")
sys.exit(0)
