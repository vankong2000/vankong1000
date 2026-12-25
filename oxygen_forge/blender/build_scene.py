"""Build an animated OXYGEN scene from project.json and optional performance.json."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE.parent))
sys.path.insert(0,str(HERE.parent/"animation"))
from character_factory import build_character
from characters.library import get_character
from characters.customizer import customize_character
from advanced_rig import build_advanced_rig, animate_face
sys.path.insert(0,str(HERE.parent/"animation"))
from smooth_weights import apply_smooth_weights
from body_performance import animate_body, animate_camera
from motion_library import build_motion, SUPPORTED_MOTIONS
from environment_library import setup_environment
sys.path.insert(0,str(HERE.parent/"audio"))
from lipsync import import_rhubarb_cues

def build(project_file):
    project_file=Path(project_file).resolve(); data=json.loads(project_file.read_text()); root=project_file.parent
    (root/"renders").mkdir(parents=True,exist_ok=True)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    for collection in list(bpy.data.collections):
        if collection.name!="Collection": bpy.data.collections.remove(collection)

    library_file=root/"assets"/"characters"/"library.json"
    if not library_file.exists(): library_file=HERE.parent/"assets"/"characters"/"library.json"
    spec_file=root/"assets"/"characters"/"hero.json"
    perf_file=root/"performance.json"
    perf=json.loads(perf_file.read_text()) if perf_file.exists() else {}
    env_name=perf.get("environment","studio"); light_name=perf.get("lighting","cinematic")

    cast=data.get("cast") or [{
        "character_id":data.get("character_id"),
        "overrides":data.get("character_overrides",{}),
        "location":[0,0,0]
    }]
    built_cast=[]
    for index,member in enumerate(cast):
        if member.get("spec"):
            spec=dict(member["spec"])
        elif member.get("character_id"):
            spec=get_character(member["character_id"],library_file)
        elif index==0 and spec_file.exists():
            spec=json.loads(spec_file.read_text())
        else:
            spec=get_character("oxygen_hero",library_file)
        overrides=dict(member.get("overrides",member.get("character_overrides",{})) or {})
        if index==0 and not overrides:
            overrides=dict(data.get("character_overrides",{}) or {})
        if overrides:
            # Normalize episode-facing aliases to the character customizer API.
            overrides=dict(overrides)
            if overrides.get("age_group") == "elder":
                overrides["age_group"] = "elderly"
            colors=dict(overrides.pop("colors",{}) or {})
            for source_key, target_key in (("body_color","skin"),("skin_color","skin"),
                                           ("hair_color","hair"),("outfit_color","clothes"),
                                           ("clothes_color","clothes")):
                value=overrides.pop(source_key,None)
                if value is not None:
                    colors[target_key]=value
            if colors:
                overrides["colors"]=colors
            spec=customize_character(spec,**overrides)
        built=build_character(spec)
        rig=built["rig"]
        rig.location=member.get("location",[0,0,0])
        rig.rotation_euler.z=float(member.get("rotation_z",0.0))
        build_advanced_rig(rig)
        smooth_weighted=apply_smooth_weights(rig,built["parts"])
        built_cast.append({"built":built,"rig":rig,"member":member,
                           "smooth_weighted":smooth_weighted,"spec":spec})

    setup_environment(env_name,light_name)
    bpy.ops.object.camera_add(location=(3.0,-7.0,2.7))
    cam=bpy.context.object; cam.name="OXYGEN Cinematic Camera"; cam.data.lens=55
    scene=bpy.context.scene; scene.camera=cam
    try: scene.render.engine="BLENDER_EEVEE_NEXT"
    except TypeError: scene.render.engine="BLENDER_EEVEE"
    scene.render.resolution_x=int(data.get("resolution",[1920,1080])[0])
    scene.render.resolution_y=int(data.get("resolution",[1920,1080])[1])
    scene.render.resolution_percentage=100; scene.render.fps=int(data.get("fps",60)); scene.render.fps_base=1.0
    try: scene.eevee.taa_render_samples=int(data.get("render_samples",64))
    except (AttributeError,TypeError): pass
    scene.frame_start=1; scene.frame_end=int(data.get("frame_end",120))
    scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGBA"
    scene.render.filepath=str(root/"renders"/"frame_")
    scene.view_settings.view_transform="AgX"

    rhubarb=root/"audio"/"rhubarb.json"
    if rhubarb.exists():
        perf["cues"]=import_rhubarb_cues(rhubarb,scene.render.fps)
    total_smooth=0; total_face_cues=0; active_motions=[]
    for item in built_cast:
        rig=item["rig"]; built=item["built"]; member=item["member"]
        character_perf=dict(perf)
        character_perf.update(member.get("performance",{}))
        motion_name=character_perf.get("motion")
        if motion_name:
            if motion_name not in SUPPORTED_MOTIONS:
                raise ValueError("Unsupported OXYGEN motion: "+str(motion_name))
            motion_result=build_motion(rig,scene.frame_start,scene.render.fps,motion_name,
                                       cycles=int(character_perf.get("motion_cycles",2)),
                                       intensity=float(character_perf.get("motion_intensity",1.0)))
            scene.frame_end=max(scene.frame_end,motion_result["end"])
            active_motions.append(motion_name)
        else:
            animate_body(rig,scene.frame_start,scene.frame_end,
                         character_perf.get("body_style","explainer"))
        total_face_cues+=animate_face(scene,rig,built["parts"],character_perf)
        total_smooth+=item["smooth_weighted"]

    camera_target=Vector(perf.get("camera_target",[0,0,1.38]))
    animate_camera(cam,camera_target,scene.frame_start,scene.frame_end,
                   perf.get("camera_move","push_in"))
    scene["oxygen_environment"]=env_name; scene["oxygen_lighting"]=light_name
    scene["oxygen_cast_count"]=len(built_cast)
    scene["oxygen_motion"]=",".join(active_motions) if active_motions else "body_performance"
    scene["oxygen_face_cues"]=total_face_cues
    scene["oxygen_smooth_weighted_meshes"]=total_smooth
    scene["oxygen_output_profile"]="1080p_60fps" if (scene.render.resolution_x,scene.render.resolution_y,scene.render.fps)==(1920,1080,60) else "custom"
    scene.frame_set(scene.frame_start)

    # Emit a geometry/material audit before rendering for traceable visual QC.
    bpy.context.view_layer.update()
    geometry_audit=[]
    for obj in sorted(scene.objects, key=lambda item: item.name):
        if obj.type in {"MESH", "CURVE"}:
            materials=[m.name for m in obj.data.materials if m]
            record={
                "name":obj.name,"type":obj.type,
                "dimensions":[round(float(v),5) for v in obj.dimensions],
                "location":[round(float(v),5) for v in obj.matrix_world.translation],
                "materials":materials,
            }
            geometry_audit.append(record)
            print("OXYGEN_OBJECT_AUDIT",json.dumps(record,sort_keys=True))
    audit_path=root/"reports"/"geometry_audit.json"
    audit_path.parent.mkdir(parents=True,exist_ok=True)
    audit_path.write_text(json.dumps(geometry_audit,indent=2))
    stretched_eyes=[item for item in geometry_audit
                    if item["name"].startswith("Eye") and max(item["dimensions"])>0.5]
    if stretched_eyes:
        raise RuntimeError("OXYGEN_VISUAL_QC_FAILED: stretched eye geometry: "+json.dumps(stretched_eyes))
    bpy.ops.render.render(animation=True)

if __name__=="__main__":
    args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if not args: raise SystemExit("project.json path required")
    build(args[0])
