from pathlib import Path
import json
from .generator import generate_character
def save_character(seed,library,name='Character'):
 p=Path(library); p.mkdir(parents=True,exist_ok=True); d=generate_character(seed,name); f=p/(d['id']+'.json'); f.write_text(json.dumps(d,indent=2)); return f