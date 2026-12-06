# polish-law

[English](#english) · [Polski](#polski)

---

## English

**Data: texts of Polish law as plain files for people and AI models.** This repository contains **data only**.
It is produced by **[polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit)** (code, parser,
documentation): a scheduled GitHub Actions workflow downloads acts from the
[Sejm ELI API](https://api.sejm.gov.pl/eli_pl.html), reads them and commits the result here. Files are never
edited by hand — the next run would overwrite them.

| Folder | Kind of text | List of acts |
|---|---|---|
| [`unified/`](unified/) | current consolidated texts (*tekst ujednolicony*) prepared by the Chancellery of the Sejm, **unofficial**, read from its PDFs by the program | [`akty-unified.txt`](akty-unified.txt) |

Other kinds of text (original, consolidated-by-notice) will be added later as sibling folders with the same layout.
Each folder is self-contained: its own `llms.txt` (start here if you are a model), `indeks/` and `akty/`.

* Mistake in a text, or an act you want added: open an issue here.
* Mistake in how a text is read, or a feature request: [polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit).
* Want an AI assistant to search and read these texts? Use the MCP server [polish-law-mcp](https://github.com/MikolajKondej/polish-law-mcp).

**The texts have no official force.** They are the Sejm Chancellery's unofficial *teksty ujednolicone*, not the official *tekst jednolity* announced by the competent authority. The reading may contain errors; the binding text is the one published in the
Journal of Laws (Dziennik Ustaw).

License: [CC0 1.0](LICENSE). Normative acts are not protected by copyright (Art. 4(1)–(2) of the Polish Copyright Act),
and the layout and indexes are dedicated to the public domain as well.

---

## Polski

**Dane: teksty polskiego prawa jako pliki do czytania przez ludzi i modele AI.** To repozytorium **zawiera tylko dane**.
Wytwarza je program **[polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit)** (kod, parser,
dokumentacja): harmonogram w GitHub Actions pobiera akty z [API ELI Sejmu](https://api.sejm.gov.pl/eli_pl.html),
odczytuje je i zapisuje tutaj. Nikt nie poprawia plików ręcznie: następny przebieg by je nadpisał.

| Katalog | Rodzaj tekstu | Lista aktów |
|---|---|---|
| [`unified/`](unified/) | aktualne teksty ujednolicone przygotowane przez Kancelarię Sejmu, **nieoficjalne**, odczytane programem z jej PDF-ów | [`akty-unified.txt`](akty-unified.txt) |

Kolejne rodzaje tekstów (pierwotne, jednolite) staną obok jako osobne katalogi o takim samym układzie.
Każdy katalog jest samodzielny: ma własne `llms.txt` (od tego zaczyna model), `indeks/` i `akty/`.

* Błąd w tekście albo propozycja nowego aktu: zgłoszenie w tym repo.
* Błąd w sposobie odczytu, nowa funkcja: [polish-law-toolkit](https://github.com/MikolajKondej/polish-law-toolkit).
* Asystent AI ma przeszukiwać i czytać te teksty? Użyj serwera MCP [polish-law-mcp](https://github.com/MikolajKondej/polish-law-mcp).

**Tekst nie ma mocy urzędowej.** To nieoficjalne teksty ujednolicone Kancelarii Sejmu, a nie urzędowy tekst jednolity ogłaszany przez organ. Odczyt może zawierać błędy; wiążący jest tekst w Dzienniku Ustaw.

Licencja: [CC0 1.0](LICENSE). Akty normatywne nie są chronione prawem autorskim (art. 4 pkt 1 i 2 ustawy o prawie
autorskim i prawach pokrewnych), a układ i indeksy też są oddane do domeny publicznej.
