"""Reusable procedural environment and lighting presets."""
import bpy
from mathutils import Vector

ENVIRONMENTS={
 "studio":{"floor":(.055,.075,.095),"world":(.025,.04,.07),"strength":.35},
 "sunset_city":{"floor":(.12,.075,.07),"world":(.22,.09,.045),"strength":.45},
 "science_lab":{"floor":(.08,.11,.14),"world":(.025,.08,.12),"strength":.3},
 "desert":{"floor":(.42,.25,.11),"world":(.32,.18,.08),"strength":.5},
 "forest":{"floor":(.035,.09,.055),"world":(.015,.045,.025),"strength":.4},
 "space":{"floor":(.018,.022,.045),"world":(.003,.004,.02),"strength":.2}
}
LIGHT_RIGS={
 "cinematic":[("Key",(-3,-4,6),1500,4,(1,.82,.68)),("Fill",(4,-2,3.5),700,3,(.48,.72,1)),("Rim",(1,3,5),1800,3,(.18,.55,1))],
 "softbox":[("Key",(-3,-4,5),950,5,(1,1,1)),("Fill",(4,-2,3),850,4,(.8,.9,1))],
 "dramatic":[("Key",(-4,-3,5),1900,2,(1,.65,.4)),("Rim",(2,3,4),2200,2,(.1,.35,1))]
}
def setup_environment(name="studio",lighting="cinematic"):
    env=ENVIRONMENTS.get(name,ENVIRONMENTS["studio"])
    mat=bpy.data.materials.new("OXYGEN Environment | "+name); mat.diffuse_color=(*env["floor"],1)
    bpy.ops.mesh.primitive_plane_add(size=200,location=(0,0,-.04))
    floor=bpy.context.object; floor.name="Environment Ground | "+name; floor.data.materials.append(mat)
    world=bpy.context.scene.world or bpy.data.worlds.new("OXYGEN World")
    bpy.context.scene.world=world; world.use_nodes=True
    bg=world.node_tree.nodes.get("Background"); bg.inputs["Color"].default_value=(*env["world"],1); bg.inputs["Strength"].default_value=env["strength"]
    for name,loc,power,size,color in LIGHT_RIGS.get(lighting,LIGHT_RIGS["cinematic"]):
        bpy.ops.object.light_add(type="AREA",location=loc)
        light=bpy.context.object; light.name="OXYGEN "+lighting+" "+name
        light.data.energy=power; light.data.shape="DISK"; light.data.size=size; light.data.color=color
        light.rotation_euler=(Vector((0,0,1.2))-light.location).to_track_quat("-Z","Y").to_euler()
    return {"environment":name,"lighting":lighting}
