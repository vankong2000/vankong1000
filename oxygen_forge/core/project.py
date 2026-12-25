from pathlib import Path
import json,re
def create_project(name,out):
 safe=re.sub(r'[^A-Za-z0-9_-]+','_',name).strip('_') or 'Untitled'; root=Path(out)/safe
 for d in ('assets/characters','assets/environments','assets/props','scenes','audio','renders','reports'): (root/d).mkdir(parents=True,exist_ok=True)
 data={'schema_version':1,'name':safe,'fps':60,'resolution':[1920,1080],'frame_end':120,'scenes':[],'assets':{'characters':[],'environments':[],'props':[]}}
 hero={'id':'oxygen_hero','name':'OXYGEN Hero','style':'stylized_3d','hair':'spiky','outfit':'hoodie','proportions':{'head':1.08,'body':1.0,'height':1.8},'colors':{'skin':'#20B9D8','hair':'#087DAA','clothes':'#17191F'}}
 (root/'assets/characters'/'hero.json').write_text(json.dumps(hero,indent=2))
 data['assets']['characters'].append('assets/characters/hero.json')
 (root/'project.json').write_text(json.dumps(data,indent=2)); (root/'story.json').write_text(json.dumps({'title':safe,'logline':'','scenes':[]},indent=2)); return root
def validate_project(root):
 root=Path(root); f=root/'project.json'; e=[]
 if not f.exists(): return {'ok':False,'errors':['project.json missing']}
 try: d=json.loads(f.read_text())
 except Exception as x: return {'ok':False,'errors':[str(x)]}
 if d.get('fps') not in (24,25,30,48,50,60): e.append('unsupported fps')
 r=d.get('resolution')
 if not isinstance(r,list) or len(r)!=2 or not all(isinstance(x,int) and x>0 for x in r): e.append('resolution must be [width,height]')
 if not isinstance(d.get('scenes'),list): e.append('scenes must be a list')
 return {'ok':not e,'errors':e,'project':d.get('name'),'fps':d.get('fps')}