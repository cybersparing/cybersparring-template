"""Combine completed role workspaces into a new JOINT workspace."""
import argparse
import shutil
from pathlib import Path
from validate import validate, write_yaml, read_frontmatter

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('blue','red','output'):
        p.add_argument('--'+name,type=Path,required=True)
    a=p.parse_args()
    b,r,o=(x.resolve() for x in (a.blue,a.red,a.output))
    if o.exists() or o.is_relative_to(b) or o.is_relative_to(r) or b==r:
        p.error('Use separate BLUE, RED and new JOINT folders.')
    bs,be,_,_=validate(b,'blue')
    rs,re,_,_=validate(r,'red')
    if be or re:
        p.error('Role validation failed: '+'; '.join(be+re))
    if bs.get('role')!='blue' or rs.get('role')!='red' or any(bs.get(k)!=rs.get(k) for k in ('session_id','scenario','language','mode','red_mode','model')):
        p.error('Role/session/scenario/language mismatch.')
    bh,_=read_frontmatter(b/'common/handover.md')
    rh,_=read_frontmatter(r/'common/handover.md')
    if bh.get('entry_point')!=rh.get('entry_point'):
        p.error('Handover entry points differ.')
    o.mkdir(parents=True)
    for name in ('blue','joint','scripts','assets','scenarios','examples'):
        if (b/name).is_dir():
            shutil.copytree(b/name,o/name,ignore=shutil.ignore_patterns('.git','__pycache__','.env*'))
    for name in ('red','common'):
        shutil.copytree(r/name,o/name)
    for f in b.iterdir():
        if f.is_file() and (f.suffix=='.md' or f.name in ('requirements.txt','sklad-sekcji.example.yaml','.gitignore')):
            shutil.copy2(f,o/f.name)
    bs.update(role='joint',blue_id=bs['blue_id'],red_id=rs['red_id'])
    write_yaml(o/'session.yaml',bs)
    print('JOINT workspace ready:',o)
if __name__=='__main__':
    main()
