"""Prepare the completed worked-example workspace for report export."""
import argparse
import shutil
from pathlib import Path
from prepare_workspace import ROOT,prepare

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--lang',choices=('pl','en'),required=True)
    p.add_argument('--output',type=Path,required=True)
    a=p.parse_args()
    dest=prepare(a.lang,a.output)
    shutil.copytree(ROOT/a.lang/'examples/sqlite-security/reference',dest,dirs_exist_ok=True)
    print('Reference workspace ready:',dest)
    print('Next: cd into the workspace and run python scripts/validate.py --submit')
if __name__=='__main__':
    main()
