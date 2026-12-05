"""Dopasowuje wygenerowany DANE.md do licencji CC0 repozytorium z danymi."""
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
s = re.sub(r"\* \*\*Układ, znaczniki zmian, indeksy, różnice\.\*\*.*",
           "* **Układ, znaczniki zmian, indeksy, różnice.** Opracowanie programu, udostępnione na licencji CC0 1.0 (plik LICENSE): "
           "bez zastrzeżeń, bez wymogu podania źródła.", s)
open(p, "w", encoding="utf-8").write(s)
