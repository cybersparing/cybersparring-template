# Rozpoczęcie pracy — krok po kroku

## 0. Przygotuj kopię
W GitHub wybierz Use this template → Create a new repository → Private. Sklonuj własną kopię lub pobierz ZIP i rozpakuj. Nie publikuj dokumentacji BLUE/RED. Zainstaluj Python 3.10+; na Windows w razie potrzeby używaj `py -3` zamiast `python`.

W katalogu z głównym README i scripts/ uruchom:
```bash
python -m pip install -r requirements.txt
python scripts/prepare_workspace.py --lang pl --output blue-work
cd blue-work
```
Pierwsze polecenie instaluje zależności, drugie kopiuje polskie szablony i wspólne skrypty do nowego folderu. Wynik: Workspace ready: .../blue-work. Pracuj w tym folderze. RED robi to samo we własnej prywatnej kopii, z nazwą red-work.

## 1. Inicjalizacja
```bash
python scripts/init_team.py --session CS-01-S02 --name "Night Owls" --role blue --scenario CS-APP-WEB-OWASP-01
```
Podmień ID, nazwę, rolę i scenariusz na przydzielone. Skrypt tworzy identyfikator zespołu, zapisuje metadane w session.yaml i zastępuje CS-XXXX w szablonach. Wynik: Initialized BLUE: ... . Nie uruchamiaj go w katalogu źródłowym. RED używa tego samego CS-ID i swojego --role red. Przy rundach wzajemnych organizator nadaje odrębne ID rund.

## 2. BLUE
Przeczytaj scenariusz i LAB-SETUP. Uzupełnij common/rules.md, blue/environment.md, hardening-log.md, known-vulnerabilities.md, summary.md. Zapisuj polecenia i wyniki. Przygotuj działający cel, sprawdź z innego urządzenia/VM, wykonaj snapshot i wypełnij common/handover.md. Ustaw blue_readiness: ready dopiero po sprawdzeniu.
```bash
python scripts/validate.py --phase blue
```
Wynik: Validation OK, Errors: 0. Popraw błędy. Przekaż RED tylko common/ i punkt wejścia, nie dokumentację BLUE.

## 3. HANDOVER i RED
RED kopiuje wspólne pliki do swojej kopii, sprawdza rzeczywisty punkt wejścia, zapisuje wynik i ustawia red_acceptance: accepted. Jeśli nie działa, blocked i powiadom BLUE/organizatora.
```bash
python scripts/validate.py --phase handover
```
Dopiero po Validation OK rozpocznij RED. Uzupełnij test-plan.md przed testami, pentest-log.md podczas, findings.md i summary.md po testach. Następnie:
```bash
python scripts/validate.py --phase red
```
Wynik: Errors: 0, Validation OK. Zachowaj pierwotne zapisy.

## 4. JOINT
Po zakończeniu obu ról udostępnijcie sobie prywatne kopie w uzgodniony sposób. Z katalogu zawierającego obie kopie (przykładowe nazwy) uruchom:
```bash
python blue-work/scripts/join_workspace.py --blue blue-work --red red-work --output joint-work
cd joint-work
```
Skrypt sprawdza role i sesję, kopiuje zapisy BLUE i RED oraz przyjęte common z RED, tworzy nową kopię JOINT i ustawia oba ID zespołów. Wynik: JOINT workspace ready. Uzupełnij joint/joint-review.md, remediation-log.md i lessons-learned.md oraz rzeczywiste daty w session.yaml. Skopiuj sklad-sekcji.example.yaml jako sklad-sekcji.yaml i wpisz skład obu ról (nazwiska trafią na okładkę PDF; plik YAML nie trafia do ZIP).

## 5. Oddanie
```bash
python scripts/validate.py --submit
```
Skrypt waliduje wszystkie rekordy, obowiązkowy HANDOVER i odnośniki; generuje PDF raportu JOINT i ZIP dokumentacji obok joint-work, np. CS-01-S02.pdf i CS-01-S02.zip. PDF zawiera wspólny przegląd, naprawy/retesty i lessons learned. Sprawdź oba pliki przed przesłaniem. --pack tworzy tylko ZIP; --phase joint tylko sprawdza. Validator nie potwierdza prawdziwości dowodów.

[Struktura plików](STUDENT-GUIDE.md) · [FAQ](FAQ.md) · [Przykład SQLite](examples/sqlite-security/WALKTHROUGH.md)

[Zestawienie skryptów i ich przeznaczenia](README.md#skrypty)
