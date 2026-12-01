# FAQ — CyberSparring

## Czy aplikacja musi mieć frontend?
Nie. REST API lub inny interfejs wystarczy, jeśli RED może sprawdzić, czy aplikacja odpowiada spoza VM, w izolowanym laboratorium. Nie oznacza to dostępu z Internetu.

## Kiedy należy oddać aplikację?
Aplikacji nie oddaje się jako osobnego produktu, chyba że organizator tego wymaga. BLUE przygotowuje i uruchamia środowisko na wyznaczonym stanowisku przed fazą RED. Obowiązkowy HANDOVER potwierdza dostępność celu. Termin określa harmonogram danej edycji.

## Kiedy należy oddać dokumentację?
Po zakończeniu JOINT, wspólnym omówieniu ustaleń i wyciągnięciu wniosków. Termin i sposób oddania określa organizator.

## Gdzie jest wzór dokumentacji?
W [repozytorium szablonu](https://github.com/cybersparing/cybersparring-template). Użyj opcji Use this template i prywatnej kopii roboczej. Zobacz [instrukcję uczestnika](STUDENT-GUIDE.md) i [przykład SQLite](examples/sqlite-security/README.md).

## Czy system operacyjny VM jest dowolny? Jaki hypervisor?
Wybierz system zgodny z wymaganiami scenariusza oraz dostępnym hypervisorem. W przypadku zajęć z Oracle VirtualBox przygotuj maszynę zgodną z tym środowiskiem. Szczegóły: [LAB-SETUP](LAB-SETUP.md).

## Czy można użyć Dockera wewnątrz VM?
Tak, jeżeli scenariusz na to pozwala. Nie jest to wymagane. Wybierz możliwie proste i przenośne rozwiązanie; dodatkowa warstwa kontenerowa powinna mieć uzasadnienie. BLUE odpowiada za uruchomienie kontenerów, trwałą konfigurację i dostępność usługi spoza VM w izolowanej sieci. Docker w VM nie wymaga z zasady wirtualizacji zagnieżdżonej. RED nie powinien konfigurować ani naprawiać środowiska BLUE.

[HANDOVER](HANDOVER.md) · [Instrukcja uczestnika](STUDENT-GUIDE.md)

## Gdzie mogę zadać pytanie dotyczące CyberSparring?
Najpierw sprawdź FAQ i [istniejące zgłoszenia](https://github.com/cybersparing/cybersparring-template/issues). Jeśli nie ma odpowiedzi, wybierz [New issue → Question](https://github.com/cybersparing/cybersparring-template/issues/new/choose). Możesz pisać po polsku lub angielsku. Nie publikuj prywatnej dokumentacji, haseł ani wyników testów. W sprawach dotyczących konkretnych zajęć lub celu skontaktuj się prywatnie z prowadzącym.
