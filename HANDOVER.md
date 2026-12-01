# HANDOVER — odbiór techniczny
BLUE przygotowuje działającą VM, trwałą konfigurację sieci, automatyczny start usług, sprawdza punkt wejścia z innej maszyny i wykonuje snapshot. W [karcie przekazania](common/handover.md) podaje tylko ID celu, IP lub URL i niezbędne dane łączności. Ewentualne tymczasowe dane uwierzytelniające przekazuje odrębnym bezpiecznym kanałem. Nie ujawnia prywatnej dokumentacji, pozostawionych podatności ani flag.

RED niezależnie sprawdza punkt wejścia z faktycznego środowiska testowego. Gdy nie działa, BLUE usuwa problem przed startem RED. Niedostępność początkowa nie jest wynikiem pentestu. Zapisz odbiór i zamroź stan celu oraz dokumentację BLUE do JOINT.

Internal Network i Host-only nie łączą różnych hostów fizycznych. Użyj zatwierdzonego izolowanego wspólnego laboratorium albo bezpiecznie przekaż VM (np. OVA), zaimportuj do izolowanej sieci i ponownie zweryfikuj dostęp. Przekazanie VM może ujawnić jej wnętrze; przestrzegaj modelu black-box. Nie wystawiaj podatnych VM publicznie.

Freestyle nie narzuca listy testów; obowiązują ogólne Rules of Engagement. HANDOVER to odbiór techniczny, nie plan testów.

## Obowiązkowy HANDOVER

**Obowiązkowa bramka we wszystkich scenariuszach i trybach.** RED nie rozpoczyna testów, dopóki BLUE nie przekaże działającego celu, a RED nie potwierdzi łączności. Jeśli celu nie przekazano lub jest niedostępny, oznacz rundę jako BLOCKED, powiadom BLUE i organizatora, a pracę wznów dopiero po skutecznym odbiorze. RED nie odpowiada za wdrożenie ani naprawę celu BLUE.
