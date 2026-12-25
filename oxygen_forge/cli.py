import argparse,json,sys
from pathlib import Path
from .core.project import create_project,validate_project
from .core.doctor import doctor
def main(argv=None):
 p=argparse.ArgumentParser(prog='oxygen-forge'); s=p.add_subparsers(dest='cmd',required=True); s.add_parser('doctor')
 n=s.add_parser('new-project'); n.add_argument('--name',required=True); n.add_argument('--out',default='projects')
 v=s.add_parser('validate'); v.add_argument('project',type=Path); a=p.parse_args(argv)
 if a.cmd=='doctor': r=doctor()
 elif a.cmd=='new-project': r={'created':str(create_project(a.name,Path(a.out)))}
 else: r=validate_project(a.project)
 print(json.dumps(r,indent=2)); return 0 if r.get('ok',True) else 2
if __name__=='__main__': sys.exit(main())