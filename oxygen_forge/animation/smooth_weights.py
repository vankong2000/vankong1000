"""Smooth normalized neighboring-bone weights for generated segment meshes."""
import bpy

CHAINS={
 "upper_arm.L":["spine","upper_arm.L","forearm.L","hand.L"],
 "upper_arm.R":["spine","upper_arm.R","forearm.R","hand.R"],
 "forearm.L":["upper_arm.L","forearm.L","hand.L"],"forearm.R":["upper_arm.R","forearm.R","hand.R"],
 "thigh.L":["root","thigh.L","shin.L","foot.L"],"thigh.R":["root","thigh.R","shin.R","foot.R"],
 "shin.L":["thigh.L","shin.L","foot.L"],"shin.R":["thigh.R","shin.R","foot.R"],
 "spine":["root","spine","head"],"head":["spine","head"]}

def _distance(point,a,b):
    axis=b-a
    if axis.length_squared<1e-12: return (point-a).length
    t=max(0.0,min(1.0,(point-a).dot(axis)/axis.length_squared))
    return (point-(a+t*axis)).length

def apply_smooth_weights(rig,objects,blend_width=0.28):
    """Blend each generated mesh over its intended neighboring limb chain."""
    bpy.context.view_layer.update(); changed=0
    for obj in objects:
        if obj.type!="MESH" or not any(m.type=="ARMATURE" and m.object==rig for m in obj.modifiers): continue
        primary=next((g.name for g in obj.vertex_groups if g.name in CHAINS),None)
        if not primary: continue
        chain=[n for n in CHAINS[primary] if rig.data.bones.get(n)]
        if len(chain)<2: continue
        for group in list(obj.vertex_groups):
            if group.name in chain: obj.vertex_groups.remove(group)
        groups={n:obj.vertex_groups.new(name=n) for n in chain}
        segments=[]
        for name in chain:
            bone=rig.data.bones[name]
            segments.append((name,rig.matrix_world @ bone.head_local,rig.matrix_world @ bone.tail_local))
        for vertex in obj.data.vertices:
            point=obj.matrix_world @ vertex.co
            distances=sorted((_distance(point,a,b),name) for name,a,b in segments)
            nearest=distances[0][0]
            active=[(d,n) for d,n in distances if d-nearest<=blend_width][:3]
            raw=[(n,1.0/max(0.025,d-nearest+0.025)**2) for d,n in active]
            total=sum(w for _,w in raw)
            for name,weight in raw: groups[name].add([vertex.index],weight/total,"REPLACE")
        changed+=1
    rig["weighting_mode"]="smooth normalized neighboring-bone vertex weights v1"
    rig["smooth_weighted_mesh_count"]=changed
    return changed
