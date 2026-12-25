import json
from pathlib import Path
def inspect_project(root):
 root=Path(root); errors=[]; warnings=[]; p=root/'project.json'
 if not p.exists(): errors.append('project.json missing')
 else:
  try:
   d=json.loads(p.read_text())
   if d.get('fps')!=60: warnings.append('Target is 60 FPS')
   if not d.get('scenes'): warnings.append('No scenes defined')
  except Exception as x: errors.append(f'Invalid project: {x}')
 if (root/'renders').exists() and not any((root/'renders').iterdir()): warnings.append('Render directory empty')
 return {'ok':not errors,'errors':errors,'warnings':warnings}