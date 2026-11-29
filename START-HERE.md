# CyberSparring — rozpoczęcie pracy

RED i BLUE to równorzędni partnerzy. Role nie zależą od płci.

1. Wybierzcie nazwę zespołu. Utwórzcie osobną prywatną kopię szablonu dla każdej roli.
2. Odczytajcie identyfikator sesji i scenariusz podany przez organizatora (nie wymyślajcie numeru sekcji).
3. Zainstalujcie zależności i uruchomcie inicjalizację, np.:

```bash
python -m pip install -r requirements.txt
python scripts/init_team.py --session CS-01-S02 --name "Night Owls" --role blue --scenario CS-APP-WEB-OWASP-01
```

Zastąpcie przykładowe wartości własną nazwą, przydziałem i danymi organizatora. Skrypt zachowuje identyfikator zespołu przy ponownym uruchomieniu. W nazwie zespołu użyj pseudonimu bez danych osobowych. Skład sekcji uzupełnij w lokalnym pliku `sklad-sekcji.yaml` przed oddaniem. `session_id` jest wspólny dla obu stron, `team_id` jest odrębny. Podczas JOINT uzgodnijcie wartości `red_id` i `blue_id` w wspólnej kopii. Uzupełnijcie pozostałe pola `session.yaml` według README i instrukcji oddawania. Dotychczasowa procedura `python scripts/validate.py --submit` pozostaje bez zmian.

- [Instrukcja uczestnika](STUDENT-GUIDE.md)
- [Laboratorium](LAB-SETUP.md)
- [Scenariusze](SCENARIO-CATALOG.md)
- [Zasady](RULES.md)

- [RED](RED.md) · [JOINT](JOINT.md) · [BLUE](BLUE.md)
- [Szablon i instrukcja oddawania](README.md) · [Strona CyberSparring](https://cybersparring.eu/)
