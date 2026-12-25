import argparse,json,sys
from pathlib import Path
from .core.project import create_project,validate_project
from .core.doctor import doctor
from .characters.generator import generate_character
from .characters.library import list_characters
from .audio.lipsync import generate_rhubarb

def main(argv=None):
 p=argparse.ArgumentParser(prog='oxygen-forge'); s=p.add_subparsers(dest='cmd',required=True)
 s.add_parser('doctor')
 s.add_parser('characters',help='List the 70 built-in character presets')
 l=s.add_parser('lipsync',help='Generate audio-aligned mouth cues with Rhubarb Lip Sync'); l.add_argument('audio',type=Path); l.add_argument('--out',type=Path,default=Path('audio/rhubarb.json')); l.add_argument('--dialog',type=Path)
 n=s.add_parser('new-project'); n.add_argument('--name',required=True); n.add_argument('--out',default='projects')
 v=s.add_parser('validate'); v.add_argument('project',type=Path)
 c=s.add_parser('character'); c.add_argument('--seed',type=int,required=True); c.add_argument('--name',default='Hero'); c.add_argument('--out',type=Path,default=Path('character.json'))
 r=s.add_parser('render'); r.add_argument('project',type=Path); r.add_argument('--blender'); r.add_argument('--ffmpeg')
 q=s.add_parser('pipeline'); q.add_argument('project',type=Path)
 a=p.parse_args(argv)
 if a.cmd=='doctor': result=doctor()
 elif a.cmd=='characters': result={'characters':list_characters(),'count':len(list_characters())}
 elif a.cmd=='lipsync':
  a.out.parent.mkdir(parents=True,exist_ok=True); result={'created':str(generate_rhubarb(a.audio,a.out,dialog_file=a.dialog))}
 elif a.cmd=='new-project': result={'created':str(create_project(a.name,Path(a.out)))}
 elif a.cmd=='validate': result=validate_project(a.project)
 elif a.cmd=='character':
  result=generate_character(a.seed,a.name); a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(result,indent=2))
 elif a.cmd=='render':
  from .production.runner import render_project
  result=render_project(a.project,a.blender,a.ffmpeg)
 else:
  from .production.pipeline import run
  result=run(a.project)
 print(json.dumps(result,indent=2)); return 0 if result.get('ok',True) else 2
if __name__=='__main__': sys.exit(main())
