"""Prepare a blank tutorial role workspace or completed reference workspace."""
import argparse
import shutil
from pathlib import Path
import yaml
from prepare_workspace import ROOT,prepare

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--lang',choices=('pl','en'),required=True)
    p.add_argument('--output',type=Path,required=True)
    p.add_argument('--blank',action='store_true',help='Create a blank tutorial role workspace')
    p.add_argument('--role',choices=('blue','red'))
    a=p.parse_args()
    if a.blank != bool(a.role):
        p.error('Use --blank with --role blue or red; omit both for completed reference.')
    dest=prepare(a.lang,a.output)
    if a.blank:
        path=dest/'session.yaml'
        session=yaml.safe_load(path.read_text(encoding='utf-8'))
        tid='TEAM-DEMO-'+a.role.upper()
        session.update(session_id='CS-99-S99',session_kind='worked-example',role=a.role,team_id=tid,scenario='SQLite Security Worked Example',mode='guided',red_mode='guided',model='white-box')
        session[a.role+'_id']=tid
        path.write_text(yaml.safe_dump(session,sort_keys=False,allow_unicode=True),encoding='utf-8')
        for folder in ('blue','red','common','joint'):
            for f in (dest/folder).glob('*.md'):
                f.write_text(f.read_text(encoding='utf-8').replace('CS-XXXX','CS-99-S99'),encoding='utf-8')
        print('Blank tutorial workspace ready:',dest)
    else:
        shutil.copytree(ROOT/a.lang/'examples/sqlite-security/reference',dest,dirs_exist_ok=True)
        print('Reference workspace ready:',dest)
        print('Next: cd into the workspace and run python scripts/validate.py --submit')
if __name__=='__main__':
    main()
