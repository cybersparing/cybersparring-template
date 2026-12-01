# CyberSparring

**[Polski](pl/README.md) | [English](en/README.md)**

CyberSparring to praktyczne ćwiczenia cyberbezpieczeństwa: BLUE zabezpiecza, HANDOVER potwierdza dostępność, RED testuje, JOINT analizuje wyniki.

CyberSparring is a practical cybersecurity exercise: BLUE defends, HANDOVER confirms availability, RED tests, JOINT reviews results.

[Strona projektu / Project website](https://cybersparring.eu/)

## Przygotowanie kopii / Prepare a workspace

```bash
python scripts/prepare_workspace.py --lang en --output ../my-sparring
```

Użyj --lang pl dla polskiej wersji. / Use --lang en for English. Open the new directory in your editor or Obsidian. Each role needs a private copy. Existing root paths remain for compatibility.

## HANDOVER — obowiązkowy / mandatory

**Obowiązkowa bramka we wszystkich scenariuszach i trybach.** RED nie rozpoczyna testów, dopóki BLUE nie przekaże działającego celu, a RED nie potwierdzi łączności. Jeśli celu nie przekazano lub jest niedostępny, oznacz rundę jako BLOCKED, powiadom BLUE i organizatora, a pracę wznów dopiero po skutecznym odbiorze. RED nie odpowiada za wdrożenie ani naprawę celu BLUE.

**Mandatory in every scenario and mode.** No RED testing before successful technical acceptance; missing or unreachable targets block the round.

## Worked example / Samouczek
[Polski](pl/examples/sqlite-security/README.md) | [English](en/examples/sqlite-security/README.md) | [Shared lab code](examples/sqlite-security/lab)
