---
id: CS-SRV-WEB-GENERAL
taxonomy:
- SRV
- WEB
- GENERAL
part: null
level: null
mode: semi-structured
version: 1.0.0
---

# CS-SRV-WEB-GENERAL — Web Server Security

**Poziom:** nieokreślony · **Tryb:** semi-structured · **Wersja scenariusza:** 1.0

## Cel

Ograniczenie powierzchni ataku serwera WWW i jego stosu wdrożeniowego przy zachowaniu dostępności wymaganej usługi.

## Środowisko

Uruchom serwer WWW w VM BLUE. Wybierz technologię, np. Apache HTTP Server, Nginx lub stos aplikacyjny Python z serwerem WSGI. Udostępnij prostą stronę lub aplikację testową.

## Zakres analizy

- Inwentaryzacja komponentów, wersji, modułów i portów
- Aktualizacje oraz zbędne funkcje i usługi
- Uprawnienia procesu serwera, plików i katalogów
- Konfiguracja udostępnianych zasobów, katalogów i plików konfiguracyjnych
- Ochrona interfejsów administracyjnych i komunikacji z backendem, jeżeli występują
- TLS i konfiguracja HTTP, w tym adekwatne nagłówki bezpieczeństwa
- Obsługa błędów, ograniczenia żądań i logowanie zdarzeń

## Zasady wspólne

Obowiązują [instrukcja uczestnika](../STUDENT-GUIDE.md) i [standard laboratorium](../LAB-SETUP.md). Zakres testów obejmuje wyłącznie uzgodnione maszyny i usługi. Bez testów destrukcyjnych, zakłócania dostępności i działań poza laboratorium. Organizator ustala harmonogram i sposób oddania pracy.

## BLUE

Zapisz stan początkowy i wymagane funkcje. Przeanalizuj każdy obszar, wybierz uzasadnione zabezpieczenia, wdroż je i zweryfikuj zarówno bezpieczeństwo, jak i zachowanie funkcjonalności. Zapisz zmiany i sposób ich cofnięcia. Nie stosuj mechanicznie wszystkich zaleceń bez uwzględnienia przeznaczenia serwera.

## RED

Niezależnie zweryfikuj uzgodnioną powierzchnię ataku i skuteczność zabezpieczeń możliwych do oceny przy przydzielonym dostępie. Nie zakładaj dostępu administracyjnego. Jeżeli ocena wymaga wglądu w konfigurację, odnotuj ograniczenie lub uzgodnij kontrolowany przegląd konfiguracji w fazie JOINT.

## JOINT — podsumowanie

Porównaj ustalenia, wskaż rozbieżności, skuteczność zabezpieczeń, pozostałe ryzyko oraz rekomendacje.

## Rezultaty

- `common/`: opis środowiska, zakres i wymagane funkcje.
- `blue/`: analiza każdego obszaru, stan przed i po zmianach, uzasadnienia oraz dowody weryfikacji.
- `red/`: zakres, metody, wyniki, dowody i ograniczenia niezależnej weryfikacji.
- `joint/`: wspólne ustalenia i rekomendacje.

Brak zastosowania danego wymagania (N/A) wymaga uzasadnienia. Brak potwierdzenia wyniku należy oznaczyć jako nieweryfikowane. Nie trzeba stosować konkretnego narzędzia, jeśli scenariusz tego nie wymaga.

## Materiały referencyjne

- Dokumentacja wybranej dystrybucji i komponentów.
- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks) — dobierz zalecenia do wersji i zastosowania systemu; dostęp może wymagać rejestracji.
- [OWASP Secure Headers Project](https://owasp.org/www-project-secure-headers/)
