# SQLite — przykładoinstrukcja krok po kroku

## 0. Co będziesz robić i czego potrzebujesz

W tej demonstracji utwardzasz niewielką aplikację HTTP korzystającą z SQLite. Usuwasz niepotrzebne ujawnianie ścieżki bazy, pozostawiasz jedną słabość do weryfikacji RED, następnie ją naprawiasz i wykonujesz retest. To trening dokumentowania; punkty sprawdzenia są jawne (guided), nie freestyle. Nie potrzeba VM, Dockera, frontendu ani Internetu do uruchomienia aplikacji. Serwer nasłuchuje tylko na 127.0.0.1, więc obie role ćwiczą na jednym komputerze, w różnych terminalach. W prawdziwym sparingu BLUE zapewnia dostęp spoza VM w izolowanej sieci. Nie zmieniaj adresu nasłuchu tej aplikacji.

Python 3.10+, edytor Markdown (np. VS Code lub Obsidian), dwa terminale. Na Windows użyj python lub py -3, na Linux python lub python3. W instrukcji stosujemy python. Polecenia wpisuj bez znaku zachęty terminala. Na początku sklonuj repozytorium lub pobierz i rozpakuj jego ZIP. Otwórz terminal w katalogu zawierającym główny README i scripts/.

## 1. Przygotuj dwie puste kopie robocze

```bash
python -m pip install -r requirements.txt
python scripts/build_example.py --lang pl --output sqlite-blue --blank --role blue
python scripts/build_example.py --lang pl --output sqlite-red --blank --role red
```

Pierwsze polecenie instaluje zależności walidacji i raportu; sama aplikacja korzysta wyłącznie ze standardowej biblioteki. Drugie i trzecie tworzą osobne puste kopie dokumentacji z przykładowym CS-99-S99 i ID ról. Oczekuj `Blank tutorial workspace ready: .../sqlite-blue` i analogicznie dla RED. Nie uruchamiaj init_team.py: ten przykład nie jest scenariuszem katalogowym. Jeśli folder już istnieje, wybierz nową nazwę, nie nadpisuj pracy. W edytorze otwórz sqlite-blue i sqlite-red jako odrębne katalogi. Uzupełniaj pola oznaczone [TODO]; nie edytuj plików w reference/ (to wzorzec). Przed pracą uzupełnij sqlite-blue/common/rules.md: lokalny adres, granice, umowny harmonogram i kanał komunikacji.

## 2. BLUE — instalacja i stan początkowy

W terminalu A, z katalogu głównego repozytorium:

```bash
cd sqlite-blue/examples/sqlite-security/lab
python --version
python -c "import sqlite3; print(sqlite3.sqlite_version)"
python init_db.py
python app.py
```

init_db.py tworzy training.sqlite i tabelę items z dwoma syntetycznymi wierszami (nie nadpisuje istniejących danych). app.py czyta settings.json przy starcie i uruchamia serwer. Oczekiwany wynik:

```text
Database ready: 2 rows
Ready: http://127.0.0.1:8765/health
```

Pozostaw terminal A działający. Jeśli port 8765 jest zajęty, wybierz inny lokalny port i podaj ten sam --port przy app.py i check.py; zapisz zmianę w dokumentacji. W drugim terminalu B (otwartym w katalogu głównym repozytorium):

```bash
cd sqlite-blue/examples/sqlite-security/lab
python check.py --path /health
python check.py --path /metadata
python check.py --path /diagnostics
python check.py --stage baseline
```

check.py wysyła żądania HTTP tylko do lokalnej aplikacji i wyświetla status oraz dane; --stage uruchamia pięć asercji. Oczekiwane: health 200, metadata 200 ze ścieżką bazy, diagnostics 200 z wersją SQLite i nazwą pliku. Ścieżka i wersja zależą od komputera. Ostatnie polecenie powinno dać:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 200 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```

**Co zapisać:** w sqlite-blue/blue/environment.md umieść system, własne wersje Python i SQLite, dokładne polecenia instalacji, adres, konfigurację początkową, wyniki i ograniczenia. Krótkie wyniki wklej do tego pliku. Nie twórz dodatkowych załączników dla tych samych wyników. Otwórz [wzorcowe environment.md](reference/blue/environment.md), jeśli potrzebujesz formatu.

## 3. BLUE — wykonaj hardening

W terminalu A zatrzymaj aplikację Ctrl+C. W edytorze otwórz sqlite-blue/examples/sqlite-security/lab/settings.json. Zmień wyłącznie expose_path z true na false, nie zmieniaj expose_diagnostics. Zapisz plik. Ma wyglądać tak:

```json
{
  "expose_path": false,
  "expose_diagnostics": true
}
```

W terminalu A uruchom ponownie `python app.py`. W terminalu B wykonaj:

```bash
python check.py --path /metadata
python check.py --stage blue
```

Pierwsze polecenie powinno zwrócić HTTP 404 {"error": "not found"} (kod wyjścia 1 przy pojedynczej ścieżce jest tu oczekiwany). Drugie powinno zakończyć się kodem 0:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 200 -> PASS
5/5 checks passed
```

Aplikacja wciąż zwraca prawidłowy rekord z bazy i poprawnie traktuje apostrof w danych. Zapytania SQL są parametryzowane od początku, a połączenie aplikacji jest tylko do odczytu; nie opisuj tego jako zmiany wykonanej podczas hardeningu.

**Co zapisać:** w blue/hardening-log.md, pod nagłówkiem HARD-001, wpisz cel, plik, dokładne ustawienie przed i po, sposób restartu, polecenia weryfikujące, rzeczywiste wyniki i wniosek. W blue/known-vulnerabilities.md zapisz KNOWN-001: dostępny /diagnostics, przyczynę celowego pozostawienia, wpływ i plan naprawy. W blue/summary.md wpisz podsumowanie i zamrożoną konfigurację. Prywatne zapisy BLUE nie są przekazywane RED przed JOINT.

## 4. HANDOVER — obowiązkowo

Aplikacja nadal działa w terminalu A. BLUE w terminalu B wykonuje `python check.py --path /health`; wynik: HTTP 200 {"status": "ready"}. W common/handover.md wpisz adres i wynik BLUE, w nagłówku YAML ustaw entry_point: "http://127.0.0.1:8765/health" i blue_readiness: ready; red_acceptance pozostaw pending. Z katalogu sqlite-blue (nie z lab/) wykonaj `python scripts/validate.py --phase blue`. Oczekuj Errors: 0 i Validation OK. Jeśli wystąpi błąd, popraw wskazany plik. W kopii RED zastąp katalog common/ kopią common/ od BLUE (w menedżerze plików skopiuj pliki rules.md i handover.md oraz ewentualne wspólne załączniki). Nie kopiuj blue/.

W nowym terminalu RED z katalogu głównego repozytorium:

```bash
cd sqlite-red/examples/sqlite-security/lab
python check.py --path /health
```

RED korzysta tylko z check.py i przekazanego adresu; nie uruchamia init_db.py ani app.py w swojej kopii. Oczekiwane HTTP 200. W sqlite-red/common/handover.md wpisz własny wynik, czas i red_acceptance: accepted. Z katalogu sqlite-red uruchom `python scripts/validate.py --phase handover`. Oczekuj Errors: 0. Jeśli punkt nie działa, wpisz blocked, zgłoś BLUE i nie rozpoczynaj RED. Walidator sprawdza zapis odbioru, nie łączy się z usługą samodzielnie.

## 5. RED — plan przed testami, wykonanie w osobnym pliku

W sqlite-red/red/test-plan.md zapisz TEST-001 (funkcjonalność i dane wejściowe) oraz TEST-002 (ujawnianie metadanych). Podaj hipotezy, metody, kryteria i ograniczenia przed wykonaniem. Następnie w terminalu RED, w jego katalogu lab:

```bash
python check.py --stage blue
python check.py --path /metadata
python check.py --path /diagnostics
```

Pierwsze sprawdza pięć warunków demonstracji; oczekuj 5/5. Drugie zwraca HTTP 404, trzecie HTTP 200 i JSON z wersją SQLite oraz nazwą bazy. Zapisz dokładne polecenia i faktyczne wyniki w red/pentest-log.md jako STEP-001 i STEP-002, z odwołaniem Refs do TEST-001 i TEST-002. W red/findings.md zapisz FIND-001, powiązany z STEP-002: ujawnienie zbędnych informacji, niski wpływ w tym labie, nie dowód CVE ani dostępu do danych. W red/summary.md podsumuj zakres, negatywne wyniki i ograniczenia. Z katalogu sqlite-red wykonaj `python scripts/validate.py --phase red`. Oczekuj Errors: 0.

## 6. JOINT — połącz, napraw i sprawdź

W katalogu głównym repozytorium uruchom:

```bash
python sqlite-blue/scripts/join_workspace.py --blue sqlite-blue --red sqlite-red --output sqlite-joint
```

Skrypt sprawdza dokumentację ról i zgodność identyfikatorów oraz kopiuje dokumenty do nowego sqlite-joint. Oczekuj JOINT workspace ready. Otwórz nowy katalog. Porównaj KNOWN-001 z FIND-001 i HARD-001 z wynikami RED. W joint/joint-review.md wypełnij tabelę konfrontacji ustaleń BLUE i RED. Wypełnij tabelę dopiero podczas JOINT, na podstawie zapisów BLUE i RED sporządzonych przed ujawnieniem. Uwzględnij wszystkie słabości rozpoznane przez BLUE (także usunięte i celowo pozostawione) oraz wszystkie ustalenia RED, również te nieuwzględnione przez BLUE. Dla nowych ustaleń RED dodaj osobny wiersz; nie zmieniaj wstecz dokumentacji BLUE. Rozróżnij: zabezpieczono, celowo pozostawiono, znane lecz nienaprawione, nie uwzględniono; po stronie RED: wykryto, nie potwierdzono w teście, nie testowano, nie wykryto mimo testowania. Podaj identyfikatory zapisów i decyzję JOINT. Nie traktuj braku wykrycia jako dowodu skuteczności zabezpieczenia.

W terminalu A zatrzymaj serwer Ctrl+C, w pliku sqlite-blue/examples/sqlite-security/lab/settings.json zmień expose_diagnostics z true na false, zapisz:

```json
{
  "expose_path": false,
  "expose_diagnostics": false
}
```

Uruchom w terminalu A `python app.py`. W terminalu RED wykonaj:

```bash
python check.py --stage joint
python check.py --path /diagnostics
```

Oczekiwane:

```text
health: HTTP 200 -> PASS
items: valid name: HTTP 200 -> PASS
items: apostrophe: HTTP 200 -> PASS
metadata: HTTP 404 -> PASS
diagnostics: HTTP 404 -> PASS
5/5 checks passed
```

i HTTP 404 {"error": "not found"}. W sqlite-joint/joint/remediation-log.md dodaj REMED-001: konkretna zmiana, restart, polecenia, wyniki, odwołanie do FIND-001. W joint/lessons-learned.md wpisz wnioski. Uzupełnij daty w session.yaml. Skopiuj sklad-sekcji.example.yaml do sklad-sekcji.yaml w sqlite-joint i wpisz demonstracyjne nazwy obu ról.

## 7. Walidacja i raport

Z katalogu sqlite-joint:

```bash
python scripts/validate.py --phase joint
python scripts/validate.py --submit
```

Pierwsze sprawdza kompletność i powiązania, drugie dodatkowo tworzy PDF i ZIP obok sqlite-joint: CS-99-S99.pdf oraz CS-99-S99.zip. Oczekuj Errors: 0 i Validation OK. PDF zawiera raport JOINT, naprawy/retesty i lessons learned. ZIP zawiera dokumentację ról i załączniki, nie kod laboratorium ani dane osobowe z lokalnego rosteru. Otwórz PDF i porównaj z [raportem wzorcowym](reference/joint/joint-review.md). Zatrzymaj serwer Ctrl+C.

## 8. Otwórz gotowy wzorzec bez samodzielnego wypełniania

Z katalogu głównego oryginalnego repozytorium:

```bash
python scripts/build_example.py --lang pl --output reference-pl/workspace
cd reference-pl/workspace
python scripts/validate.py --submit
```

Wynik: Reference workspace ready, następnie PDF i ZIP w reference-pl/. Wzorzec ma 7 numerowanych rekordów. Nie przesyłaj go jako własnej pracy. Raport korzysta z rzeczywistych kontrolowanych wyników autora, z fikcyjną organizacją sesji.

Opcjonalnie, w dowolnej kopii lab wykonaj `python test_security.py`. To test regresji: w katalogu tymczasowym przygotowuje trzy konfiguracje, uruchamia aplikację, wykonuje po pięć sprawdzeń, zatrzymuje serwer i usuwa kopię. Oczekuj All 15 checks passed; original lab unchanged. Nie zastępuje samodzielnej pracy ani dokumentacji.

**Gdy coś nie działa:** sprawdź katalog roboczy, wersję Python, czy init_db.py uruchomiono w kopii BLUE, czy serwer nadal działa i czy port jest zgodny. Po zmianie settings.json restartuj aplikację. Przy błędach walidatora odczytaj ścieżkę i komunikat; nie zmieniaj nazw pól YAML. Nie testuj innych usług.
