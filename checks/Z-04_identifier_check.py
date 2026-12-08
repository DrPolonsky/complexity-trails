"""Z-04: resolve every identifier cited in notes/z/Z-04-affine-exception.md.

Queries the arXiv API (arXiv ids), Crossref (Crossref DOIs) and DataCite (Dagstuhl DOIs)
and prints title, first author, year. Second run (rework): DataCite list extended; on HTTP failure a DataCite DOI is
retried once and the failure is printed.
Run: python3 -I checks/Z-04_identifier_check.py
Network access is needed. The log is checks/Z-04_identifier_check.log.
"""
import json
import re
import urllib.request

UA = {"User-Agent": "research-client"}

ARXIV = ["1711.07320", "1612.01147", "1602.05409", "2109.14409", "2404.17775",
         "1107.5550", "2002.09451", "2101.05142", "2104.12999", "2407.09097",
         "2505.15359", "2609.00499", "2010.12182", "1802.09377", "2109.07218",
         "2507.01459", "2604.04760", "1901.07825", "2206.15253", "2504.16820",
         "2003.13745", "2402.11531", "2210.07869", "2611.26672",
         "2401.07147", "1607.04287"]
CROSSREF = ["10.1145/2556646", "10.1073/pnas.2108492118", "10.1007/978-3-642-15025-8_28",
            "10.1145/3572918", "10.1016/j.tcs.2008.12.049",
            "10.1016/j.apal.2007.11.011"]
DATACITE = ["10.4230/DFU.Vol7.15301.1", "10.4230/LIPIcs.ICALP.2024.123",
            "10.4230/LIPIcs.MFCS.2026.97", "10.83295/w6f2-js7n", "10.5281/zenodo.24048227",
            "10.4230/LIPIcs.CSL.2021.33", "10.83295/pybe-sguw", "10.5281/zenodo.24025833",
            "10.4230/LIPIcs.ICALP.2024.1"]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode("utf-8", "replace")


def arxiv():
    xml = get("https://export.arxiv.org/api/query?max_results=50&id_list=" + ",".join(ARXIV))
    for entry in xml.split("<entry>")[1:]:
        ident = re.search(r"<id>http://arxiv.org/abs/([^<]+)</id>", entry).group(1)
        title = " ".join(re.search(r"<title>(.*?)</title>", entry, re.S).group(1).split())
        first = re.search(r"<name>(.*?)</name>", entry).group(1)
        year = re.search(r"<published>(\d{4})", entry).group(1)
        print(f"arXiv {ident} | {title} | {first} | {year}")


def crossref():
    for d in CROSSREF:
        m = json.loads(get("https://api.crossref.org/works/" + d))["message"]
        a = m.get("author", [{}])[0].get("family")
        y = m.get("issued", {}).get("date-parts", [[None]])[0][0]
        print(f"doi {d} | {m.get('title', [''])[0]} | {a} | {y}")


def datacite():
    for d in DATACITE:
        for attempt in (1, 2):
            try:
                a = json.loads(get("https://api.datacite.org/dois/" + d))["data"]["attributes"]
                c = a["creators"][0]
                name = c.get("familyName") or c.get("name")
                print(f"doi {d} | {a['titles'][0]['title']} | {name} | {a.get('publicationYear')}")
                break
            except Exception as e:  # report, do not hide
                if attempt == 2:
                    print(f"doi {d} | FAILED: {e}")


if __name__ == "__main__":
    arxiv()
    crossref()
    datacite()
