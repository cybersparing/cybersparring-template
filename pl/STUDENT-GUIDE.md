# CyberSparring — instrukcja uczestnika

BLUE i RED są aktywnymi, równorzędnymi partnerami. Celem jest poprawa bezpieczeństwa i nauka, nie wygrana.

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

## 3. Odtwarzalność
W jednym pliku na rodzaj pracy dodawaj kolejne nagłówki `## HARD-001 — ...`, `## STEP-001 — ...` itd. Nie twórz pliku na każdy krok. Zachowuj numery i chronologię. Dla każdej czynności: cel, stan przed, dokładne polecenie i parametry lub ścieżka GUI (menu, opcje, wartości), zmieniony plik/parametr przed i po, sposób sprawdzenia, oczekiwany i rzeczywisty wynik, interpretacja, ograniczenia i następna decyzja. Nie zapisuj sekretów. Gdy nic nie wykryto, podaj uzasadnienie i ustaw `no_records: true` wyłącznie w dozwolonych plikach. Referencje zapisuj w osobnym wierszu np. `Refs: HARD-001, TEST-001`. Nie zmieniaj nazw pól YAML. Krótki wynik wklej do Markdown. Dłuższy wynik, zrzut lub konfigurację umieść w artifacts/ i dodaj względny link lub ścieżkę w artifact_paths. Nie duplikuj dowodów. Nie wymaga się żadnych załączników, jeśli zapis w dokumencie wystarcza.

## 4. Tryby
guided — określone metody; structured — konkretne zadania; semi-structured — obszar i cele, samodzielny dobór metod; freestyle — samodzielne rozpoznanie w autoryzowanym laboratorium. Scenariusz semi-structured może przewidywać freestyle RED. Ogólne Rules of Engagement obowiązują zawsze.

## 5. Bezpieczeństwo
Tylko autoryzowane izolowane środowisko, syntetyczne dane. Nie testuj hosta, uczelni, publicznych usług ani innych zespołów. Bez działań destrukcyjnych i zakłóceń bez zgody. Nie publikuj podatnych systemów. Zapisuj również wyniki negatywne, nie utożsamiaj braku ustaleń z brakiem podatności. AI i narzędzia są dozwolone, ale musisz rozumieć wyniki. Pytania o autoryzację wyjaśnij przed testem.

## 6. Praktyka
[START-HERE — polecenia i etapy](START-HERE.md) · [Laboratorium](LAB-SETUP.md) · [HANDOVER](HANDOVER.md) · [FAQ](FAQ.md) · [SQLite — samouczek](examples/sqlite-security/WALKTHROUGH.md).
