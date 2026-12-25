"""Build and render a complete project scene. Invoked by production.runner inside Blender."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
# Blender's embedded Python does not always prepend the executing script directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from character_factory import build_character

def material(name,color,roughness=.75):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.roughness=roughness
    return m

def build(project_file):
    project_file=Path(project_file).resolve()
    data=json.loads(project_file.read_text())
    root=project_file.parent
    (root/"renders").mkdir(parents=True,exist_ok=True)
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    for c in list(bpy.data.collections):
        if c.name!="Collection": bpy.data.collections.remove(c)
    # Use the project's first character preset, or the established OXYGEN hero defaults.
    hero_file=root/"assets"/"characters"/"hero.json"
    if hero_file.exists():
        spec=json.loads(hero_file.read_text())
    else:
        spec={"id":"oxygen_hero","name":"OXYGEN Hero","style":"stylized_3d",
              "hair":"spiky","outfit":"hoodie","proportions":{"head":1.08,"body":1.0,"height":1.8},
              "colors":{"skin":"#20B9D8","hair":"#087DAA","clothes":"#17191F"}}
    build_character(spec)
    stage_mat=material("Studio floor",(.055,.075,.095))
    bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.04))
    floor=bpy.context.object; floor.name="Studio | Ground"; floor.data.materials.append(stage_mat)
    # Three-point studio lighting with a cool rim light.
    for name,loc,power,size,color in [
        ("Key",( -3,-4,6),1250,4,(.78,.9,1)),
        ("Fill",(4,-2,3.5),750,3,(.55,.82,1)),
        ("Rim",(1,3,5),1600,3,(.15,.65,1))]:
        bpy.ops.object.light_add(type="AREA",location=loc)
        light=bpy.context.object; light.name=name; light.data.energy=power; light.data.shape="DISK"; light.data.size=size
        light.data.color=color
        light.rotation_euler=(Vector((0,0,1.25))-light.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.camera_add(location=(3.4,-7.5,3.1))
    cam=bpy.context.object; cam.name="Hero Camera"; cam.data.lens=55
    cam.rotation_euler=(Vector((0,0,1.25))-cam.location).to_track_quat("-Z","Y").to_euler()
    scene=bpy.context.scene; scene.camera=cam
    try:
        scene.render.engine="BLENDER_EEVEE_NEXT"
    except TypeError:
        # Blender 4.0 exposes the engine as BLENDER_EEVEE; newer releases use EEVEE_NEXT.
        scene.render.engine="BLENDER_EEVEE"
    scene.render.resolution_x=int(data.get("resolution",[1920,1080])[0])
    scene.render.resolution_y=int(data.get("resolution",[1920,1080])[1])
    scene.render.resolution_percentage=100; scene.render.fps=int(data.get("fps",60))
    scene.frame_start=1; scene.frame_end=int(data.get("frame_end",120))
    scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGBA"
    scene.render.filepath=str(root/"renders"/"frame_")
    scene.view_settings.view_transform="AgX"
    # Subtle idle motion on the character head bone when available.
    rigs=[o for o in scene.objects if o.type=="ARMATURE"]
    if rigs:
        rig=rigs[0]; head=rig.pose.bones.get("head")
        if head:
            for frame,angle in ((1,-.025),(scene.frame_end//2,.025),(scene.frame_end, -.025)):
                head.rotation_mode="XYZ"; head.rotation_euler[2]=angle; head.keyframe_insert(data_path="rotation_euler",frame=frame)
    scene.render.image_settings.file_format="PNG"
    bpy.ops.render.render(animation=True)

if __name__=="__main__":
    args=sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
    if not args: raise SystemExit("project.json path required")
    build(args[0])
