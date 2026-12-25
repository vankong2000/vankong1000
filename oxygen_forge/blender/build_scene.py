"""Procedural stylized 3D proof scene. Run with Blender -b --python this_file -- project.json."""
import bpy,sys,json,math,mathutils
from pathlib import Path
def material(n,c):
 m=bpy.data.materials.new(n); m.diffuse_color=(*c,1); return m
def build(path):
 p=json.loads(Path(path).read_text()); root=Path(path).resolve().parent
 bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
 cyan=material('OXYGEN Cyan',(.02,.65,.82)); dark=material('Hoodie',(.025,.03,.05)); white=material('Eye White',(.95,.97,1))
 bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,location=(0,0,2.25)); head=bpy.context.object; head.name='Hero_Head'; head.scale=(.72,.66,.72); head.data.materials.append(cyan)
 bpy.ops.mesh.primitive_uv_sphere_add(location=(0,0,1.05)); body=bpy.context.object; body.name='Hero_Hoodie'; body.scale=(.62,.38,.85); body.data.materials.append(dark)
 for x in (-.25,.25):
  bpy.ops.mesh.primitive_uv_sphere_add(location=(x,-.59,2.35)); eye=bpy.context.object; eye.name='Eye'; eye.scale=(.12,.06,.17); eye.data.materials.append(white)
 for i in range(7):
  a=2*math.pi*i/7; bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=.15,radius2=.01,depth=.65,location=(.48*math.cos(a),.35*math.sin(a),2.82)); bpy.context.object.data.materials.append(cyan)
 bpy.ops.mesh.primitive_plane_add(size=200); bpy.context.object.name='Stage'
 bpy.ops.object.camera_add(location=(4,-8,3.3)); cam=bpy.context.object; cam.data.lens=50; cam.rotation_euler=(mathutils.Vector((0,0,1.5))-cam.location).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=cam
 bpy.ops.object.light_add(type='AREA',location=(0,-4,6)); bpy.context.object.data.energy=900
 s=bpy.context.scene; s.render.engine='BLENDER_EEVEE_NEXT'; s.render.resolution_x=p.get('resolution',[1920,1080])[0]; s.render.resolution_y=p.get('resolution',[1920,1080])[1]; s.render.fps=p.get('fps',60); s.frame_start=1; s.frame_end=p.get('frame_end',120); s.render.image_settings.file_format='PNG'; s.render.filepath=str(root/'renders'/'frame_')
 for f in range(s.frame_start,s.frame_end+1):
  s.frame_set(f); head.location.z=2.25+.04*math.sin(f/10); head.rotation_euler.z=.04*math.sin(f/18); bpy.ops.render.render(write_still=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
 if not args: raise SystemExit('project.json path required')
 build(args[0])