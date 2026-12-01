"""Create a standalone language-specific workspace from the template."""
import argparse
import shutil
from pathlib import Path
import yaml
ROOT = Path(__file__).resolve().parents[1]

def prepare(lang, output):
    dest = Path(output).resolve()
    if dest.exists() or any(dest.is_relative_to(ROOT / n) for n in ('pl','en','scripts','assets')):
        raise ValueError('Choose a new workspace folder, outside source folders.')
    source = ROOT / lang
    if not source.is_dir():
        raise ValueError('Run this script from the original bilingual template.')
    shutil.copytree(source, dest)
    for folder in ('assets','scripts'):
        shutil.copytree(ROOT / folder, dest / folder, dirs_exist_ok=True, ignore=shutil.ignore_patterns('__pycache__'))
    for name in ('session.yaml','requirements.txt','sklad-sekcji.example.yaml','.gitignore'):
        shutil.copy2(ROOT / name, dest / name)
    session = yaml.safe_load((dest / 'session.yaml').read_text(encoding='utf-8'))
    session['language'] = lang
    (dest / 'session.yaml').write_text(yaml.safe_dump(session, sort_keys=False, allow_unicode=True), encoding='utf-8')
    return dest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--lang', choices=('pl','en'), required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    try:
        print('Workspace ready:', prepare(a.lang, a.output))
    except (OSError, ValueError) as exc:
        p.error(str(exc))
if __name__ == '__main__':
    main()
