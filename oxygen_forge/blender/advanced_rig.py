"""Advanced OXYGEN humanoid rig: limb chains, IK targets, face controls and viseme keys.
Executed inside Blender. This augments the generated character rig without replacing its visual parts.
"""
import bpy
from mathutils import Vector

def _bone(arm, name, head, tail, parent):
    b=arm.data.edit_bones.new(name); b.head=head; b.tail=tail
    if parent: b.parent=arm.data.edit_bones[parent]
    return b

def build_advanced_rig(rig):
    bpy.context.view_layer.objects.active=rig
    rig.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    eb=rig.data.edit_bones
    if eb.get("upper_arm.L"): bpy.ops.object.mode_set(mode="OBJECT"); return rig
    _bone(rig,"upper_arm.L",(.38,0,1.38),(.72,0,1.15),"spine")
    _bone(rig,"forearm.L",(.72,0,1.15),(.91,0,.92),"upper_arm.L")
    _bone(rig,"hand.L",(.91,0,.92),(1.02,0,.90),"forearm.L")
    _bone(rig,"upper_arm.R",(-.38,0,1.38),(-.72,0,1.15),"spine")
    _bone(rig,"forearm.R",(-.72,0,1.15),(-.91,0,.92),"upper_arm.R")
    _bone(rig,"hand.R",(-.91,0,.92),(-1.02,0,.90),"forearm.R")
    _bone(rig,"thigh.L",(.22,0,.62),(.23,0,.32),"root")
    _bone(rig,"shin.L",(.23,0,.32),(.23,-.02,.08),"thigh.L")
    _bone(rig,"foot.L",(.23,-.02,.08),(.23,-.22,.06),"shin.L")
    _bone(rig,"thigh.R",(-.22,0,.62),(-.23,0,.32),"root")
    _bone(rig,"shin.R",(-.23,0,.32),(-.23,-.02,.08),"thigh.R")
    _bone(rig,"foot.R",(-.23,-.02,.08),(-.23,-.22,.06),"shin.R")
    # Finger and thumb controls make hand posing possible rather than mitten-like props.
    for side in ("L","R"):
        sign=1 if side=="L" else -1
        for finger in range(4):
            x=sign*(.94+finger*.052)
            _bone(rig,"finger"+str(finger+1)+"."+side,(x,-.055,.82),(x,-.055,.64),"hand."+side)
        _bone(rig,"thumb."+side,(sign*1.17,-.065,.84),(sign*1.28,-.065,.73),"hand."+side)
    bpy.ops.object.mode_set(mode="OBJECT")
    # Animator-facing IK/FK controls. FK remains available on the deform bones;
    # the rig-level ik_fk slider blends the IK constraints without deleting them.
    rig["ik_fk"] = 1.0
    try: rig.id_properties_ui("ik_fk").update(min=0.0, max=1.0, description="0 = FK, 1 = IK")
    except (AttributeError, TypeError): pass

    def control(name, location, display="SPHERE", size=0.09):
        if name.startswith("CTRL | "):
            name="CTRL | "+rig.name+" | "+name[len("CTRL | "):]
        obj=bpy.data.objects.get(name)
        if obj is None:
            obj=bpy.data.objects.new(name,None)
            bpy.context.scene.collection.objects.link(obj)
        obj.empty_display_type=display
        obj.empty_display_size=size
        obj.parent=rig
        obj.location=location
        obj.show_in_front=True
        obj.hide_render=True
        return obj

    def blend_ik(constraint):
        fc=constraint.driver_add("influence")
        driver=fc.driver
        driver.type="SCRIPTED"
        var=driver.variables.new(); var.name="ik"; var.type="SINGLE_PROP"
        target=var.targets[0]; target.id=rig; target.data_path='["ik_fk"]'
        driver.expression="min(1.0,max(0.0,ik))"

    for side in ("L","R"):
        sign=1 if side=="L" else -1
        for limb, chain in (("forearm",2),("shin",2)):
            pb=rig.pose.bones.get(limb+"."+side)
            if pb:
                ik=next((c for c in pb.constraints if c.type=="IK" and c.name.startswith("OXYGEN IK")),None)
                if ik is None:
                    ik=pb.constraints.new("IK"); ik.name="OXYGEN IK "+limb+"."+side
                ik.chain_count=chain
                ik.use_stretch=False
                ik.iterations=64
                target_name="CTRL | "+limb+"."+side
                target_obj=control(target_name, (sign*(.91 if limb=="forearm" else .23),
                                                  -.02 if limb=="shin" else 0,
                                                  .90 if limb=="forearm" else .08),
                                   "CIRCLE",.12)
                ik.target=target_obj
                pole_name="CTRL | "+limb+" pole."+side
                pole_loc=(sign*(.78 if limb=="forearm" else .72),-.65,
                          1.10 if limb=="forearm" else .34)
                pole=control(pole_name,pole_loc,"CONE",.10)
                ik.pole_target=pole
                ik.pole_angle=0.0
                blend_ik(ik)

        # Independent wrist and ankle orientation controls.
        for bone_name, control_name, loc in (
            ("hand."+side,"CTRL | wrist."+side,(sign*1.02,-.04,.88)),
            ("foot."+side,"CTRL | ankle."+side,(sign*.23,-.20,.06))):
            pb=rig.pose.bones.get(bone_name)
            if not pb: continue
            ctrl=control(control_name,loc,"CUBE",.075)
            con=next((c for c in pb.constraints if c.type=="COPY_ROTATION" and c.name.startswith("OXYGEN")),None)
            if con is None:
                con=pb.constraints.new("COPY_ROTATION"); con.name="OXYGEN "+bone_name+" orientation"
            con.target=ctrl
            con.owner_space="WORLD"; con.target_space="WORLD"
            con.mix_mode="REPLACE"

    rig["rig_profile"]="OXYGEN_HUMANOID_IK_FK_v3"
    rig["controls"]="IK: move limb CTRL and pole CTRL empties; FK: pose deform bones; ik_fk 0..1 blends; wrist/ankle controls rotate hands and feet; finger bones are independently poseable"
    rig["ik_enabled"]=True
    return rig

def animate_face(scene, rig, parts, performance):
    """Keyframe brows/eyes/mouth from expression and phoneme cues in project performance JSON."""
    by_name={}
    for o in parts: by_name.setdefault(o.name,[]).append(o)
    face=rig.pose.bones.get("head")
    cues=performance.get("cues",[])
    if not cues: cues=[{"frame":1,"expression":"confident","viseme":"rest"},
                       {"frame":max(2,scene.frame_end//2),"expression":"surprised","viseme":"A"},
                       {"frame":scene.frame_end,"expression":"confident","viseme":"rest"}]
    rig["expression_control"]="expression"; rig["viseme_control"]="viseme"
    mouth=next((o for o in parts if o.name.startswith("Mouth |")),None)
    brows=[o for o in parts if o.name.startswith("Expressive Brow")]
    eyes=[o for o in parts if o.name.startswith("Eye")]
    # Eye whites are deliberately not scaled by facial expression cues.
    # Blender's parent-space scale can differ between duplicated primitives;
    # changing their scale here caused a single eye to stretch unpredictably.
    # Keep authored geometry fixed until a dedicated eyelid/shape-key system exists.
    for cue in cues:
        f=max(1,int(cue.get("frame",1))); exp=cue.get("expression","neutral"); vis=cue.get("viseme","rest")
        scene.frame_set(f)
        for i,b in enumerate(brows):
            b.rotation_euler.y=(.22 if i==0 else -.22) if exp in ("surprised","curious") else (0.30 if exp=="angry" else (-.18 if i==0 else .18))
            b.keyframe_insert("rotation_euler",frame=f)
        # Eye whites remain dimensionally stable; blinking is not faked by
        # scaling the eyeball. Add eyelid meshes/shape keys in the face module.
        if mouth:
            # Readable mouth-shape library: rest, open vowels, rounded O, wide E, closed M/B/P.
            shape={"rest":(1,.45,0),"A":(1.25,1.9,0),"E":(1.5,.75,0),"O":(.72,1.45,0),
                   "U":(.65,1.0,0),"M":(.8,.22,0),"B":(.85,.25,0),"P":(.85,.25,0),
                   "F":(1.2,.35,.12),"L":(1.1,.8,0)}.get(vis,(1,.45,0))
            mouth.scale=(shape[0],1,shape[1]); mouth.rotation_euler.z=shape[2]
            mouth.keyframe_insert("scale",frame=f); mouth.keyframe_insert("rotation_euler",frame=f)
    if rig.animation_data and rig.animation_data.action:
        rig.animation_data.action.name="OXYGEN_Face_Performance"
    return len(cues)
