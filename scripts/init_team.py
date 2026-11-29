"""Set up a RED or BLUE copy using the session ID supplied by the organizer."""

import argparse
import uuid
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from validate import CS_ID_PATTERN, ROOT


def replace_text(path, text):
    with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(text)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def load_mapping(path):
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError(f"{path.name}: oczekiwano mapy YAML")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session", required=True)
    parser.add_argument("--name", required=True)
    parser.add_argument("--role", choices=("red", "blue"), required=True)
    parser.add_argument("--scenario", required=True)
    args = parser.parse_args()
    if not CS_ID_PATTERN.fullmatch(args.session):
        parser.error("Podaj CS-ID organizatora w formacie CS-NN-SMM (01–99).")
    if not args.name.strip() or args.name != " ".join(args.name.split()):
        parser.error("Podaj nazwę zespołu bez zbędnych odstępów.")
    if not (ROOT / "scenarios" / f"{args.scenario}.md").is_file() or Path(args.scenario).name != args.scenario:
        parser.error("Podaj identyfikator z katalogu scenariuszy.")

    session_path = ROOT / "session.yaml"
    team_path = ROOT / "team.yaml"
    try:
        session = load_mapping(session_path)
        if session.get("session_id") not in ("CS-XXXX", args.session):
            raise ValueError("Kopia jest przypisana do innej sesji.")
        if session.get("scenario") not in ("[krótki opis ćwiczenia]", args.scenario):
            raise ValueError("Kopia ma już przypisany inny scenariusz.")
        if team_path.exists():
            team = load_mapping(team_path)
            if team.get("role") != args.role or team.get("session_id") != args.session:
                raise ValueError("Zespół jest przypisany do innej roli lub sesji.")
            identity = uuid.UUID(team["id"])
        else:
            identity = uuid.uuid4()
        team_id = f"TEAM-{str(identity).upper()}"
        if session.get("team_id") not in ("TEAM-XX", team_id):
            raise ValueError("Kopia ma już przypisany inny identyfikator zespołu.")
        role_field = f"{args.role}_id"
        if session.get(role_field) not in (f"{args.role.upper()}-XX", team_id):
            raise ValueError("Kopia ma już inny identyfikator dla tej roli.")

        changes = {}
        for folder in ("common", "blue", "red", "joint"):
            for path in (ROOT / folder).rglob("*.md"):
                if path.is_symlink():
                    continue
                original = path.read_text(encoding="utf-8")
                updated = original.replace("CS-XXXX", args.session)
                if updated != original:
                    changes[path] = updated
        team = dict(id=str(identity), name=args.name, role=args.role, session_id=args.session)
        session.update(session_id=args.session, team_id=team_id, scenario=args.scenario)
        session[role_field] = team_id
        # Save the UUID first so a retry after partial initialization can reuse it.
        replace_text(team_path, yaml.safe_dump(team, sort_keys=False, allow_unicode=True))
        replace_text(session_path, yaml.safe_dump(session, sort_keys=False, allow_unicode=True))
        for path, updated in changes.items():
            replace_text(path, updated)
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
        parser.error(str(exc))

    print(f"{args.name}: {team_id} / {args.session}")


if __name__ == "__main__":
    main()
