"""Import a Three.js Studio scene JSON into a native OXYGEN Forge project."""
from __future__ import annotations
import json
from pathlib import Path

AGE_MAP={"child":"child","teen":"teen","adult":"adult","elderly":"elderly"}
HAIR_MAP={"spiky":"spiky","curly":"curly","swept":"swept","short":"short","none":"none"}
ENV_MAP={"studio":"studio","sunset":"sunset","night":"night","classroom":"classroom"}

def import_threejs_scene(source, output, *, fps=60, resolution=(1920,1080), frame_end=180):
    source=Path(source).resolve()
    payload=json.loads(source.read_text(encoding="utf-8"))
    if payload.get("format") not in ("oxygen-forge-scene","oxygen-forge-threejs"):
        raise ValueError("Unsupported scene format; expected oxygen-forge-scene")
    chars=payload.get("characters")
    if not isinstance(chars,list) or not chars:
        raise ValueError("Three.js scene must contain at least one character")
    cast=[]
    for i,item in enumerate(chars):
        age=item.get("age","adult")
        if age not in AGE_MAP: raise ValueError(f"characters[{i}].age is invalid: {age}")
        colors=item.get("colors",{})
        body=colors.get("skin",item.get("bodyColor","#24B9D0"))
        hair_color=colors.get("hair",item.get("hairColor","#087FC4"))
        clothes=colors.get("clothes",item.get("outfitColor","#151D2B"))
        hair=item.get("hair", "spiky")
        if hair not in HAIR_MAP: raise ValueError(f"characters[{i}].hair is invalid: {hair}")
        overrides={"name":item.get("name",f"Character {i+1}"),"age_group":age,
                   "hair":HAIR_MAP[hair],"outfit":item.get("outfit","hoodie"),
                   "colors":{"skin":body,"hair":hair_color,"clothes":clothes}}
        pos=item.get("position",[0,0,0])
        if not isinstance(pos,list) or len(pos)!=3: raise ValueError(f"characters[{i}].position must have 3 values")
        cast.append({"character_id":item.get("character_id","oxygen_hero" if i==0 else "oxygen_milo_02"),
                     "location":[float(pos[0]),float(pos[2]),float(-pos[1])],
                     "rotation_z":float(item.get("rotationZ",0)),
                     "overrides":overrides,
                     "performance":{"motion":item.get("motion","idle")}})
    env=payload.get("environment","studio")
    if env not in ENV_MAP: raise ValueError(f"Unsupported environment: {env}")
    root=Path(output).resolve()
    root.mkdir(parents=True,exist_ok=True)
    for d in ("assets/characters","assets/environments","assets/props","scenes","audio","renders","reports"):
        (root/d).mkdir(parents=True,exist_ok=True)
    package=Path(__file__).resolve().parents[1]
    for rel in ("assets/characters/library.json","assets/environments/library.json"):
        src=package/rel
        if src.exists():
            dest=root/rel; dest.parent.mkdir(parents=True,exist_ok=True); dest.write_bytes(src.read_bytes())
    project={"schema_version":2,"name":payload.get("name","ThreeJS-Imported-Scene"),
             "fps":int(fps),"resolution":[int(resolution[0]),int(resolution[1])],
             "frame_end":int(frame_end),"cast":cast,"scenes":[],
             "assets":{"characters":["assets/characters/library.json"],
                       "environments":["assets/environments/library.json"],"props":[]}}
    (root/"project.json").write_text(json.dumps(project,indent=2),encoding="utf-8")
    performance={"body_style":"explainer","camera_move":"push_in",
                 "environment":env,"lighting":"cinematic","camera_target":[0,0,1.3],
                 "cues":[{"frame":1,"expression":"confident","viseme":"rest"}]}
    (root/"performance.json").write_text(json.dumps(performance,indent=2),encoding="utf-8")
    return {"ok":True,"project":str(root),"characters":len(cast),
            "project_file":str(root/"project.json"),
            "next_step":f"oxygen-forge render {root}"}
