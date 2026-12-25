"""Read and validate the curated procedural character preset library."""
import json
from pathlib import Path
DEFAULT_LIBRARY=Path(__file__).resolve().parents[1]/"assets"/"characters"/"library.json"
def load_library(path=None):
 source=Path(path) if path else DEFAULT_LIBRARY
 data=json.loads(source.read_text()); items=data.get("characters",[])
 ids=[item.get("id") for item in items]
 if len(ids)!=len(set(ids)): raise ValueError("Character preset IDs must be unique")
 return data
def get_character(character_id,path=None):
 for item in load_library(path).get("characters",[]):
  if item.get("id")==character_id: return item
 raise KeyError("Unknown OXYGEN character preset: "+character_id)
def list_characters(path=None):
 return [{"id":x["id"],"name":x["name"]} for x in load_library(path).get("characters",[])]
