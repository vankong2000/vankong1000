"""Deterministic full-body acting, locomotion and cinematic camera blocking."""
import bpy, math
from mathutils import Vector


def animate_body(rig, start, end, style="explainer"):
    frames=[start,int(start+(end-start)*.25),int(start+(end-start)*.5),
            int(start+(end-start)*.75),end]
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
                elif style=="run":
                    if bone_name=="thigh": angle=sign*phase*.62
                    elif bone_name=="shin": angle=max(0.0,-sign*phase)*.72
                    elif bone_name=="upper_arm": angle=-sign*phase*.48
                    elif bone_name=="forearm": angle=.20
                elif style=="react":
                    if bone_name=="upper_arm": angle=-.75+(.12*phase)
                    elif bone_name=="forearm": angle=-.45
                elif style=="talk":
                    if bone_name=="upper_arm": angle=-.20 if side=="L" else -.42
                    elif bone_name=="forearm": angle=.24*phase
                    elif bone_name=="hand": angle=.12*phase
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
                    pb.rotation_euler[1]=.12 if style in ("explainer","talk") else 0.0
                    pb.keyframe_insert("rotation_euler",frame=frame)
    if rig.animation_data and rig.animation_data.action:
        rig.animation_data.action.name="OXYGEN_Body_"+style
    return True


def animate_camera(camera, target, start, end, move="push_in"):
    """Cinematic camera blocking with dolly, orbit, crane, pan and lens presets."""
    camera.rotation_mode="XYZ"
    target=Vector(target)
    presets={
        "push_in": {"positions":[(3.2,-7.8,2.8),(2.8,-6.8,2.5)],"lens":55},
        "pull_back": {"positions":[(2.8,-6.8,2.5),(4.6,-10.5,3.4)],"lens":48},
        "orbit": {"orbit":True,"radius":8.0,"height":3.0,"lens":52},
        "static": {"positions":[(3.0,-7.0,2.7),(3.0,-7.0,2.7)],"lens":50},
        "reveal": {"positions":[(0,-8.5,4.5),(3.2,-7.8,2.8)],"lens":48},
        "crane": {"positions":[(3.5,-7.5,5.2),(3.0,-7.0,2.4)],"lens":45},
        "pan_left": {"positions":[(3.0,-7.0,2.7),(3.0,-7.0,2.7)],"targets":[target+Vector((-1.2,0,0)),target+Vector((1.2,0,0))],"lens":50},
        "pan_right": {"positions":[(3.0,-7.0,2.7),(3.0,-7.0,2.7)],"targets":[target+Vector((1.2,0,0)),target+Vector((-1.2,0,0))],"lens":50},
        "closeup": {"positions":[(1.35,-4.2,2.0),(1.2,-3.9,1.95)],"lens":78},
        "wide": {"positions":[(5.0,-11.0,4.2),(4.8,-10.5,4.0)],"lens":35},
        "over_shoulder": {"positions":[(2.4,-6.0,2.1),(2.0,-5.7,2.0)],"lens":62},
        "dolly_zoom": {"positions":[(3.5,-8.8,2.8),(2.3,-5.8,2.4)],"lens":(42,72)},
    }
    spec=presets.get(move,presets["push_in"])
    if spec.get("orbit"):
        radius=spec["radius"]
        keys=[]
        for i in range(9):
            angle=math.radians(-25+i*50/8)
            keys.append((start+round((end-start)*i/8),
                         target+Vector((math.sin(angle)*radius,-math.cos(angle)*radius,spec["height"]-target.z))))
    else:
        positions=spec["positions"]
        targets=spec.get("targets",[target,target])
        keys=[(start,Vector(positions[0]),targets[0]),(end,Vector(positions[1]),targets[1])]
    focus=bpy.data.objects.get("OXYGEN Camera Focus")
    if focus is None:
        focus=bpy.data.objects.new("OXYGEN Camera Focus",None)
        bpy.context.scene.collection.objects.link(focus)
    focus.location=target
    camera.data.dof.use_dof=True
    camera.data.dof.focus_object=focus
    camera.data.dof.aperture_fstop=5.6
    lens=spec.get("lens",50)
    for index,item in enumerate(keys):
        if spec.get("orbit"):
            frame,location=item; aim=target
        else:
            frame,location,aim=item
        camera.location=location
        camera.rotation_euler=(aim-camera.location).to_track_quat("-Z","Y").to_euler()
        camera.keyframe_insert("location",frame=frame)
        camera.keyframe_insert("rotation_euler",frame=frame)
        if isinstance(lens,tuple):
            camera.data.lens=lens[0]+(lens[1]-lens[0])*index/max(1,len(keys)-1)
        else: camera.data.lens=lens
        camera.data.keyframe_insert("lens",frame=frame)
    return {"ok":True,"move":move,"keyframes":len(keys),"depth_of_field":True}
