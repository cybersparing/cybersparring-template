# CyberSparring

[![Polski](pl/assets/icons/lang-pl.svg)](pl/README.md) [![English (US)](pl/assets/icons/lang-en.svg)](en/README.md)

Praktyczne ćwiczenia cyberbezpieczeństwa / Practical cybersecurity exercises.

**BLUE → HANDOVER → RED → JOINT**

HANDOVER jest obowiązkowy niezależnie od trybu. / HANDOVER is mandatory in every mode.

[CyberSparring website](https://cybersparring.eu/)

## Szybki start / Quick start

Create a private copy using **Use this template**, clone it or download the ZIP, then from its root:

```bash
python -m pip install -r requirements.txt
python scripts/prepare_workspace.py --lang pl --output blue-work
```

Wybierz `--lang en` dla wersji angielskiej. / Choose `--lang en` for English. Open the generated workspace and follow its START-HERE.md. For RED choose a separate private copy. Do not edit the source template. Scripts are shared; each generated workspace contains a standalone copy.

## Samouczek / Worked example

[PL — SQLite](pl/examples/sqlite-security/README.md) | [EN-US — SQLite](en/examples/sqlite-security/README.md)

## Migracja / Migration
The v0.2 working format uses consolidated logs and optional artifacts. Existing v0.1 sessions should keep their original template and scripts; do not mix the formats. All learning materials, including scenarios and examples, are in the language folders. / Wszystkie materiały dydaktyczne, w tym scenariusze i przykłady, znajdują się w katalogach językowych.

## Uwagi i pomysły / Feedback and ideas

Pomóż nam rozwijać CyberSparring! / Help us improve CyberSparring!

[GitHub Issues](https://github.com/cybersparing/cybersparring-template/issues) · [Zasady zgłaszania (PL)](pl/README.md#pomóż-nam-rozwijać-cybersparring) · [Contribution guidelines (EN)](en/README.md#help-us-improve-cybersparring)

Nie publikuj danych poufnych ani wyników testów. / Do not publish confidential information or security test results.

## Współtworzenie projektu / Contributing

Nie musisz ograniczać się do zgłaszania błędów. Możesz samodzielnie poprawić instrukcję, przykład lub inny element projektu i przesłać propozycję zmiany jako **Pull Request (PR)**. Nawet drobna poprawka jest wartościowa.

You can do more than report bugs. Fix an instruction, example or another part of the project and submit your proposed change as a **Pull Request (PR)**. Even a small correction is valuable.

[Jak zgłosić zmianę (PL)](CONTRIBUTING.md#polski) · [How to contribute (EN-US)](CONTRIBUTING.md#english-us) · [Pull Requests](https://github.com/cybersparing/cybersparring-template/pulls)
