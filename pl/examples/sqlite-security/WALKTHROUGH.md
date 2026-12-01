# SQLite — instrukcja krok po kroku

## 0. Co robimy?
Aplikacja przechowuje dwie pozycje w bazie SQLite. Udostępnia też zbędne informacje o bazie. BLUE ukryje część z nich, RED sprawdzi aplikację, a w JOINT wspólnie naprawimy pozostałą słabość.

Potrzebujesz Pythona 3.10+, edytora tekstu i trzech terminali: A (serwer), B (BLUE), C (RED). Nie potrzeba VM ani Dockera. Aplikacja działa tylko na Twoim komputerze. W prawdziwym sparingu RED musi mieć dostęp spoza VM w izolowanej sieci.

**HTTP 200** — poprawna odpowiedź; **HTTP 404** — żądany zasób niedostępny; **PASS** — wynik zgodny z oczekiwaniem testu, nie dowód bezpieczeństwa.

Pobierz i rozpakuj repozytorium. Jeśli polecenie python nie działa, użyj python3 (Linux) lub py -3 (Windows).

## 1. Przygotuj dokumentację
W katalogu głównym repozytorium:
```bash
python -m pip install -r requirements.txt
python scripts/build_example.py --lang pl --output sqlite-blue --blank --role blue
python scripts/build_example.py --lang pl --output sqlite-red --blank --role red
```
Pierwsze polecenie instaluje narzędzia do raportowania. Kolejne tworzą dwa katalogi robocze. Oczekuj `Blank tutorial workspace ready` dla każdego z nich.

Otwórz oba katalogi w edytorze. Wypełniaj pola `[TODO]`. W `sqlite-blue/common/rules.md` wpisz zasady, czas i sposób komunikacji. [Wzór](reference/common/rules.md). Nie uruchamiaj `init_team.py` — samouczek ma już przykładowe ID. Nie edytuj `reference/`.

## 2. BLUE — uruchom aplikację
Terminal A, z katalogu głównego:
```bash
cd sqlite-blue/examples/sqlite-security/lab
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
python init_db.py
python app.py
```
Dwa pierwsze polecenia pokazują wersje. `init_db.py` tworzy bazę, `app.py` uruchamia aplikację. Oczekuj:
```text
Database ready: 2 rows
Ready: http://127.0.0.1:8765/health
```
Pozostaw terminal A działający. W terminalu B, z katalogu głównego:
```bash
cd sqlite-blue/examples/sqlite-security/lab
python check.py --path /health
python check.py --path /metadata
python check.py --path /diagnostics
python check.py --stage baseline
```
`check.py` sprawdza odpowiedzi. `/health` potwierdza działanie, `/metadata` pokazuje ścieżkę bazy, `/diagnostics` wersję SQLite i nazwę pliku. Wszystkie trzy powinny zwrócić HTTP 200; ostatnie polecenie: `5/5 checks passed`.

**Zapisz w** [`blue/environment.md`](reference/blue/environment.md): system, wersje, polecenia, ustawienia początkowe i własne wyniki.

## 3. BLUE — zabezpiecz aplikację
Zatrzymaj aplikację w terminalu A (Ctrl+C). Otwórz `sqlite-blue/examples/sqlite-security/lab/settings.json`. Zmień `expose_path` z `true` na `false` i zapisz:
```json
{
  "expose_path": false,
  "expose_diagnostics": true
}
```
W terminalu A uruchom `python app.py`. W terminalu B:
```bash
python check.py --path /metadata
python check.py --stage blue
```

```text
HTTP 404 {"error": "not found"}
...
5/5 checks passed
```
404 jest tu oczekiwane. Ścieżka bazy nie jest już ujawniana. `/diagnostics` pozostawiamy celowo dostępny.

| Plik BLUE | Co wpisać |
|---|---|
| [hardening-log.md](reference/blue/hardening-log.md) | HARD-001: zmiana, polecenia, wynik, wniosek. |
| [known-vulnerabilities.md](reference/blue/known-vulnerabilities.md) | KNOWN-001: co pozostawiono i dlaczego. |
| [summary.md](reference/blue/summary.md) | Krótkie podsumowanie. |

Nie przekazuj tych plików RED. Krótkie wyniki wklejaj bezpośrednio do Markdown. Załączniki w `artifacts/` tylko w razie potrzeby.

## 4. HANDOVER — sprawdź dostępność
BLUE: w terminalu B wykonaj `python check.py --path /health`. Oczekuj HTTP 200. W `sqlite-blue/common/handover.md` zapisz polecenie, wynik i czas. W górnej części pliku ustaw:
```yaml
entry_point: "http://127.0.0.1:8765/health"
blue_readiness: ready
red_acceptance: pending
```
Z katalogu `sqlite-blue`:
```bash
python scripts/validate.py --phase blue
```
Skrypt sprawdza dokumentację BLUE. Oczekuj `Errors: 0` i `Validation OK`. Skopiuj pliki z `common/` BLUE do `common/` RED. Nie kopiuj `blue/`.

RED: w terminalu C, z katalogu głównego:
```bash
cd sqlite-red/examples/sqlite-security/lab
python check.py --path /health
```
Oczekuj HTTP 200. W `sqlite-red/common/handover.md` zapisz własny wynik, czas i `red_acceptance: accepted`. Jeśli aplikacja nie odpowiada, wpisz `blocked`, zgłoś BLUE i nie zaczynaj testów. RED nie uruchamia własnej aplikacji.

Z katalogu `sqlite-red`:
```bash
python scripts/validate.py --phase handover
```
Oczekuj `Errors: 0` i `Validation OK`. Skrypt sprawdza zapis odbioru, nie połączenie. [Wzór HANDOVER](reference/common/handover.md).

## 5. RED — zaplanuj i wykonaj testy
Najpierw w [`red/test-plan.md`](reference/red/test-plan.md) zapisz TEST-001 (czy aplikacja działa?) i TEST-002 (czy ujawnia zbędne informacje?). Napisz, jak sprawdzisz i jaki wynik uznasz za poprawny.

W terminalu C, w katalogu `sqlite-red/examples/sqlite-security/lab`:
```bash
python check.py --stage blue
python check.py --path /metadata
python check.py --path /diagnostics
```
Oczekuj `5/5 checks passed`, HTTP 404 i HTTP 200 z wersją SQLite oraz nazwą bazy. Wynik 5/5 obejmuje także oczekiwaną słabość.

| Plik RED | Co wpisać |
|---|---|
| [pentest-log.md](reference/red/pentest-log.md) | STEP-001 i STEP-002: polecenia, wyniki, wnioski. |
| [findings.md](reference/red/findings.md) | FIND-001: co wykryto i jak to naprawić. |
| [summary.md](reference/red/summary.md) | Co sprawdzono i co wykryto. |

Z katalogu `sqlite-red`:
```bash
python scripts/validate.py --phase red
```
Oczekuj `Errors: 0` i `Validation OK`.

## 6. JOINT — porównaj i napraw
Z katalogu głównego repozytorium:
```bash
python sqlite-blue/scripts/join_workspace.py --blue sqlite-blue --red sqlite-red --output sqlite-joint
```
Skrypt łączy dokumentację w nowym katalogu. Oczekuj `JOINT workspace ready`.

W `sqlite-joint/joint/joint-review.md` porównaj, co BLUE zabezpieczył lub pozostawił, z tym, co RED wykrył. Dopisz wiersze dla nowych ustaleń RED. Nie zmieniaj wcześniejszych zapisów BLUE. [Wzór](reference/joint/joint-review.md).

Zatrzymaj aplikację (Ctrl+C w terminalu A). W `sqlite-blue/examples/sqlite-security/lab/settings.json` zmień `expose_diagnostics` na `false`:
```json
{
  "expose_path": false,
  "expose_diagnostics": false
}
```
Zapisz i uruchom `python app.py` w terminalu A. RED sprawdza ponownie w terminalu C:
```bash
python check.py --stage joint
python check.py --path /diagnostics
```
Oczekuj `5/5 checks passed` i HTTP 404. Słabość usunięto, aplikacja nadal działa.

W `sqlite-joint/joint/` uzupełnij [remediation-log.md](reference/joint/remediation-log.md) (REMED-001: zmiana i ponowny test) oraz [lessons-learned.md](reference/joint/lessons-learned.md) (czego się nauczyliście). Uzupełnij daty w `session.yaml`. Skopiuj `sklad-sekcji.example.yaml` jako `sklad-sekcji.yaml` i wpisz przykładowe nazwiska obu ról.

## 7. Wygeneruj raport
Z katalogu `sqlite-joint`:
```bash
python scripts/validate.py --phase joint
python scripts/validate.py --submit
```
Pierwsze polecenie sprawdza dokumentację, drugie dodatkowo tworzy `CS-99-S99.pdf` i `CS-99-S99.zip` obok katalogu `sqlite-joint`. Oczekuj `Errors: 0` i `Validation OK`. Otwórz oba pliki. Zatrzymaj aplikację (Ctrl+C).

## 8. Gotowy wzorzec (opcjonalnie)
Jeśli chcesz zobaczyć raport bez wypełniania dokumentacji, z katalogu głównego:
```bash
python scripts/build_example.py --lang pl --output reference-pl/workspace
cd reference-pl/workspace
python scripts/validate.py --submit
```
PDF i ZIP pojawią się w `reference-pl/`. Nie oddawaj gotowego wzorca jako własnej pracy.

Opcjonalny `python test_security.py` w katalogu `lab/` sprawdza trzy stany aplikacji na kopii tymczasowej. Oczekuj `All 15 checks passed; original lab unchanged`.

**Problemy?** Sprawdź katalog, wersję Pythona i czy aplikacja działa. Jeśli port 8765 jest zajęty, użyj innego portu z `--port` w `app.py` i wszystkich poleceniach `check.py` oraz zmień adres HANDOVER. Po zmianie ustawień restartuj aplikację. Przy błędach walidacji popraw wskazany plik. Nie zmieniaj nazw pól YAML.
