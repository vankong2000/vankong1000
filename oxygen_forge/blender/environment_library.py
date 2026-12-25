"""Procedural story environments, set dressing and cinematic lighting rigs."""
import bpy
from mathutils import Vector

ENVIRONMENTS={
 "studio":{"floor":(.055,.075,.095),"world":(.025,.04,.07),"strength":.35},
 "school":{"floor":(.20,.23,.25),"world":(.12,.17,.22),"strength":.45},
 "classroom":{"floor":(.18,.15,.10),"world":(.10,.14,.18),"strength":.45},
 "gym":{"floor":(.08,.12,.17),"world":(.06,.10,.15),"strength":.4},
 "home":{"floor":(.28,.20,.14),"world":(.16,.12,.10),"strength":.5},
 "bedroom":{"floor":(.25,.19,.22),"world":(.15,.10,.15),"strength":.45},
 "supermarket":{"floor":(.18,.20,.21),"world":(.12,.14,.17),"strength":.5},
 "street":{"floor":(.12,.13,.15),"world":(.16,.20,.26),"strength":.45},
 "village_square":{"floor":(.35,.25,.16),"world":(.25,.32,.42),"strength":.55},
 "park":{"floor":(.055,.16,.07),"world":(.08,.18,.11),"strength":.55},
 "sports_field":{"floor":(.035,.22,.06),"world":(.10,.19,.28),"strength":.55},
 "cafe":{"floor":(.22,.13,.075),"world":(.17,.10,.07),"strength":.45},
 "restaurant":{"floor":(.18,.10,.07),"world":(.12,.07,.06),"strength":.4},
 "public_transport":{"floor":(.13,.16,.19),"world":(.10,.14,.20),"strength":.45},
 "pharmacy":{"floor":(.18,.22,.22),"world":(.13,.20,.21),"strength":.5},
 "event_space":{"floor":(.045,.035,.08),"world":(.025,.02,.07),"strength":.25}
}
LIGHT_RIGS={
 "cinematic":[("Key",(-3,-4,6),950,4,(1,.82,.68)),("Fill",(4,-2,3.5),420,3,(.48,.72,1)),("Rim",(1,3,5),1100,3,(.18,.55,1))],
 "softbox":[("Key",(-3,-4,5),950,5,(1,1,1)),("Fill",(4,-2,3),850,4,(.8,.9,1))],
 "dramatic":[("Key",(-4,-3,5),1900,2,(1,.65,.4)),("Rim",(2,3,4),2200,2,(.1,.35,1))]
}
def _material(name,color):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.roughness=.82; return m
def _cube(name,loc,scale,color):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
 o=bpy.context.object; o.name=name; o.dimensions=scale; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 o.data.materials.append(_material(name+" material",color)); return o
def _tree(x,y):
 _cube("Tree trunk",(x,y,.8),(.22,.22,1.6),(.22,.10,.045))
 bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=12,radius=.8,location=(x,y,1.9))
 bpy.context.object.name="Tree canopy"; bpy.context.object.data.materials.append(_material("Tree foliage",(.08,.32,.12)))
def _dress(name):
 wall=(.20,.28,.36); wood=(.34,.19,.09); accent=(.12,.42,.55)
 if name in ("school","classroom"):
  _cube("Class board",(0,3,2.0),(5,.15,1.8),(.035,.12,.10))
  for x in (-2,0,2): _cube("Student desk",(x,1,.65),(1.1,.65,.12),wood)
  _cube("Classroom wall",(0,4,2),(10,.2,4),wall)
 elif name=="gym":
  _cube("Gym wall",(0,4,2),(12,.2,4),wall)
  _cube("Gym goal",(0,3,1.5),(2,.12,2.8),(.8,.8,.8))
 elif name in ("home","bedroom"):
  _cube("Interior wall",(0,4,2),(10,.2,4),(.52,.38,.28))
  _cube("Bed or sofa",(-2,1,.45),(2.5,1.5,.65),(.18,.25,.55))
  _cube("Side table",(2,1,.5),(.8,.8,1),wood)
 elif name in ("supermarket","pharmacy"):
  for x in (-3,-1,1,3):
   _cube("Retail shelf",(x,2,1.25),(.8,.45,2.5),(.45,.48,.5))
   for z in (.55,1.15,1.75,2.25): _cube("Shelf product",(x,1.72,z),(.58,.18,.22),accent)
 elif name in ("street","village_square"):
  _cube("Road",(0,2,.01),(12,5,.03),(.08,.085,.10))
  for x in (-5,5): _cube("Street building",(x,4,2),(2.5,1.5,4),(.52,.36,.24))
 elif name in ("park","sports_field"):
  for x in (-4,-2,2,4): _tree(x,2)
  if name=="sports_field":
   _cube("Goal frame",(0,3,1.3),(3,.12,2.6),(.9,.9,.9))
 elif name in ("cafe","restaurant"):
  for x in (-2,2):
   _cube("Dining table",(x,1,.75),(1.5,.9,.12),wood)
   for dx in (-.6,.6): _cube("Dining chair",(x+dx,1,.35),(.15,.55,.7),(.25,.18,.12))
 elif name=="public_transport":
  _cube("Transit vehicle",(0,3,1.4),(7,1.7,2.5),(.12,.35,.55))
  for x in (-2.5,-1,1,2.5): _cube("Vehicle window",(x,2.12,1.8),(.8,.05,.7),(.25,.65,.78))
 elif name=="event_space":
  _cube("Performance stage",(0,2,.25),(8,3,.5),(.12,.08,.20))
  for x in (-4,-2,0,2,4):
   bpy.ops.object.light_add(type="SPOT",location=(x,-1,5))
   lamp=bpy.context.object; lamp.name="Stage spotlight"; lamp.data.energy=900; lamp.data.spot_size=.7
 elif name!="studio":
  _cube("Studio backdrop",(0,4,2),(12,.2,4),wall)
def setup_environment(name="studio",lighting="cinematic"):
 env=ENVIRONMENTS.get(name,ENVIRONMENTS["studio"])
 bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.04))
 floor=bpy.context.object; floor.name="Environment Ground | "+name
 floor.data.materials.append(_material("OXYGEN Environment | "+name,env["floor"]))
 world=bpy.context.scene.world or bpy.data.worlds.new("OXYGEN World")
 bpy.context.scene.world=world; world.use_nodes=True
 bg=world.node_tree.nodes.get("Background"); bg.inputs["Color"].default_value=(*env["world"],1); bg.inputs["Strength"].default_value=env["strength"]
 _dress(name)
 for label,loc,power,size,color in LIGHT_RIGS.get(lighting,LIGHT_RIGS["cinematic"]):
  bpy.ops.object.light_add(type="AREA",location=loc)
  light=bpy.context.object; light.name="OXYGEN "+lighting+" "+label
  light.data.energy=power; light.data.shape="DISK"; light.data.size=size; light.data.color=color
  light.rotation_euler=(Vector((0,0,1.2))-light.location).to_track_quat("-Z","Y").to_euler()
 return {"environment":name,"lighting":lighting}
