---
id: CS-SRV-WEB-GENERAL
part: null
level: 1
mode: semi-structured
version: 1.0.0
---
# CS-SRV-WEB-GENERAL — Web Server Security

**Poziom 101.** Uruchom serwer WWW i prostą stronę lub aplikację.

## Obszary do sprawdzenia
- Aktualizacje i zbędne moduły
- Uprawnienia procesu, plików i katalogów
- Dostęp do zasobów i paneli administracyjnych
- HTTP/TLS, nagłówki, błędy i logi

## BLUE
Uruchom cel w izolowanej VM. Dla każdego obszaru sprawdź, czy dotyczy Twojego systemu. Wybierz zabezpieczenia, wykonaj je i sprawdź, czy działają oraz czy system nadal działa. Jeśli obszar nie dotyczy systemu, wpisz krótko N/A i dlaczego. Możesz pozostawić słabość, jeśli organizator pozwala; zapisz ją prywatnie.

## HANDOVER
Przekaż działający adres usługi zgodnie z [HANDOVER](../HANDOVER.md). RED potwierdza dostępność.

## RED
Sprawdź samodzielnie obszary z listy. Zapisz krótki plan, polecenia, wyniki i ustalenia. Nie zakładaj dostępu do prywatnej konfiguracji BLUE.

## JOINT
Porównajcie wyniki, uzgodnijcie naprawy, sprawdźcie je ponownie i zapiszcie wnioski.

## Dokumentacja
Stosuj [instrukcję uczestnika](../STUDENT-GUIDE.md) i [konfigurację laboratorium](../LAB-SETUP.md). Nie wymagamy formalnej analizy ryzyka, CVE ani CVSS. Organizator ustala zakres i terminy. Tylko autoryzowane laboratorium.
