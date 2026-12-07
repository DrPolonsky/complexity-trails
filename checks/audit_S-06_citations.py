"""Audit S-06 (auditor 1): re-resolve every DOI and arXiv identifier used in the
scout's note and in this audit. Prints title, first author, year from Crossref
(DOIs) and from the arXiv API (arXiv ids). Run with network access."""
import json
import re
import urllib.request
import urllib.parse

DOIS = [
    # scout's identifiers
    "10.1007/978-3-642-54242-8_3",
    "10.1007/978-3-662-49896-5_14",
    "10.1145/2160158.2160159",
    "10.4230/LIPIcs.MFCS.2017.1",
    "10.4230/LIPIcs.MFCS.2021.29",
    "10.1016/S0304-3975(98)00344-2",
    "10.1007/3-540-63385-5_37",
    "10.1002/1521-3870(200010)46:4<489::AID-MALQ489>3.0.CO;2-F",
    "10.1016/j.tcs.2004.03.004",
    "10.1006/jcss.1997.1487",
    "10.1006/inco.1993.1021",
    "10.1007/978-3-662-46497-7_26",
    # added by this audit
    "10.1145/73007.73047",
]
ARXIV = ["cs/9907038", "2307.07830"]

UA = {"User-Agent": "audit-script/1.0 (citation check)"}


def crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        m = json.load(r)["message"]
    title = (m.get("title") or ["?"])[0]
    auth = m.get("author") or [{}]
    first = auth[0].get("family", "?")
    year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return title, first, year


def doi_org(doi):
    """Fallback for DataCite DOIs (LIPIcs): doi.org content negotiation, CSL JSON."""
    url = "https://doi.org/" + urllib.parse.quote(doi, safe="/")
    h = dict(UA, Accept="application/vnd.citationstyles.csl+json")
    with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
        m = json.load(r)
    title = m.get("title", "?")
    first = (m.get("author") or [{}])[0].get("family", "?")
    year = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
    return title, first, year


def arxiv(aid):
    url = "https://export.arxiv.org/api/query?id_list=" + urllib.parse.quote(aid, safe="/")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        x = r.read().decode()
    entry = x.split("<entry>", 1)[1]
    title = re.search(r"<title>(.*?)</title>", entry, re.S).group(1).split()
    name = re.search(r"<name>(.*?)</name>", entry, re.S).group(1)
    pub = re.search(r"<published>(\d{4})", entry).group(1)
    return " ".join(title), name.split()[-1], pub


if __name__ == "__main__":
    for d in DOIS:
        try:
            t, a, y = crossref(d)
            print(f"doi:{d} | {t} | {a} | {y} | crossref")
        except Exception as e:  # noqa: BLE001
            try:
                t, a, y = doi_org(d)
                print(f"doi:{d} | {t} | {a} | {y} | doi.org (crossref: {e})")
            except Exception as e2:  # noqa: BLE001
                print(f"doi:{d} | ERROR {e}; {e2}")
    for a in ARXIV:
        try:
            t, au, y = arxiv(a)
            print(f"arXiv:{a} | {t} | {au} | {y}")
        except Exception as e:  # noqa: BLE001
            print(f"arXiv:{a} | ERROR {e}")
