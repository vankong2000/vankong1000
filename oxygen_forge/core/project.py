from pathlib import Path
import json,re,shutil

def create_project(name,out):
 safe=re.sub(r'[^A-Za-z0-9_-]+','_',name).strip('_') or 'Untitled'
 root=Path(out)/safe
 for d in ('assets/characters','assets/environments','assets/props','scenes','audio','renders','reports'):
  (root/d).mkdir(parents=True,exist_ok=True)
 data={'schema_version':2,'name':safe,'fps':60,'resolution':[1920,1080],
       'frame_end':10800,'scenes':[],'assets':{'characters':[],'environments':[],'props':[]}}
 hero={'id':'oxygen_hero','name':'OXYGEN Hero','style':'stylized_3d','hair':'spiky','outfit':'hoodie',
       'proportions':{'head':1.08,'body':1.0,'height':1.8},
       'colors':{'skin':'#20B9D8','hair':'#087DAA','clothes':'#17191F'}}
 (root/'assets/characters'/'hero.json').write_text(json.dumps(hero,indent=2))
 data['assets']['characters'].append('assets/characters/hero.json')
 package_root=Path(__file__).resolve().parents[1]
 for source,destination in [
  (package_root/'assets/characters'/'library.json',root/'assets/characters'/'library.json'),
  (package_root/'assets/environments'/'library.json',root/'assets/environments'/'library.json')]:
  if source.exists(): shutil.copy2(source,destination)
 data['assets']['characters'].append('assets/characters/library.json')
 data['assets']['environments'].append('assets/environments/library.json')
 performance={'body_style':'explainer','camera_move':'push_in','environment':'studio','lighting':'cinematic',
              'cues':[{'frame':1,'expression':'confident','viseme':'rest'},
                      {'frame':1620,'expression':'curious','viseme':'E'},
                      {'frame':3240,'expression':'surprised','viseme':'A'},
                      {'frame':4860,'expression':'happy','viseme':'O'},
                      {'frame':6480,'expression':'confident','viseme':'M'},
                      {'frame':8100,'expression':'curious','viseme':'L'},
                      {'frame':10800,'expression':'confident','viseme':'rest'}]}
 (root/'performance.json').write_text(json.dumps(performance,indent=2))
 (root/'project.json').write_text(json.dumps(data,indent=2))
 (root/'story.json').write_text(json.dumps({'title':safe,'logline':'','scenes':[]},indent=2))
 return root

def validate_project(root):
 root=Path(root); f=root/'project.json'; errors=[]
 if not f.exists(): return {'ok':False,'errors':['project.json missing']}
 try: data=json.loads(f.read_text())
 except Exception as exc: return {'ok':False,'errors':[str(exc)]}
 if data.get('fps') not in (24,25,30,48,50,60): errors.append('unsupported fps')
 resolution=data.get('resolution')
 if not isinstance(resolution,list) or len(resolution)!=2 or not all(isinstance(x,int) and x>0 for x in resolution):
  errors.append('resolution must be [width,height]')
 if not isinstance(data.get('scenes'),list): errors.append('scenes must be a list')
 if int(data.get('frame_end',0))<2: errors.append('frame_end must be at least 2')
 if data.get('character_id'):
  library=root/'assets/characters'/'library.json'
  try:
   ids={x.get('id') for x in json.loads(library.read_text()).get('characters',[])}
   if data['character_id'] not in ids: errors.append('unknown character_id: '+str(data['character_id']))
  except Exception as exc: errors.append('character library unavailable: '+str(exc))
 hero=root/'assets/characters/hero.json'
 if hero.exists():
  try:
   spec=json.loads(hero.read_text())
   if spec.get('hair') not in ('spiky','swept','curly','long','cap','bun','short','headphones','wavy','braided'): errors.append('unsupported hero hair style')
   if spec.get('outfit') not in ('hoodie','jacket','shirt','uniform','coat','sports_kit'): errors.append('unsupported hero outfit')
  except Exception as exc: errors.append('invalid hero.json: '+str(exc))
 return {'ok':not errors,'errors':errors,'project':data.get('name'),'fps':data.get('fps'),
         'resolution':resolution,'frame_end':data.get('frame_end')}
