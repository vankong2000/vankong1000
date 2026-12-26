"""Build and render the first OXYGEN Hero 2.5D puppet in a real Blender set.
Run: blender -b -P oxygen_forge/blender/render_hero_25d.py
"""
import bpy, math, os
from mathutils import Vector

OUT = os.environ.get("OXYGEN_OUT", "renders/oxygen-hero-25d.mp4")
os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
for d in bpy.data.materials: bpy.data.materials.remove(d)

def mat(name, color, metallic=0.0, rough=0.55):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get("Principled BSDF"); bs.inputs["Base Color"].default_value=(*color,1)
    bs.inputs["Roughness"].default_value=rough; bs.inputs["Metallic"].default_value=metallic
    return m
ink=mat("Midnight outline",(0.018,0.025,0.075)); skin=mat("Pale cyan",(0.48,0.88,1.0))
skinhi=mat("Cyan highlight",(0.75,0.97,1)); hair=mat("Electric blue",(0.015,0.20,0.95),.12)
hairhi=mat("Cyan hair glints",(0.02,0.85,1)); cloth=mat("Graphite hoodie",(0.035,0.03,0.075))
purple=mat("Vivid violet trim",(0.72,0.035,0.95),.18); white=mat("Eye white",(0.92,0.98,1))
iris=mat("Deep blue eyes",(0.015,0.12,0.48)); floor=mat("Deep blue stage",(0.012,0.035,0.12))
prop=mat("Cyan tech prop",(0.015,0.55,0.78),.35)

def polygon(name, pts, z, material, parent=None, bevel=.025):
    me=bpy.data.meshes.new(name); me.from_pydata([(x,y,z) for x,y in pts],[],[tuple(range(len(pts)))])
    me.materials.append(material); ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob)
    if parent: ob.parent=parent
    if bevel:
        mod=ob.modifiers.new("Soft cartoon edges","BEVEL"); mod.width=bevel; mod.segments=3
        ob.modifiers.new("Weighted corner normals","WEIGHTED_NORMAL")
    return ob

def ell(name, loc, scale, material, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=20, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(material)
    if parent: o.parent=parent
    bpy.ops.object.shade_smooth(); return o

def line(name, pts, material, radius=.025, parent=None):
    c=bpy.data.curves.new(name,"CURVE"); c.dimensions="3D"; c.bevel_depth=radius; c.bevel_resolution=4
    s=c.splines.new("POLY"); s.points.add(len(pts)-1)
    for p,co in zip(s.points,pts): p.co=(*co,1)
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); o.data.materials.append(material)
    if parent:o.parent=parent
    return o

# A layered flat-facing puppet: separate depth planes, pivot empties and animated limbs.
root=bpy.data.objects.new("OXYGEN HERO | puppet root",None); bpy.context.collection.objects.link(root)
def pivot(name,loc,parent=root):
    o=bpy.data.objects.new(name,None); bpy.context.collection.objects.link(o); o.location=loc; o.parent=parent; return o
# rear hair silhouette and spikes
polygon("Hair rear", [(-1.12,2.8),(-1.48,3.35),(-1.22,3.3),(-1.35,3.9),(-.78,3.55),(-.42,4.12),(-.12,3.65),(.35,4.08),(.5,3.6),(1.18,3.8),(.92,3.28),(1.28,3.1),(.95,2.65)],-.20,hair,root,.06)
# torso hoodie
polygon("Hoodie body",[(-.92,1.0),(-1.18,2.15),(-.75,2.55),(.75,2.55),(1.18,2.15),(.92,1.0),(.55,.78),(-.55,.78)],.02,cloth,root,.10)
polygon("Hood trim",[(-.72,2.48),(-.48,2.72),(.48,2.72),(.72,2.48),(.48,2.28),(0,2.42)],.09,purple,root,.04)
line("Hoodie cyan cords",[(-.22,2.30,.15),(-.18,1.78,.15)],hairhi,.025,root)
line("Hoodie cyan cord 2",[(.22,2.30,.15),(.25,1.78,.15)],hairhi,.025,root)
# legs and sneakers
for side,x in [("L",-.43),("R",.43)]:
    polygon("Trouser "+side,[(x-.25,.95),(x+.25,.95),(x+.30,.12),(x-.24,.12)],.01,cloth,root,.06)
    polygon("Sneaker "+side,[(x-.32,.18),(x+.25,.18),(x+.38,.02),(x-.35,.02)],.12,ink,root,.04)
# arm pivots
for side,sgn in [("L",-1),("R",1)]:
    p=pivot("Shoulder."+side,(sgn*.92,2.28,.10))
    # local coordinates arm bends, wrist and articulated hand
    line("Sleeve "+side,[(0,0,0),(sgn*.34,-.35,0),(sgn*.52,-.82,0)],cloth,.19,p)
    ell("Cuff "+side,(sgn*.52,-.82,.02),(.22,.10,.12),purple,p)
    hand=pivot("Wrist."+side,(sgn*.52,-.91,.08),p)
    ell("Palm "+side,(0,-.12,0),(.18,.19,.12),skin,hand)
    for i in range(4):
        xx=(i-1.5)*.085
        line("Finger "+side+str(i),[(xx,-.18,.02),(xx+sgn*.025,-.35,.02)],skin,.035,hand)
    line("Opposable thumb "+side,[(sgn*.13,-.10,.03),(sgn*.25,-.20,.03)],skin,.045,hand)
    p.rotation_mode="XYZ"
    for f,a in [(1,0),(60,.12*sgn),(120,-.28*sgn),(180,.12*sgn),(240,0),(300,.2*sgn),(360,0),(480,0)]:
        p.rotation_euler[2]=a; p.keyframe_insert(data_path="rotation_euler",frame=f)
# neck and head pivot
ell("Neck",(0,2.58,.10),(.28,.35,.20),skin,root)
head=pivot("Head pivot",(0,3.18,.20))
ell("Large cyan head",(0,0,0),(1.02,1.05,.28),skin,head)
ell("Head sheen",(-.34,.40,.245),(.34,.23,.035),skinhi,head)
# eyes brows pupils
for x in [-.40,.40]:
    ell("Eye white",(x,-.02,.46),(.27,.19,.06),white,head)
    ell("Blue iris",(x+.035,-.035,.515),(.115,.15,.035),iris,head)
    ell("Eye glint",(x+.065,.02,.548),(.04,.05,.018),white,head)
    line("Expressive brow",[(x-.24,.30,.48),(x,.39,.50),(x+.23,.32,.48)],ink,.055,head)
line("Mischievous smile",[(-.22,-.43,.49),(0,-.50,.52),(.24,-.41,.49)],ink,.035,head)
# Front layered hair swept spikes
polygon("Front hair mass",[(-.95,.42),(-1.10,.98),(-.72,.78),(-.80,1.42),(-.30,1.04),(-.05,1.55),(.20,1.02),(.72,1.40),(.65,.86),(1.02,.68),(.72,.34),(.40,.64),(.08,.70),(-.35,.55)],.56,hair,head,.055)
line("Hair cyan streak 1",[(-.72,.88,.64),(-.30,1.0,.64),(.05,1.28,.64)],hairhi,.035,head)
line("Hair cyan streak 2",[(.15,.91,.64),(.48,1.12,.64),(.76,1.05,.64)],hairhi,.03,head)
# Stage environment: floor, stylized arch, floating prop, lights
polygon("Stage floor",[(-12,-.12),(12,-.12),(12,-.35),(-12,-.35)],-.8,floor,None,.02)
# distant vertical architectural slabs
for x,h in [(-4,3.8),(-3,2.7),(3.7,3.3),(4.8,4.2)]:
    polygon("Set architecture",[(x-.35,0),(x+.35,0),(x+.35,h),(x-.35,h)],-1.2,prop,None,.04)
# floating cyan ring/prop to interact with
ell("Floating tech orb",(2.2,2.0,-.25),(.32,.32,.20),prop)
line("Orb orbit",[(1.75,2,-.22),(2.2,2.42,-.22),(2.65,2,-.22),(2.2,1.58,-.22),(1.75,2,-.22)],hairhi,.025)
# camera and lighting
bpy.ops.object.camera_add(location=(0,2.15,11)); cam=bpy.context.object
cam.data.type="ORTHO"; cam.data.ortho_scale=7.2; bpy.context.scene.camera=cam
def aim(o,pt): o.rotation_euler=(Vector(pt)-o.location).to_track_quat("-Z","Y").to_euler()
aim(cam,(0,2.0,0))
for name,loc,power,size,color in [
 ("Key",(-4,6,6),1250,5,(.55,.82,1)),
 ("Fill",(4,3,4),900,4,(.28,.35,1)),
 ("Rim",(0,5,-3),1500,3,(.15,.8,1))]:
    bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.name=name
    l.data.energy=power; l.data.shape="DISK"; l.data.size=size; l.data.color=color; aim(l,(0,2,0))
# animation: breathing, head attitude, camera push/pan
for f,s in [(1,1),(60,1.025),(120,1),(180,1.02),(240,1),(300,1.025),(360,1),(480,1)]:
    root.scale=(s,s,s); root.keyframe_insert(data_path="scale",frame=f)
for f,a in [(1,0),(90,.04),(180,-.035),(270,.05),(360,0),(480,0)]:
    head.rotation_euler[2]=a; head.keyframe_insert(data_path="rotation_euler",frame=f)
for f,loc in [(1,(0,2.15,11)),(120,(-.35,2.2,10.2)),(240,(.25,2.25,9.8)),(360,(0,2.2,10.2)),(480,(0,2.15,11))]:
    cam.location=loc; cam.keyframe_insert(data_path="location",frame=f); aim(cam,(0,2,0)); cam.keyframe_insert(data_path="rotation_euler",frame=f)
scene=bpy.context.scene; scene.frame_start=1; scene.frame_end=480; scene.render.fps=60
scene.render.engine="BLENDER_EEVEE_NEXT"
scene.eevee.taa_render_samples=32
scene.render.resolution_x=1920; scene.render.resolution_y=1080; scene.render.resolution_percentage=100
scene.render.image_settings.file_format="FFMPEG"; scene.render.ffmpeg.format="MPEG4"; scene.render.ffmpeg.codec="H264"; scene.render.ffmpeg.constant_rate_factor="MEDIUM"; scene.render.ffmpeg.ffmpeg_preset="GOOD"
scene.render.filepath=os.path.abspath(OUT); scene.world.color=(.015,.02,.06)
scene.view_settings.view_transform="Standard"
# Keep motion smooth and deterministic.
for ob in bpy.data.objects:
    if ob.animation_data:
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation="BEZIER"
scene.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.splitext(os.path.abspath(OUT))[0]+".blend")
bpy.ops.render.render(animation=True)
print("OXYGEN_25D_RENDER_OK",os.path.abspath(OUT),scene.frame_end,scene.render.fps)
