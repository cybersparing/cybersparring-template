# CyberSparring — instrukcja uczestnika

BLUE i RED są aktywnymi, równorzędnymi partnerami. Celem jest poprawa bezpieczeństwa i nauka, nie wygrana.

## CyberSparring 101 — przede wszystkim praktyka

Orientacyjnie 75% czasu przeznacz na utwardzanie i testowanie, a 25% na czytanie instrukcji i dokumentację. To wskazówka organizacyjna, nie kryterium oceniania. Krótkie zapisy wystarczą. Na poziomie 101 nie wymagamy formalnej analizy ryzyka, systematycznej analizy podatności, identyfikacji CVE, punktacji CVSS ani rozbudowanego planowania. Te zagadnienia należą do poziomu 2 (102). Nadal rozpoznawaj słabości, dobieraj zabezpieczenia i sprawdzaj ich działanie.

## 1. Przebieg
BLUE → HANDOVER → RED → JOINT → raport. HANDOVER jest obowiązkowy zawsze. Jeśli punkt wejścia nie działa, runda ma status BLOCKED; RED nie wdraża ani nie naprawia celu BLUE. Przed RED zamroź prywatne zapisy BLUE i konfigurację. RED przygotowuje plan przed testami i zapisuje rzeczywisty przebieg oddzielnie. JOINT ujawnia oba zestawy informacji, porównuje wyniki, uzgadnia naprawy i retesty.

## 2. Struktura i dostęp
| Plik | Co i kiedy |
|---|---|
| `common/rules.md` | Wspólne granice autoryzacji, terminy i komunikacja, przed pracą. |
| `common/handover.md` | BLUE wpisuje działający punkt wejścia, RED potwierdza odbiór. |
| `blue/environment.md` | Prywatny opis stanu początkowego i środowiska. |
| `blue/hardening-log.md` | Chronologiczne działania HARD-NNN, dokładne polecenia, ustawienia, weryfikacja. |
| `blue/known-vulnerabilities.md` | Znane/pozostawione słabości KNOWN-NNN, prywatnie przed RED. |
| `blue/summary.md` | Podsumowanie BLUE przed ujawnieniem. |
| `red/test-plan.md` | TEST-NNN: plan przed testami, kryteria i ograniczenia. |
| `red/pentest-log.md` | STEP-NNN: faktyczne czynności, wyniki, odstępstwa od planu. |
| `red/findings.md` | FIND-NNN: ustalenia, wpływ, dowody, rekomendacje. |
| `red/summary.md` | Podsumowanie RED przed JOINT. |
| `joint/joint-review.md` | Wspólne podsumowanie i konfrontacja wyników. |
| `joint/remediation-log.md` | REMED-NNN: naprawy i retesty. |
| `joint/lessons-learned.md` | Wnioski i ograniczenia. |
| `*/artifacts/` | Opcjonalne załączniki: zrzuty, większe raporty i pliki potrzebne jako dowody. |

Common jest wspólny od początku: tylko organizacja i informacje niezbędne do połączenia. Nie ujawniaj architektury, zabezpieczeń ani celowych słabości, jeśli nie wymaga tego scenariusz. BLUE i RED mają odrębne prywatne kopie; katalogi w tym samym repozytorium nie zapewniają poufności. JOINT otrzymuje oba zbiory dopiero po testach.

## 3. Jak dokumentować
Zapisuj na bieżąco, krótko. Dla każdej zmiany lub testu wystarczy: co i dlaczego robisz, dokładne polecenie lub ustawienie (przed i po, jeśli zmieniasz), jak sprawdzasz, rzeczywisty wynik i jednozdaniowy wniosek. Nie powtarzaj wyników w podsumowaniach. Dodawaj kolejne nagłówki w tym samym pliku, np. `## HARD-002 — ...`. Powiązania zapisuj jako `Refs: HARD-001`. Nie zmieniaj nazw pól YAML. Gdy nie ma ustaleń lub napraw, usuń przykładowy wpis, napisz krótko dlaczego i ustaw `no_records: true` w odpowiednim pliku. Krótkie wyniki wklej do Markdown; większe załączniki umieszczaj w artifacts/ i linkuj. Nie zapisuj sekretów. Załączniki nie są obowiązkowe.

## 4. Tryby
guided — określone metody; structured — konkretne zadania; semi-structured — obszar i cele, samodzielny dobór metod; freestyle — samodzielne rozpoznanie w autoryzowanym laboratorium. Scenariusz semi-structured może przewidywać freestyle RED. Ogólne Rules of Engagement obowiązują zawsze.

## 5. Bezpieczeństwo
Tylko autoryzowane izolowane środowisko, syntetyczne dane. Nie testuj hosta, uczelni, publicznych usług ani innych zespołów. Bez działań destrukcyjnych i zakłóceń bez zgody. Nie publikuj podatnych systemów. Zapisuj również wyniki negatywne, nie utożsamiaj braku ustaleń z brakiem podatności. AI i narzędzia są dozwolone, ale musisz rozumieć wyniki. Pytania o autoryzację wyjaśnij przed testem.

## 6. Praktyka
[START-HERE — polecenia i etapy](START-HERE.md) · [Laboratorium](LAB-SETUP.md) · [HANDOVER](HANDOVER.md) · [FAQ](FAQ.md) · [SQLite — samouczek](examples/sqlite-security/WALKTHROUGH.md).
