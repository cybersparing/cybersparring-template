---
id: CS-APP-WEB-OWASP-02
taxonomy:
- APP
- WEB
- OWASP
part: 2
level: null
mode: semi-structured
version: 1.0.0
---

# CS-APP-WEB-OWASP-02 — Web Application Security II

**Poziom:** nieokreślony · **Tryb:** semi-structured · **Źródło:** OWASP Top 10:2025 · **Wersja scenariusza:** 1.0

## Cel

Analiza i poprawa bezpieczeństwa własnej aplikacji WWW w zakresie pięciu kategorii ryzyka OWASP Top 10.

## Środowisko

Wykorzystaj wcześniej zrealizowany projekt aplikacji WWW. Uruchom go w VM BLUE, zapewnij dostęp do usługi z drugiej VM lub z hosta w wariancie Host-only. Używaj danych testowych.

Zalecana jest kontynuacja pracy nad aplikacją z CS-APP-WEB-OWASP-01, z zachowaniem wcześniej wdrożonych zabezpieczeń.

## Zakres analizy

- A06:2025 — Insecure Design
- A07:2025 — Authentication Failures
- A08:2025 — Software or Data Integrity Failures
- A09:2025 — Security Logging and Alerting Failures
- A10:2025 — Mishandling of Exceptional Conditions

Źródło: [OWASP Top 10:2025](https://top10.owasp.org/2025/). Kategorie ryzyka mogą obejmować wiele konkretnych podatności.

## Zasady wspólne

Obowiązują [instrukcja uczestnika](../STUDENT-GUIDE.md) i [standard laboratorium](../LAB-SETUP.md). Zakres testów obejmuje wyłącznie uzgodnione maszyny i usługi. Bez testów destrukcyjnych, zakłócania dostępności i działań poza laboratorium. Organizator ustala harmonogram i sposób oddania pracy.

## BLUE

Dla każdej z wymienionych kategorii ustal, czy dotyczy aplikacji, przeanalizuj jej aktualny stan, zaprojektuj i wprowadź adekwatne zabezpieczenia oraz sprawdź ich skuteczność. W razie potrzeby uwzględnij konfigurację systemu i usług. Zachowaj funkcjonalność aplikacji. Możesz świadomie pozostawić słabość do odnalezienia, jeśli organizator dopuszcza to w izolowanym laboratorium; udokumentuj ją poufnie wraz z możliwym sposobem usunięcia. Nie ma obowiązku tworzenia podatności.

## RED

Niezależnie zweryfikuj bezpieczeństwo udostępnionej aplikacji w zakresie wymienionych kategorii, bez dostępu do poufnej dokumentacji BLUE. Udokumentuj potwierdzone ustalenia, zakres i ograniczenia testów oraz rekomendacje.

## JOINT — podsumowanie

Porównaj ustalenia, wskaż rozbieżności, skuteczność zabezpieczeń, pozostałe ryzyko oraz rekomendacje.

## Rezultaty

- `common/`: opis środowiska, zakres i wymagane funkcje.
- `blue/`: analiza każdego obszaru, stan przed i po zmianach, uzasadnienia oraz dowody weryfikacji.
- `red/`: zakres, metody, wyniki, dowody i ograniczenia niezależnej weryfikacji.
- `joint/`: wspólne ustalenia i rekomendacje.

Brak zastosowania danego wymagania (N/A) wymaga uzasadnienia. Brak potwierdzenia wyniku należy oznaczyć jako nieweryfikowane. Nie trzeba stosować konkretnego narzędzia, jeśli scenariusz tego nie wymaga.

## Przykładowe zastosowanie dydaktyczne

Cykl grudzień–styczeń: ten scenariusz realizowany jest w miesiącu: **styczeń**. Termin konkretnej edycji ustala organizator.
