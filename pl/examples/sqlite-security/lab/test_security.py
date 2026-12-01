"""Exercise all three configurations in a temporary copy; source files are untouched."""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

def main():
    source=Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        for name in ('init_db.py','app.py','check.py','settings.json'):
            shutil.copy2(source/name,work/name)
        subprocess.run([sys.executable,'init_db.py'],cwd=work,check=True)
        for stage,settings in [('baseline',{'expose_path':True,'expose_diagnostics':True}),('blue',{'expose_path':False,'expose_diagnostics':True}),('joint',{'expose_path':False,'expose_diagnostics':False})]:
            (work/'settings.json').write_text(json.dumps(settings),encoding='utf-8')
            p=subprocess.Popen([sys.executable,'app.py','--port','0'],cwd=work,stdout=subprocess.PIPE,text=True)
            try:
                line=p.stdout.readline().strip()
                if not line.startswith('Ready: http://127.0.0.1:'):
                    raise RuntimeError('Server did not start: '+line)
                port=line.split(':')[-1].split('/')[0]
                print('STAGE',stage,flush=True)
                subprocess.run([sys.executable,'check.py','--stage',stage,'--port',port],cwd=work,check=True)
            finally:
                p.terminate()
                p.wait(timeout=5)
    print('All 15 checks passed; original lab unchanged.')
if __name__=='__main__':
    main()
