"""Wybiera akty do odświeżenia: te z listy, których nie ma jeszcze w unified/indeks/akty.json,
oraz te, którym ELI od ostatniego przebiegu zgłosiło zmianę (`/eli/changes/acts?since=`).

Użycie: wybierz.py LISTA INDEKS OSTATNI_PRZEBIEG_ISO WYJSCIE [--pelny] [--limit N]

`--limit N` bierze najwyżej N aktów (kolejne przebiegi biorą następne: nowe akty nie są jeszcze w indeksie);
na stderr podaje, ile zostało.
Bez `--pelny` i bez daty ostatniego przebiegu odświeża wszystko z listy.
"""
import json, re, sys, time, urllib.request

API = "https://api.sejm.gov.pl/eli/changes/acts"


def key(ref):
    if re.match(r"^[A-Z]+/\d{4}/\d+$", ref):
        return ref
    m = re.search(r"(\d{4})\s+nr\s+\d+\s+poz\.\s*(\d+)", ref)
    return f"DU/{m.group(1)}/{m.group(2)}" if m else None


def changed_since(since):
    out, offset = set(), 0
    while True:
        url = f"{API}?since={since}&limit=100&offset={offset}"
        req = urllib.request.Request(url, headers={"User-Agent": "polish-law-data-bot"})
        data = None
        for proba in range(4):
            try:
                data = json.load(urllib.request.urlopen(req, timeout=60))
                break
            except (ValueError, OSError):
                # Zaporowa zapora ELI potrafi oddać HTML «Request Rejected» zamiast JSON-a.
                time.sleep(30 * (proba + 1))
        if data is None:
            raise RuntimeError("ELI nie oddało listy zmian")
        for it in data["items"]:
            out.add(f"{it['publisher']}/{it['year']}/{it['pos']}")
        offset += len(data["items"])
        if not data["items"] or offset >= data["totalCount"]:
            return out


lista, indeks, since, wyjscie = sys.argv[1:5]
pelny = "--pelny" in sys.argv
limit = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else 0
refs = [l.split("#")[0].strip() for l in open(lista, encoding="utf-8")]
refs = [r for r in refs if r]
try:
    skip = {l.split("#")[0].strip() for l in open("pominiete.txt", encoding="utf-8")} - {""}
except OSError:
    skip = set()
refs = [r for r in refs if key(r) not in skip]
try:
    have = {a["id"] for a in json.load(open(indeks))["akty"]}
except Exception:
    have = set()
if pelny or not since or not have:
    chosen = refs
else:
    try:
        ch = changed_since(since)
    except RuntimeError:
        # Bez listy zmian nie przerywamy przebiegu: bierzemy tylko akty, których jeszcze nie ma,
        # a znacznik `.bezdaty` mówi workflow, żeby NIE przesuwał daty ostatniego przebiegu
        # (inaczej zmiany z tego okna przepadłyby; następny przebieg odpyta ELI od tej samej daty).
        print("::warning::ELI nie oddało listy zmian; odświeżam tylko nowe akty, data przebiegu bez zmian")
        open(wyjscie + ".bezdaty", "w").write("1")
        ch = set()
    else:
        print(f"zmienionych w ELI od {since}: {len(ch)}", file=sys.stderr)
    chosen = [r for r in refs if key(r) not in have or key(r) in ch]
zostalo = max(0, len(chosen) - limit) if limit else 0
chosen = chosen[:limit] if limit else chosen
print(f"zostalo: {zostalo}", file=sys.stderr)
open(wyjscie + ".zostalo", "w").write(str(zostalo))
open(wyjscie, "w", encoding="utf-8").write("\n".join(chosen) + ("\n" if chosen else ""))
print(f"do odświeżenia: {len(chosen)} z {len(refs)}", file=sys.stderr)
