# CyberSparring — instrukcja uczestnika

CyberSparring to praktyczna metodyka rozwijania kompetencji cyberbezpieczeństwa przez współpracę dwóch uzupełniających się perspektyw BLUE (ochrona), RED (weryfikacja bezpieczeństwa) i JOINT (wspólna analiza). Role RED i BLUE nie są związane z płcią, tożsamością ani podziałem na dobrych i złych hakerów. Uczestnicy są partnerami. Celem jest poprawa bezpieczeństwa i zdobywanie doświadczenia, nie wyłonienie zwycięzcy.

## 1. Przebieg sparingu

```mermaid
flowchart TD
 A[Utwórz prywatne repozytorium] --> B[Wybierz nazwę i zainicjalizuj zespół]
 B --> C[Przeczytaj scenariusz i przygotuj laboratorium]
 C --> D[BLUE: przygotowanie i utwardzanie]
 D --> E[Udostępnienie celu w uzgodnionym zakresie]
 E --> F[RED: niezależna weryfikacja]
 F --> G[JOINT: porównanie wyników i rekomendacje]
 G --> H[Walidacja i eksport dokumentacji]
 H --> I[Przekazanie pracy]
```

Kolejność może zostać zmodyfikowana przez scenariusz. Dokumentacja BLUE i RED pozostaje rozdzielona do etapu JOINT, z wyjątkiem uzgodnionych informacji niezbędnych do przeprowadzenia testów.

## 2. Rozpoczęcie pracy

1. Utwórz zespół zgodnie ze scenariuszem i wybierz jego nazwę.
2. Utwórz prywatne repozytorium z właściwego szablonu GitHub (`Use this template`). Nie twórz publicznego forka.
3. Sklonuj repozytorium. Uruchom skrypt inicjalizacyjny zgodnie z README szablonu, podając nazwę zespołu, przydzieloną rolę, wspólny identyfikator sesji i identyfikator scenariusza. Skład sekcji wpisz dopiero w lokalnym pliku `sklad-sekcji.yaml` zgodnie z [instrukcją oddawania](README.md#wspólny-przegląd-i-oddanie). Identyfikator zespołu powinien zostać wygenerowany automatycznie. Możesz też uzupełnić dane ręcznie zgodnie z README.
4. Zapoznaj się ze scenariuszem, zakresem upoważnienia i [instrukcją laboratorium](LAB-SETUP.md).
5. Przygotuj środowisko i dokumentację.

Nie wymyślaj samodzielnie identyfikatora wydarzenia, sekcji ani sparingu. Są to metadane organizacyjne, nie zadanie dydaktyczne.

## 3. Dokumentacja

| Katalog | Przeznaczenie |
|---|---|
| `common/` | Informacje organizacyjne, uzgodniony zakres, dane dostępowe do laboratorium bez sekretów |
| `blue/` | Analiza, decyzje i wyniki BLUE |
| `red/` | Hipotezy, testy i wyniki RED |
| `joint/` | Wspólne ustalenia i rekomendacje |

Dokumentację prowadź w Markdown, np. w Obsidianie lub VS Code. Zachowaj strukturę właściwego szablonu. Repozytoria BLUE i RED muszą mieć osobną kontrolę dostępu; sam podział katalogów nie zapewnia poufności. Organizator określa sposób połączenia dokumentacji na etapie JOINT.

## 4. BLUE — przygotowanie i ochrona

- Opisz system, jego przeznaczenie, komponenty i powierzchnię ataku.
- Przeanalizuj wymagania scenariusza oraz istniejące zabezpieczenia.
- Wprowadź uzasadnione zmiany i sprawdź ich skuteczność, zachowując wymagane funkcje systemu.
- Udokumentuj stan początkowy, decyzje, zmiany, dowody i ograniczenia.
- Jeśli scenariusz pozwala na świadome pozostawienie słabości, opisz ją, skutki i możliwe zabezpieczenie w poufnej dokumentacji BLUE. Nie wprowadzaj celowo podatności bez zgody organizatora.

## 5. RED — niezależna weryfikacja

- Zapoznaj się z zakresem testów i udostępnionym systemem.
- Zaplanuj i przeprowadź dozwolone testy, dokumentując metodę, zakres i wyniki.
- Rozróżniaj hipotezy, potencjalne słabości i potwierdzone ustalenia.
- Oceń konsekwencje i zaproponuj zabezpieczenia.

Brak wykrytych podatności jest dopuszczalnym wynikiem, jeśli zakres i ograniczenia weryfikacji zostały udokumentowane.

## 6. JOINT — podsumowanie

Porównaj wyniki BLUE i RED, omów rozbieżności, oceń skuteczność zabezpieczeń, ustal rekomendacje i wnioski (lessons learned). Nie jest to rywalizacja punktowa. Nie ukrywaj błędów ani nie przypisuj winy uczestnikom.

## 7. Zasady dokumentowania

Dla każdego istotnego wymagania podaj: przedmiot analizy, metodę, wynik, dowód, wniosek i ewentualne ograniczenia. Jeżeli wymaganie nie dotyczy systemu, oznacz je jako N/A i uzasadnij. Jeżeli nie udało się go zweryfikować, oznacz jako nieweryfikowane. Nie utożsamiaj braku dowodów podatności z dowodem jej braku.

## 8. Samodzielność i konsultacje

Dobór narzędzi, metod i rozwiązań jest częścią zadania. Możesz korzystać z dokumentacji, materiałów edukacyjnych i AI, ale odpowiadasz za poprawność i rozumienie wyników. Nie musisz uzyskiwać akceptacji każdej decyzji technicznej mieszczącej się w zakresie upoważnienia.

Przed zgłoszeniem pytania przeczytaj scenariusz i instrukcje. Podaj konkretny problem, podjęte próby i kwestię wymagającą wyjaśnienia. Pytania dotyczące dopuszczalności testów wyjaśnij przed ich wykonaniem.

## 9. Bezpieczeństwo i Disclosure

Testuj wyłącznie wyraźnie upoważnione cele w uzgodnionym zakresie. Nie testuj hosta, infrastruktury uczelni, innych zespołów ani usług publicznych bez osobnego upoważnienia. Nie wykonuj testów destrukcyjnych ani zakłócających dostępność bez wyraźnej zgody. Używaj danych syntetycznych. Nie publikuj podatnych maszyn, sekretów ani wyników bez zgody. Zgłaszaj ustalenia w uzgodnionym kanale zgodnie z Responsible Disclosure.

## 10. Zakończenie

Uzupełnij wymagane pliki, uruchom dostępny walidator, popraw błędy i przygotuj pakiet zgodnie z instrukcją konkretnej wersji szablonu. Przekaż pracę w sposób i terminie określonym przez organizatora. Nie przesyłaj dokumentacji do źródłowego repozytorium szablonu przez Pull Request.

---
*CyberSparring — Learn. Challenge. Defend. Improve.*

## Obowiązkowy HANDOVER

**Obowiązkowa bramka we wszystkich scenariuszach i trybach.** RED nie rozpoczyna testów, dopóki BLUE nie przekaże działającego celu, a RED nie potwierdzi łączności. Jeśli celu nie przekazano lub jest niedostępny, oznacz rundę jako BLOCKED, powiadom BLUE i organizatora, a pracę wznów dopiero po skutecznym odbiorze. RED nie odpowiada za wdrożenie ani naprawę celu BLUE.


[FAQ](FAQ.md)
