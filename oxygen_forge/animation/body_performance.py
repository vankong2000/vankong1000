"""Deterministic body acting and camera blocking helpers for Blender scenes."""
import bpy, math
from mathutils import Vector

def animate_body(rig, start, end, style="explainer"):
    keys={
      "explainer":[(0,0,0),(0,.035,-.06),(0,-.025,.05),(0,0,0)],
      "walk":[(0,.08,-.16),(0,-.08,.16),(0,.08,-.16),(0,-.08,.16)],
      "react":[(0,0,0),(-.12,.08,-.18),(.08,-.05,.12),(0,0,0)],
      "idle":[(0,0,0),(.015,.02,.015),(-.015,-.02,-.015),(0,0,0)]}
    samples=keys.get(style,keys["explainer"])
    bones=[("spine",.55),("head",1.0),("upper_arm.L",.8),("upper_arm.R",.8)]
    for i,(bone_name,weight) in enumerate(bones):
        pb=rig.pose.bones.get(bone_name)
        if not pb: continue
        pb.rotation_mode="XYZ"
        for j,(x,y,z) in enumerate(samples):
            f=int(start+(end-start)*j/(len(samples)-1))
            pb.rotation_euler=(x*weight,y*weight,z*weight)
            pb.keyframe_insert("rotation_euler",frame=f)
    return True

def animate_camera(camera, target, start, end, move="push_in"):
    camera.data.lens=50
    camera.rotation_mode="XYZ"
    offsets={"push_in":((3.3,-8.5,3.0),(2.7,-6.5,2.6)),
             "orbit":((4.8,-7.0,3.2),(-4.8,-7.0,3.2)),
             "static":((3.3,-8.5,3.0),(3.3,-8.5,3.0)),
             "reveal":((0,-10,4.8),(3.3,-8.5,3.0))}
    a,b=offsets.get(move,offsets["push_in"])
    for f,loc in ((start,a),(end,b)):
        camera.location=loc
        camera.rotation_euler=(Vector(target)-camera.location).to_track_quat("-Z","Y").to_euler()
        camera.keyframe_insert("location",frame=f); camera.keyframe_insert("rotation_euler",frame=f)
    return True
