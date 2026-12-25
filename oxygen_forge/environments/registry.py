"""Filesystem-backed environment asset registry."""
import json
from pathlib import Path

class EnvironmentRegistry:
 def __init__(self, root): self.root=Path(root); self.root.mkdir(parents=True,exist_ok=True)
 def register(self, name, data):
  if not name or Path(name).name != name: raise ValueError("name must be a simple filename stem")
  payload={"name":name,**data}; path=self.root/f"{name}.json"; path.write_text(json.dumps(payload,indent=2)); return path
 def list(self):
  return [json.loads(p.read_text()) for p in sorted(self.root.glob("*.json"))]
 def get(self,name):
  p=self.root/f"{name}.json"
  if not p.exists(): raise KeyError(name)
  return json.loads(p.read_text())
