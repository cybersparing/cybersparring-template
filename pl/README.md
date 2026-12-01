# CyberSparring — szablon v0.2

[![Polski](assets/icons/lang-pl-active.svg)](README.md) [![English (US)](assets/icons/lang-en.svg)](https://github.com/cybersparing/cybersparring-template/blob/main/en/README.md)

[START-HERE — zacznij tutaj](START-HERE.md) · [Instrukcja uczestnika](STUDENT-GUIDE.md) · [HANDOVER](HANDOVER.md) · [Scenariusze](SCENARIO-CATALOG.md) · [FAQ](FAQ.md) · [Samouczek SQLite](examples/sqlite-security/README.md)

Pracuj w prywatnej kopii językowej przygotowanej skryptem prepare_workspace.py. Możesz otworzyć cały folder roboczy jako skarbiec Obsidiana; wtyczki nie są wymagane. Nie używaj starego ZIP v0.1 do sesji v0.2. BLUE i RED pracują osobno. Po JOINT eksportuj PDF i ZIP zgodnie z START-HERE.

## CyberSparring 101 — przede wszystkim praktyka

Orientacyjnie 75% czasu przeznacz na utwardzanie i testowanie, a 25% na czytanie instrukcji i dokumentację. To wskazówka organizacyjna, nie kryterium oceniania. Krótkie zapisy wystarczą. Na poziomie 101 nie wymagamy formalnej analizy ryzyka, systematycznej analizy podatności, identyfikacji CVE, punktacji CVSS ani rozbudowanego planowania. Te zagadnienia należą do poziomu 2 (102). Nadal rozpoznawaj słabości, dobieraj zabezpieczenia i sprawdzaj ich działanie.

## Skrypty

Skrypty uruchamiaj przez `python` (w razie potrzeby `py -3` w Windows). Pełne polecenia i katalogi robocze podano w [START-HERE](START-HERE.md). Walidator sprawdza dokumentację, a nie dostępność celu na żywo ani prawdziwość wyników.

| Skrypt | Przeznaczenie | Kiedy / gdzie |
|---|---|---|
| `prepare_workspace.py` | Przygotowanie samodzielnej kopii językowej PL/EN. | Katalog główny templatki, przed inicjalizacją. |
| `init_team.py` | Inicjalizacja zespołu i sesji; zapis ID oraz metadanych. | Kopia robocza BLUE lub RED, na początku. |
| `validate.py --phase blue` | Sprawdzenie dokumentacji BLUE i gotowości do przekazania. | Kopia BLUE, przed HANDOVER. |
| `validate.py --phase handover` | Sprawdzenie zapisu obowiązkowego odbioru przez RED. | Kopia RED, po sprawdzeniu łączności, przed testami. |
| `validate.py --phase red` | Sprawdzenie dokumentacji RED. | Kopia RED, po testach, przed JOINT. |
| `join_workspace.py` | Połączenie dokumentacji obu ról w nowej kopii JOINT. | Po zakończeniu BLUE i RED. |
| `validate.py --phase joint` | Sprawdzenie kompletności i powiązań dokumentacji bez eksportu. | Kopia JOINT, po wspólnym przeglądzie. |
| `validate.py --submit` | Walidacja i eksport raportu PDF oraz ZIP dokumentacji. | Kopia JOINT, przed oddaniem. |
| `validate.py --pack` | Walidacja i eksport wyłącznie ZIP. | Kopia JOINT, gdy potrzebne jest tylko archiwum. |
| `build_example.py` | Przygotowanie pustych kopii szkoleniowych SQLite lub gotowego wzorca; nie służy do zwykłego sparingu. | Katalog główny templatki, podczas samouczka. |

## Pomóż nam rozwijać CyberSparring

CyberSparring to rozwijający się projekt edukacyjny. Twoje uwagi i pomysły są mile widziane!

Wybierz szablon w [GitHub Issues → New issue](https://github.com/cybersparing/cybersparring-template/issues/new/choose):

| Typ zgłoszenia | Etykieta | Przeznaczenie |
|---|---|---|
| Bug report | `bug` | Błąd w szablonie lub przykładzie. |
| Documentation | `documentation` | Niejasna, błędna lub niekompletna instrukcja. |
| Question | `question` | Ogólne pytanie dotyczące CyberSparring. |
| Improvement | `enhancement` | Propozycja usprawnienia. |
| New idea | `idea` | Pomysł na nowy scenariusz, funkcjonalność lub rozwój projektu. |

Przed dodaniem zgłoszenia sprawdź, czy podobne już istnieje.

**Nie publikuj haseł, prywatnej dokumentacji zespołów, wyników testów bezpieczeństwa ani informacji poufnych.**

Każdy wkład ma znaczenie — nie musisz być specjalistą w dziedzinie cyberbezpieczeństwa, aby zaproponować usprawnienie.
