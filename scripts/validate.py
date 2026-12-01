"""Validate CyberSparring records and optionally export the JOINT report."""
import argparse
import re
import sys
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
import yaml

ROOT = Path(__file__).resolve().parents[1]
CS_ID_PATTERN = re.compile(r'CS-(0[1-9]|[1-9][0-9])-S(0[1-9]|[1-9][0-9])')
SCHEMA = 'cybersparring/v0.2'
DOCS = {
 'common/rules.md': ('rules','common'),
 'common/handover.md': ('handover','common'),
 'blue/environment.md': ('environment','blue'),
 'blue/hardening-log.md': ('hardening_log','blue'),
 'blue/known-vulnerabilities.md': ('known_vulnerabilities','blue'),
 'blue/summary.md': ('summary','blue'),
 'red/test-plan.md': ('test_plan','red'),
 'red/pentest-log.md': ('pentest_log','red'),
 'red/findings.md': ('findings','red'),
 'red/summary.md': ('summary','red'),
 'joint/joint-review.md': ('joint_review','joint'),
 'joint/remediation-log.md': ('remediation_log','joint'),
 'joint/lessons-learned.md': ('lessons_learned','joint'),
}
HEADINGS = {'blue/hardening-log.md':'HARD','blue/known-vulnerabilities.md':'KNOWN','red/test-plan.md':'TEST','red/pentest-log.md':'STEP','red/findings.md':'FIND','joint/remediation-log.md':'REMED'}
OPTIONAL_EMPTY = {'blue/known-vulnerabilities.md','red/findings.md','joint/remediation-log.md'}
RECORD = re.compile(r'^## ((?:HARD|KNOWN|TEST|STEP|FIND|REMED)-\d{3})\b',re.M)
REF = re.compile(r'^Refs:\s*(.*)$',re.M)
ID = re.compile(r'\b(?:HARD|KNOWN|TEST|STEP|FIND|REMED)-\d{3}\b')
FORBIDDEN = {'.key','.pem','.p12','.pfx','.kdbx','.ova','.ovf','.vdi','.vmdk','.qcow2','.zip','.pcap','.pcapng','.dump'}

def write_yaml(path,data):
    path.write_text(yaml.safe_dump(data,sort_keys=False,allow_unicode=True),encoding='utf-8')

def read_frontmatter(path):
    text = path.read_text(encoding='utf-8')
    m = re.match(r'\A---\s*\n(.*?)\n---\s*\n',text,re.S)
    if not m:
        raise ValueError('missing YAML frontmatter')
    data = yaml.safe_load(m.group(1))
    if not isinstance(data,dict):
        raise ValueError('frontmatter must be a mapping')
    return data,text[m.end():]

def validate(root,phase):
    errors,warnings,ids,refs = [],[],{},[]
    try:
        session = yaml.safe_load((root/'session.yaml').read_text(encoding='utf-8'))
        if not isinstance(session,dict) or session.get('schema') != SCHEMA:
            raise ValueError('invalid session schema; prepare a new workspace')
    except Exception as exc:
        return {},[str(exc)],[],{}
    sid = session.get('session_id')
    if not isinstance(sid,str) or not CS_ID_PATTERN.fullmatch(sid):
        errors.append('session_id: use assigned CS-NN-SMM')
    if session.get('language') not in ('pl','en'):
        errors.append('language must be pl or en')
    if session.get('mode') not in ('guided','structured','semi-structured','freestyle'):
        errors.append('mode must be a supported scenario mode')
    if not session.get('scenario'):
        errors.append('scenario is required')
    if phase == 'joint' and (not session.get('blue_id') or not session.get('red_id')):
        errors.append('both team IDs required for JOINT')
    groups = {'blue':{'blue','common'},'handover':{'common'},'red':{'red','common'},'joint':{'blue','red','common','joint'}}[phase]
    for rel,(kind,team) in DOCS.items():
        if team not in groups:
            continue
        p = root/rel
        try:
            d,body = read_frontmatter(p)
        except Exception as exc:
            errors.append(f'{rel}: {exc}')
            continue
        if d.get('schema')!=SCHEMA or d.get('type')!=kind or d.get('team')!=team or d.get('session_id')!=sid:
            errors.append(f'{rel}: invalid schema, type, team or session_id')
        if not body.strip() or '[TODO]' in body:
            errors.append(f'{rel}: incomplete; replace [TODO] with actual content')
        found = RECORD.findall(body)
        if rel in HEADINGS:
            if not found and not (rel in OPTIONAL_EMPTY and d.get('no_records') is True):
                errors.append(f'{rel}: add at least one {HEADINGS[rel]}-NNN heading or explicitly set no_records: true where permitted')
            if found and d.get('no_records') is True:
                errors.append(f'{rel}: no_records conflicts with record headings')
            for ident in found:
                if not ident.startswith(HEADINGS[rel]+'-'):
                    errors.append(f'{rel}: wrong record prefix {ident}')
                if ident in ids:
                    errors.append(f'{rel}: duplicate {ident}')
                ids[ident]=rel
        for line in REF.findall(body):
            refs.extend((rel,x) for x in ID.findall(line))
        paths = d.get('artifact_paths',[])
        if not isinstance(paths,list):
            errors.append(f'{rel}: artifact_paths must be a list')
            paths=[]
        paths = paths + re.findall(r'\]\(([^)\s]*artifacts/[^)\s]+)\)',body)
        for link in paths:
            if not isinstance(link,str):
                errors.append(f'{rel}: invalid artifact link')
                continue
            from urllib.parse import unquote
            dest = (p.parent/unquote(link)).resolve()
            if not dest.is_relative_to(root.resolve()) or 'artifacts' not in dest.relative_to(root.resolve()).parts or not dest.is_file():
                errors.append(f'{rel}: missing/invalid artifact: {link}')
            elif dest.suffix.lower() in FORBIDDEN or dest.name.startswith('.env'):
                errors.append(f'{rel}: artifact excluded from submission: {link}')
        if rel=='common/handover.md':
            if not str(d.get('entry_point') or '').strip() or d.get('blue_readiness')!='ready':
                errors.append('HANDOVER BLOCKED: BLUE must verify and record a working entry point')
            if phase in ('handover','red','joint') and d.get('red_acceptance')!='accepted':
                errors.append('HANDOVER BLOCKED: independent RED acceptance required')
    if phase=='joint':
        for rel,ident in refs:
            if ident not in ids:
                errors.append(f'{rel}: unresolved reference {ident}')
    if not session.get('started_at') or not session.get('review_at'):
        warnings.append('Complete actual dates in session.yaml when known.')
    return session,errors,warnings,ids

def pack(root,archive):
    paths=[root/'session.yaml']
    for folder in ('blue','red','common','joint'):
        paths.extend((root/folder).rglob('*'))
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(paths):
            if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root.resolve()):
                continue
            if p.suffix.lower() in FORBIDDEN or p.name.startswith('.env'):
                continue
            z.write(p,arcname=f'{root.name}/{p.relative_to(root).as_posix()}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--phase',choices=('blue','handover','red','joint'),default='joint')
    out=p.add_mutually_exclusive_group()
    out.add_argument('--submit',action='store_true')
    out.add_argument('--pack',action='store_true')
    a=p.parse_args()
    if (ROOT/'pl').is_dir() and (ROOT/'en').is_dir():
        p.error('Run scripts/prepare_workspace.py first, then run the workspace validator.')
    if (a.submit or a.pack) and a.phase!='joint':
        p.error('Export is available only after JOINT.')
    s,errors,warnings,ids=validate(ROOT,a.phase)
    for x in errors: print('ERROR:',x)
    for x in warnings: print('WARNING:',x)
    print(f'Records: {len(ids)} | Errors: {len(errors)} | Warnings: {len(warnings)}')
    if errors: return 1
    if a.submit or a.pack:
        sid=s['session_id']
        try:
            with TemporaryDirectory(dir=ROOT.parent) as tmp:
                stage=Path(tmp)
                archive=stage/(sid+'.zip')
                pack(ROOT,archive)
                if a.submit:
                    from submission import render_report
                    pdf=stage/(sid+'.pdf')
                    render_report(ROOT,s,CS_ID_PATTERN.fullmatch(sid),pdf,read_frontmatter)
                    pdf.replace(ROOT.parent/pdf.name)
                    print('PDF:',ROOT.parent/pdf.name)
                archive.replace(ROOT.parent/archive.name)
                print('ZIP:',ROOT.parent/archive.name)
        except Exception as exc:
            print('ERROR:',exc)
            return 1
    print('Validation OK. Structure only; review technical correctness separately.')
    return 0
if __name__=='__main__':
    sys.exit(main())
