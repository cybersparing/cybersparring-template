---
id: CS-APP-WEB-VULN-HARDENING
taxonomy: [APP, WEB, VULN, HARDENING]
part: null
level: 1
mode: semi-structured
red_mode: freestyle
version: 1.0.0
---
# CS-APP-WEB-VULN-HARDENING — Hardened-DVWA-App

## Cel
Wdróż i utwardź dowolną celowo podatną aplikację WWW (np. DVWA, Juice Shop, WebGoat) w izolowanej VM. Zachowaj funkcjonalność. Scenariusz semi-structured; testy RED freestyle, black-box.

## BLUE
Prywatnie opisz stan początkowy. Wdróż i zweryfikuj uzasadnione zabezpieczenia aplikacji, systemu i usług. Możesz świadomie pozostawić podatności; przed HANDOVER udokumentuj je poufnie z krótkim wyjaśnieniem i propozycją naprawy. Flaga CTF jest opcjonalna. Nie ujawniaj podatności ani flag. Zamroź dokumentację i wykonaj snapshot.

## HANDOVER
Zastosuj [HANDOVER](../HANDOVER.md). Przekaż działający IP lub URL i tylko niezbędne dane łączności. RED samodzielnie potwierdza dostęp przed testami.

## RED
Samodzielnie dobierz rozpoznanie i testy w autoryzowanym izolowanym laboratorium zgodnie z ogólnymi zasadami. Bez narzuconej listy podatności, metod i narzędzi. Zapisz krótki plan, wykonane polecenia, wyniki i ustalenia.

## JOINT
Ujawnij zamrożoną dokumentację BLUE, porównaj wykryte i przeoczone celowo pozostawione podatności oraz nieoczekiwane ustalenia. Oceń zabezpieczenia, uzgodnij poprawki i retesty. Na polecenie organizatora zaprezentuj przebieg grupie.

## Organizacja
Jedna para lub dwie rundy wzajemne: każdy przygotowuje cel i testuje cel partnera. Odrębna prywatna dokumentacja i ID celów dla każdej rundy. Organizator nadaje CS-ID i terminy. Oceniane są rozumowanie, dowody, skuteczność zabezpieczeń i refleksja, nie liczba flag.

Poziom 101: formalna analiza ryzyka, CVE i CVSS nie są wymagane. [Instrukcja uczestnika](../STUDENT-GUIDE.md).
