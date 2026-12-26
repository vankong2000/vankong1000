import argparse,json,sys
from pathlib import Path
from .core.project import create_project,validate_project
from .core.doctor import doctor
from .characters.generator import generate_character
from .characters.library import list_characters
from .audio.lipsync import generate_rhubarb
from .audio.automatic_lipsync import create_automatic_lipsync

def main(argv=None):
 p=argparse.ArgumentParser(prog='oxygen-forge'); s=p.add_subparsers(dest='cmd',required=True)
 s.add_parser('doctor')
 s.add_parser('characters',help='List the 70 built-in character presets')
 l=s.add_parser('lipsync',help='Generate audio-aligned mouth cues with Rhubarb Lip Sync'); l.add_argument('audio',type=Path); l.add_argument('--out',type=Path,default=Path('audio/rhubarb.json')); l.add_argument('--dialog',type=Path)
 la=s.add_parser('lipsync-auto',help='Transcribe speech locally and align mouth cues with Rhubarb'); la.add_argument('audio',type=Path); la.add_argument('--out',type=Path,default=Path('audio/rhubarb.json')); la.add_argument('--model',default='small'); la.add_argument('--language'); la.add_argument('--device',default='cpu'); la.add_argument('--compute-type',default='int8')
 n=s.add_parser('new-project'); n.add_argument('--name',required=True); n.add_argument('--out',default='projects')
 v=s.add_parser('validate'); v.add_argument('project',type=Path)
 c=s.add_parser('character'); c.add_argument('--seed',type=int,required=True); c.add_argument('--name',default='Hero'); c.add_argument('--out',type=Path,default=Path('character.json'))
 r=s.add_parser('render'); r.add_argument('project',type=Path); r.add_argument('--blender'); r.add_argument('--ffmpeg')
 rh=s.add_parser('render-hero-25d',help='Render OXYGEN Hero as layered 2.5D SVG'); rh.add_argument('--out',type=Path,default=Path('renders/oxygen_hero_25d.svg')); rh.add_argument('--width',type=int,default=1200); rh.add_argument('--height',type=int,default=1200)
 r2=s.add_parser('render-2d',help='Render the original six-scene Canvas 2D engine'); r2.add_argument('scene',choices=['speed','rank','bottle','grip','rain','verdict','all']); r2.add_argument('--out',type=Path,default=Path('renders/2d')); r2.add_argument('--width',type=int,default=1920); r2.add_argument('--version',type=int,choices=[1,2,3],default=3); r2.add_argument('--edit',default='{}'); r2.add_argument('--frames',type=int); r2.add_argument('--fps',type=int,choices=[25,30,50,60],default=60)
 t=s.add_parser('timeline-validate',help='Validate and export a hybrid 2D/3D/audio edit timeline'); t.add_argument('timeline',type=Path); t.add_argument('--report',type=Path,default=Path('timeline-report.json'))
 tr=s.add_parser('timeline-render',help='Render a hybrid 2D/3D/audio/SRT edit timeline with FFmpeg'); tr.add_argument('timeline',type=Path); tr.add_argument('--out',type=Path,default=Path('output.mp4')); tr.add_argument('--base-dir',type=Path,default=Path('.')); tr.add_argument('--ffmpeg')
 q=s.add_parser('pipeline'); q.add_argument('project',type=Path)
 ti=s.add_parser('import-threejs',help='Convert a Three.js Studio scene JSON into a Blender-ready OXYGEN project'); ti.add_argument('scene',type=Path); ti.add_argument('--out',type=Path,default=Path('projects/ThreeJS-Scene')); ti.add_argument('--fps',type=int,default=60); ti.add_argument('--frames',type=int,default=180)
 a=p.parse_args(argv)
 if a.cmd=='doctor': result=doctor()
 elif a.cmd=='characters': result={'characters':list_characters(),'count':len(list_characters())}
 elif a.cmd=='lipsync':
  a.out.parent.mkdir(parents=True,exist_ok=True); result={'created':str(generate_rhubarb(a.audio,a.out,dialog_file=a.dialog))}
 elif a.cmd=='lipsync-auto':
  result=create_automatic_lipsync(a.audio,a.out,model_size=a.model,language=a.language,device=a.device,compute_type=a.compute_type)
 elif a.cmd=='new-project': result={'created':str(create_project(a.name,Path(a.out)))}
 elif a.cmd=='validate': result=validate_project(a.project)
 elif a.cmd=='character':
  result=generate_character(a.seed,a.name); a.out.parent.mkdir(parents=True,exist_ok=True); a.out.write_text(json.dumps(result,indent=2))
 elif a.cmd=='render-hero-25d':
  from .characters.renderer25d import render_hero_svg
  result=render_hero_svg(a.out,width=a.width,height=a.height)
 elif a.cmd=='render-2d':
  from .twod.renderer import render_2d
  result=render_2d(a.scene,a.out,width=a.width,version=a.version,edit=json.loads(a.edit),frames=a.frames,fps=a.fps)
 elif a.cmd=='render':
  from .production.runner import render_project
  result=render_project(a.project,a.blender,a.ffmpeg)
 elif a.cmd=='timeline-validate':
  from .production.timeline import load_timeline,write_timeline_report
  result=write_timeline_report(load_timeline(a.timeline),a.report); result['report']=str(a.report)
 elif a.cmd=='timeline-render':
  from .production.timeline import load_timeline,render_timeline
  result=render_timeline(load_timeline(a.timeline),a.out,a.base_dir,a.ffmpeg)
 elif a.cmd=='import-threejs':
  from .integrations.threejs import import_threejs_scene
  result=import_threejs_scene(a.scene,a.out,fps=a.fps,frame_end=a.frames)
 else:
  from .production.pipeline import run
  result=run(a.project)
 print(json.dumps(result,indent=2)); return 0 if result.get('ok',True) else 2
if __name__=='__main__': sys.exit(main())
