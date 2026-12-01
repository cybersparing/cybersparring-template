# CyberSparring

[![Polski](pl/assets/icons/lang-pl.svg)](#polski) [![English (US)](pl/assets/icons/lang-en.svg)](#english-us)

## Polski

[![Polski](pl/assets/icons/lang-pl-active.svg)](#polski) [![English (US)](pl/assets/icons/lang-en.svg)](#english-us)

CyberSparring to projekt edukacyjny poświęcony praktycznej nauce cyberbezpieczeństwa. BLUE zabezpiecza system, RED sprawdza skuteczność zabezpieczeń, a w JOINT obie strony porównują wyniki i wspólnie wyciągają wnioski.

**BLUE → HANDOVER → RED → JOINT**

HANDOVER jest obowiązkowy niezależnie od trybu. Na poziomie 101 skupiamy się na praktyce, nie na rozbudowanej dokumentacji.

[Strona projektu](https://cybersparing.github.io/) · **[Materiały i instrukcje po polsku](pl/README.md)**

### Szybki start

Utwórz prywatne repozytorium przez **Use this template**, sklonuj je lub pobierz i rozpakuj ZIP. W katalogu głównym uruchom:

```bash
python -m pip install -r requirements.txt
python scripts/prepare_workspace.py --lang pl --output blue-work
```

Otwórz przygotowany katalog roboczy i postępuj zgodnie z `START-HERE.md`. Dla RED przygotuj osobną prywatną kopię. Nie edytuj źródłowego szablonu. Skrypty są wspólne; każdy przygotowany katalog roboczy zawiera ich własną kopię.

### Materiały

- [Rozpoczęcie pracy](pl/START-HERE.md)
- [Instrukcja uczestnika](pl/STUDENT-GUIDE.md)
- [Scenariusze](pl/SCENARIO-CATALOG.md)
- [Samouczek SQLite](pl/examples/sqlite-security/README.md)
- [FAQ](pl/FAQ.md)

### Pomóż nam rozwijać CyberSparring

Zgłoś błąd, pytanie lub pomysł przez [GitHub Issues](https://github.com/cybersparing/cybersparring-template/issues). Możesz również samodzielnie poprawić instrukcję, przykład lub inny element projektu i przesłać propozycję zmiany jako **Pull Request (PR)**. Nawet drobna poprawka jest wartościowa.

[Zasady zgłaszania](pl/README.md#pomóż-nam-rozwijać-cybersparring) · [Jak zgłosić zmianę](CONTRIBUTING.md#polski) · [Pull Requests](https://github.com/cybersparing/cybersparring-template/pulls)

Nie publikuj haseł, danych poufnych, prywatnej dokumentacji zespołu ani wyników testów bezpieczeństwa.

### Migracja

Format v0.2 wykorzystuje wspólne dzienniki i opcjonalne załączniki. Sesje rozpoczęte w formacie v0.1 powinny korzystać z dotychczasowych szablonów i skryptów. Nie mieszaj formatów. Materiały dydaktyczne, scenariusze i przykłady znajdują się w katalogach językowych.

---

## English (US)

[![Polski](pl/assets/icons/lang-pl.svg)](#polski) [![English (US)](pl/assets/icons/lang-en-active.svg)](#english-us)

CyberSparring is an educational project focused on practical cybersecurity skills. BLUE secures a system, RED tests the effectiveness of its defenses, and in JOINT both sides compare results and discuss lessons learned.

**BLUE → HANDOVER → RED → JOINT**

HANDOVER is mandatory in every mode. At level 101, the focus is on hands-on practice rather than elaborate documentation.

[Project website](https://cybersparing.github.io/) · **[English learning materials and instructions](en/README.md)**

### Quick start

Create a private repository using **Use this template**, then clone it or download and extract the ZIP. From the repository root, run:

```bash
python -m pip install -r requirements.txt
python scripts/prepare_workspace.py --lang en --output blue-work
```

Open the generated workspace and follow `START-HERE.md`. Prepare a separate private copy for RED. Do not edit the source template. Scripts are shared; each generated workspace contains its own copy.

### Learning materials

- [Getting started](en/START-HERE.md)
- [Student guide](en/STUDENT-GUIDE.md)
- [Scenarios](en/SCENARIO-CATALOG.md)
- [SQLite tutorial](en/examples/sqlite-security/README.md)
- [FAQ](en/FAQ.md)

### Help us improve CyberSparring

Report bugs, ask questions, or suggest ideas through [GitHub Issues](https://github.com/cybersparing/cybersparring-template/issues). You can also fix an instruction, example, or another part of the project and submit your proposed change as a **Pull Request (PR)**. Even a small correction is valuable.

[Issue guidelines](en/README.md#help-us-improve-cybersparring) · [How to contribute](CONTRIBUTING.md#english-us) · [Pull Requests](https://github.com/cybersparing/cybersparring-template/pulls)

Do not publish passwords, confidential information, private team documentation, or security test results.

### Migration

The v0.2 working format uses consolidated logs and optional attachments. Existing v0.1 sessions should keep their original templates and scripts. Do not mix formats. Learning materials, scenarios, and examples are located in the language folders.
