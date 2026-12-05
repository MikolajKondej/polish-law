"""Wybiera akty do odświeżenia: te z listy, których nie ma jeszcze w unified/indeks/akty.json,
oraz te, którym ELI od ostatniego przebiegu zgłosiło zmianę (`/eli/changes/acts?since=`).

Użycie: wybierz.py LISTA INDEKS OSTATNI_PRZEBIEG_ISO WYJSCIE [--pelny]
Bez `--pelny` i bez daty ostatniego przebiegu odświeża wszystko z listy.
"""
import json, re, sys, urllib.request

API = "https://api.sejm.gov.pl/eli/changes/acts"


def key(ref):
    m = re.search(r"(\d{4})\s+nr\s+\d+\s+poz\.\s*(\d+)", ref)
    return f"DU/{m.group(1)}/{m.group(2)}" if m else None


def changed_since(since):
    out, offset = set(), 0
    while True:
        url = f"{API}?since={since}&limit=100&offset={offset}"
        req = urllib.request.Request(url, headers={"User-Agent": "polish-law-data-bot"})
        data = json.load(urllib.request.urlopen(req, timeout=60))
        for it in data["items"]:
            out.add(f"{it['publisher']}/{it['year']}/{it['pos']}")
        offset += len(data["items"])
        if not data["items"] or offset >= data["totalCount"]:
            return out


lista, indeks, since, wyjscie = sys.argv[1:5]
pelny = "--pelny" in sys.argv
refs = [l.split("#")[0].strip() for l in open(lista, encoding="utf-8")]
refs = [r for r in refs if r]
try:
    have = {a["id"] for a in json.load(open(indeks))["akty"]}
except Exception:
    have = set()
if pelny or not since or not have:
    chosen = refs
else:
    ch = changed_since(since)
    chosen = [r for r in refs if key(r) not in have or key(r) in ch]
    print(f"zmienionych w ELI od {since}: {len(ch)}", file=sys.stderr)
open(wyjscie, "w", encoding="utf-8").write("\n".join(chosen) + ("\n" if chosen else ""))
print(f"do odświeżenia: {len(chosen)} z {len(refs)}", file=sys.stderr)
