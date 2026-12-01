"""Initialize a private BLUE or RED workspace with organizer-assigned IDs."""
import argparse
import uuid
from pathlib import Path
import yaml
from validate import ROOT, CS_ID_PATTERN, read_frontmatter, write_yaml

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--session', required=True)
    p.add_argument('--name', required=True)
    p.add_argument('--role', choices=('red','blue'), required=True)
    p.add_argument('--scenario', required=True)
    a = p.parse_args()
    if not CS_ID_PATTERN.fullmatch(a.session) or not a.name.strip():
        p.error('Use the assigned CS-NN-SMM ID and a non-empty team name.')
    if (ROOT / 'pl').is_dir() or not (ROOT / 'blue' / 'hardening-log.md').is_file():
        p.error('Prepare a language workspace first; run its scripts.')
    if Path(a.scenario).name != a.scenario or not (ROOT / 'scenarios' / (a.scenario+'.md')).is_file():
        p.error('Choose an ID from SCENARIO-CATALOG.md.')
    meta,_ = read_frontmatter(ROOT / 'scenarios' / (a.scenario+'.md'))
    path = ROOT / 'session.yaml'
    s = yaml.safe_load(path.read_text(encoding='utf-8'))
    if s.get('session_id') not in ('CS-XXXX',a.session) or s.get('role') not in (None,a.role) or s.get('scenario') not in (None,a.scenario):
        p.error('Workspace already belongs to a different round, role or scenario.')
    tid = s.get('team_id') or 'TEAM-'+str(uuid.uuid4()).upper()
    s.update(session_id=a.session,role=a.role,team_id=tid,team_name=a.name,scenario=a.scenario,mode=meta.get('mode'),red_mode=meta.get('red_mode') or meta.get('mode'))
    s[a.role+'_id'] = tid
    write_yaml(path,s)
    for folder in ('blue','red','common','joint'):
        for f in (ROOT / folder).rglob('*.md'):
            if not f.is_symlink() and 'artifacts' not in f.parts:
                f.write_text(f.read_text(encoding='utf-8').replace('CS-XXXX',a.session),encoding='utf-8')
    print(f'Initialized {a.role.upper()}: {a.name} / {tid} / {a.session}')
if __name__ == '__main__':
    main()
