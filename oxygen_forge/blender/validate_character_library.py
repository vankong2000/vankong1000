"""Build and structurally validate selected procedural character presets in Blender."""
import argparse, json, sys
from pathlib import Path
import bpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
from character_factory import build_character
from advanced_rig import build_advanced_rig

library_path = ROOT / "assets" / "characters" / "library.json"
library = json.loads(library_path.read_text())
parser = argparse.ArgumentParser()
parser.add_argument("--character-id", help="Validate only this character while developing the hero.")
cli_args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
args = parser.parse_args(cli_args)
characters = library.get("characters", [])
if args.character_id:
    characters = [spec for spec in characters if spec.get("id") == args.character_id]
    if not characters:
        raise SystemExit(f"OXYGEN_CHARACTER_NOT_FOUND: {args.character_id}")
if not characters:
    raise SystemExit("OXYGEN_CHARACTER_LIBRARY_EMPTY")

results = []
for spec in characters:
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for collection in list(bpy.data.collections):
        if collection.name != "Collection":
            bpy.data.collections.remove(collection)
    built = build_character(spec)
    rig = build_advanced_rig(built["rig"])
    parts = built["parts"]
    eyes = [obj for obj in parts if obj.name == "Eye" or obj.name.startswith("Eye.")]
    fingers = [bone.name for bone in rig.data.bones if bone.name.startswith("finger")]
    thumbs = [bone.name for bone in rig.data.bones if bone.name.startswith("thumb")]
    bad_eyes = [
        {"name": obj.name, "dimensions": [round(float(v), 5) for v in obj.dimensions]}
        for obj in eyes if max(obj.dimensions) > 0.5
    ]
    if len(eyes) != 2:
        raise RuntimeError(f"{spec['id']}: expected two eye whites, found {len(eyes)}")
    if len(fingers) != 8 or len(thumbs) != 2:
        raise RuntimeError(f"{spec['id']}: incomplete articulated hands")
    if bad_eyes:
        raise RuntimeError(f"{spec['id']}: invalid eye geometry {bad_eyes}")
    results.append({
        "id": spec["id"], "name": spec["name"], "parts": len(parts),
        "hair": spec.get("hair"), "outfit": spec.get("outfit"),
        "eyes": len(eyes), "finger_bones": len(fingers), "thumb_bones": len(thumbs),
    })
    print("OXYGEN_CHARACTER_QC", json.dumps(results[-1], sort_keys=True))

out = Path("character_library_qc.json")
out.write_text(json.dumps({"count": len(results), "characters": results}, indent=2))
print("OXYGEN_CHARACTER_QC_OK", len(results), [item["id"] for item in results])
