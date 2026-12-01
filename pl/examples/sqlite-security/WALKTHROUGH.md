# Samouczek

Kod jest wspólny: `examples/sqlite-security/lab` w katalogu głównym repozytorium. Python 3, bez dodatkowych bibliotek. Otwórz dwa terminale na tym samym komputerze. Fazy są profilami demonstracyjnymi, nie automatycznym hardeningiem produkcyjnego SQLite.

## 1. BLUE — stan początkowy
W katalogu lab uruchom `python app.py --phase baseline`. W drugim terminalu otwórz w przeglądarce `http://127.0.0.1:8765/health`, `/metadata` i `/diagnostics` pod tym samym adresem. Zapisz statusy HTTP i dane ujawniane przez aplikację. Zatrzymaj serwer Ctrl+C.
## 2. BLUE — hardening
Uruchom `python app.py --phase blue`. Porównaj profile w app.py: zapytania są parametryzowane od początku, a endpoint metadata zostaje wyłączony. Diagnostics pozostaje celowo dostępny. Uzupełnij HARD-001 i poufny KNOWN-001. Sprawdź również `/items?name=Training%20notebook`.
## 3. HANDOVER
Przekaż tylko URL health i potwierdź gotowość. Drugi terminal lub partner na tym samym komputerze niezależnie otwiera URL. Jeśli brak odpowiedzi, status BLOCKED; nie zaczynaj RED.
## 4. RED
Sprawdź dostępność i funkcjonalność, a następnie dwa demonstracyjne endpointy metadata i diagnostics. Zapisz obserwacje, interpretację, dowody oraz ograniczenia. W tym samouczku punkty sprawdzenia są jawne; w prawdziwym freestyle nie są podawane. Nie testuj innych usług.
## 5. JOINT
Porównaj dokumentację. Zatrzymaj serwer i uruchom `python app.py --phase joint`. Powtórz sprawdzenia. Uzupełnij REMED-001, joint review i lessons learned. Uruchom `python -m unittest -v test_security` w katalogu lab, aby odtworzyć wszystkie oczekiwane wyniki.
## 6. Raport
Z katalogu głównego repozytorium utwórz kopię językową poleceniem `python scripts/prepare_workspace.py --lang pl --output ../sqlite-example`. Skopiuj zawartość reference/ do nowej kopii, nadpisując dokumentację. Zainstaluj requirements.txt i uruchom `python scripts/validate.py --submit` w kopii. Porównaj PDF z dokumentacją JOINT. Nie wysyłaj przykładu jako własnej pracy.
