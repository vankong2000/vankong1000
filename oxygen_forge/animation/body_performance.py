"""Deterministic full-body acting, locomotion and camera blocking helpers."""
import bpy, math
from mathutils import Vector

def animate_body(rig,start,end,style="explainer"):
    frames=[start,int(start+(end-start)*.25),int(start+(end-start)*.5),int(start+(end-start)*.75),end]
    for idx,frame in enumerate(frames):
        t=idx/4.0; phase=math.sin(2*math.pi*t)
        for side,sign in (("L",1),("R",-1)):
            for bone_name in ("upper_arm","forearm","hand","thigh","shin","foot"):
                pb=rig.pose.bones.get(bone_name+"."+side)
                if not pb: continue
                pb.rotation_mode="XYZ"; angle=0.0
                if style=="walk":
                    if bone_name=="thigh": angle=sign*phase*.38
                    elif bone_name=="shin": angle=max(0.0,-sign*phase)*.42
                    elif bone_name=="upper_arm": angle=-sign*phase*.30
                    elif bone_name=="forearm": angle=.12
                elif style=="react":
                    if bone_name=="upper_arm": angle=-.75+(.12*phase)
                    elif bone_name=="forearm": angle=-.45
                elif style=="explainer":
                    if bone_name=="upper_arm": angle=-.25 if side=="L" else -.48
                    elif bone_name=="forearm": angle=.20*phase
                    elif bone_name=="hand": angle=.08*phase
                pb.rotation_euler=(0.0,angle,sign*angle*.12)
                pb.keyframe_insert("rotation_euler",frame=frame)
        for bone_name in ("spine","head"):
            pb=rig.pose.bones.get(bone_name)
            if pb:
                pb.rotation_mode="XYZ"
                pb.rotation_euler=(.025*phase,.02*phase,.035*phase if style!="react" else .12*phase)
                pb.keyframe_insert("rotation_euler",frame=frame)
        for side in ("L","R"):
            for digit in range(1,5):
                pb=rig.pose.bones.get("finger"+str(digit)+"."+side)
                if pb:
                    pb.rotation_mode="XYZ"
                    pb.rotation_euler[1]=.12 if style=="explainer" else 0.0
                    pb.keyframe_insert("rotation_euler",frame=frame)
    if rig.animation_data and rig.animation_data.action:
        rig.animation_data.action.name="OXYGEN_Body_"+style
    return True

def animate_camera(camera,target,start,end,move="push_in"):
    camera.data.lens=50; camera.rotation_mode="XYZ"
    offsets={"push_in":((3.0,-6.8,2.6),(2.4,-5.2,2.0)),
             "orbit":((4.0,-6.2,2.8),(-4.0,-6.2,2.8)),
             "static":((2.7,-5.8,2.25),(2.7,-5.8,2.25)),
             "reveal":((0,-7.5,4.2),(3.0,-6.8,2.6))}
    a,b=offsets.get(move,offsets["push_in"])
    for f,loc in ((start,a),(end,b)):
        camera.location=loc
        camera.rotation_euler=(Vector(target)-camera.location).to_track_quat("-Z","Y").to_euler()
        camera.keyframe_insert("location",frame=f); camera.keyframe_insert("rotation_euler",frame=f)
    return True
