import json
from pathlib import Path
from datetime import datetime,timezone
from ..core.project import validate_project
from ..qc.checks import inspect_project
STAGES=('asset_prepare','scene_build','animation','render','audio','encode')
def run(project):
 project=Path(project); v=validate_project(project); report={'started':datetime.now(timezone.utc).isoformat(),'stages':[{'name':'validate','ok':v['ok'],'details':v}]}
 if v['ok']:
  report['stages'] += [{'name':s,'ok':False,'status':'blocked','reason':'Requires configured assets and runtime; see docs/ROADMAP.md'} for s in STAGES]
  report['stages'].append({'name':'qc',**inspect_project(project)})
 (project/'reports').mkdir(exist_ok=True); (project/'reports/pipeline.json').write_text(json.dumps(report,indent=2)); return report