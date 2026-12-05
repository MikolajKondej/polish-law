# polish-law

Dane: teksty polskiego prawa jako pliki do czytania przez ludzi i modele AI. To repozytorium **zawiera tylko dane**.
Wytwarza je program **[polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit)** (kod, parser,
dokumentacja), który w GitHub Actions pobiera akty z [API ELI Sejmu](https://api.sejm.gov.pl/eli_pl.html),
odczytuje je i zapisuje tutaj. Nikt nie poprawia plików ręcznie: następny przebieg by je nadpisał.

* Błąd w tekście albo propozycja nowego aktu: zgłoszenie w tym repo (lista aktów to plik z tabeli niżej).
* Błąd w sposobie odczytu, nowa funkcja: [polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit).

| Katalog | Rodzaj tekstu | Lista aktów |
|---|---|---|
| [`unified/`](unified/) | teksty ujednolicone (urzędowe PDF-y Kancelarii Sejmu, odczytane programem) | [`akty-unified.txt`](akty-unified.txt) |

Kolejne rodzaje tekstów (pierwotne, jednolite) staną obok jako osobne katalogi o takim samym układzie.

**Tekst nie ma mocy urzędowej.** Odczyt może zawierać błędy; wiążący jest tekst w Dzienniku Ustaw.

Licencja danych: [CC0 1.0](LICENSE). Akty normatywne nie są chronione prawem autorskim (art. 4 pkt 1 i 2 ustawy o prawie autorskim), a układ i indeksy też są oddane do domeny publicznej.
