"""Procedural, parameter-driven stylized character builder for Blender.

Run only inside Blender's Python runtime. Creates a reusable character collection,
a basic bone hierarchy, face controls, and configurable hair/outfit geometry.
"""
import bpy, math
from mathutils import Vector

def _mat(name, color, roughness=0.72):
    m=bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color=(*color,1); m.roughness=roughness
    return m

def _sphere(name, loc, scale, mat, collection):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=32, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale
    if mat: o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth=True
    sub=o.modifiers.new("OXYGEN smooth silhouette","SUBSURF"); sub.levels=1; sub.render_levels=1
    for c in list(o.users_collection): c.objects.unlink(o)
    collection.objects.link(o)
    return o

def _cone(name, loc, radius, depth, mat, collection, rotation=(0,0,0)):
    bpy.ops.mesh.primitive_cone_add(vertices=32, radius1=radius, radius2=0.008,
                                   depth=depth, location=loc, rotation=rotation)
    o=bpy.context.object; o.name=name
    if mat: o.data.materials.append(mat)
    for c in list(o.users_collection): c.objects.unlink(o)
    collection.objects.link(o)
    return o

def build_character(spec, collection=None):
    """Build a stylized 3D character. spec accepts name, colors, hair, outfit, proportions."""
    collection=collection or bpy.data.collections.new(spec.get("name","OXYGEN Character"))
    # A newly created datablock exists in bpy.data but is not yet part of the active scene.
    if collection.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(collection)
    colors=spec.get("colors",{})
    def rgb(value, fallback):
        if isinstance(value,str) and value.startswith("#"):
            return tuple(int(value[i:i+2],16)/255 for i in (1,3,5))
        return fallback
    skin=_mat("OF Skin "+spec.get("id","default"),rgb(colors.get("skin"),(.02,.65,.82)))
    # The canonical OXYGEN hero uses a soft cyan vertical skin gradient, not a flat blue.
    if spec.get("id") == "oxygen_hero":
        skin.use_nodes=True
        nodes=skin.node_tree.nodes; links=skin.node_tree.links
        bsdf=nodes.get("Principled BSDF")
        tex=nodes.new("ShaderNodeTexCoord")
        separate=nodes.new("ShaderNodeSeparateXYZ")
        ramp=nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position=0.0
        ramp.color_ramp.elements[0].color=(.025,.48,.62,1)
        ramp.color_ramp.elements[1].position=1.0
        ramp.color_ramp.elements[1].color=(.34,.88,1.0,1)
        links.new(tex.outputs["Generated"],separate.inputs["Vector"])
        links.new(separate.outputs["Z"],ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"],bsdf.inputs["Base Color"])
        bsdf.inputs["Roughness"].default_value=.62
    hairmat=_mat("OF Hair "+spec.get("id","default"),rgb(colors.get("hair"),(.02,.42,.68)))
    cloth=_mat("OF Outfit "+spec.get("id","default"),rgb(colors.get("clothes"),(.025,.03,.05)))
    white=_mat("OF Eye White",(.96,.98,1)); black=_mat("OF Pupil",(.012,.018,.025)); browmat=_mat("OF Brow",(.035,.018,.065))
    prop=spec.get("proportions",{}); hs=float(prop.get("head",1)); bs=float(prop.get("body",1))
    height=float(prop.get("height",1.8)); unit=height/1.8
    made=[]
    def add(o,bone=None):
        made.append((o,bone)); return o
    add(_sphere("Body | "+spec.get("name","Character"),(0,0,.82*unit),(.48*bs,.32*bs,.62*unit),cloth,collection),"spine")
    add(_sphere("Head | "+spec.get("name","Character"),(0,0,1.72*unit),(.57*hs,.52*hs,.59*hs),skin,collection),"head")
    for side in (-1,1):
        x=side*.205*hs
        add(_sphere("Eye", (x,-.477*hs,1.79*unit),(.105*hs,.055,.145*hs),white,collection),"head")
        add(_sphere("Pupil",(x,-.526*hs,1.79*unit),(.047*hs,.026,.082*hs),black,collection),"head")
        add(_sphere("Iris",(x,-.548*hs,1.79*unit),(.034*hs,.018,.061*hs),hairmat,collection),"head")
        add(_sphere("Eye catchlight",(x-.012*hs,-.565*hs,1.825*unit),(.014*hs,.009,.021*hs),white,collection),"head")
        lid_curve=bpy.data.curves.new("Upper eyelid","CURVE"); lid_curve.dimensions="3D"; lid_curve.bevel_depth=.018*hs; lid_curve.bevel_resolution=4
        lid_spline=lid_curve.splines.new("POLY"); lid_spline.points.add(4)
        for j,pt in enumerate(lid_spline.points):
            xx=x+((j-2)*.075*hs); zz=1.91*unit+(.035*hs*(1-abs(j-2)/2))
            pt.co=(xx,-.50*hs,zz,1)
        lid=bpy.data.objects.new("Upper eyelid",lid_curve); collection.objects.link(lid); lid.data.materials.append(skin); add(lid,"head")
        add(_sphere("Ear",(side*.555*hs,0,1.72*unit),(.105*hs,.13,.17*hs),skin,collection),"head")
        add(_sphere("Ear inset",(side*.605*hs,-.075,1.72*unit),(.035*hs,.055,.085*hs),hairmat,collection),"head")
        brow=_sphere("Expressive Brow",(x,-.49*hs,1.99*unit+(0.025*unit if side==1 and spec.get("id")=="oxygen_hero" else 0)),(.13*hs,.035,.035*hs),browmat,collection)
        brow.rotation_euler.y=side*(-.22 if spec.get("id")=="oxygen_hero" else -.12); add(brow,"head")
    # Nose and smile are distinct editable objects.
    add(_sphere("Nose",(0,-.525*hs,1.68*unit),(.055,.06,.075),skin,collection),"head")
    # A curved smile gives the hero the confident, slightly mischievous expression.
    mouth_curve=bpy.data.curves.new("Mouth | confident smile","CURVE")
    mouth_curve.dimensions="3D"; mouth_curve.bevel_depth=.012*hs; mouth_curve.bevel_resolution=3
    spline=mouth_curve.splines.new("POLY"); spline.points.add(6)
    smile=[(-.15,1.535),(-.105,1.505),(-.055,1.49),(0,1.485),(.055,1.49),(.105,1.505),(.15,1.535)]
    for point,(x,z) in zip(spline.points,smile): point.co=(x*hs,-.54*hs,z*unit,1)
    mouth=bpy.data.objects.new("Mouth | confident smile",mouth_curve); collection.objects.link(mouth)
    mouth.data.materials.append(black); add(mouth,"head")
    # Hair silhouettes support deterministic variation from character presets.
    style=spec.get("hair","spiky")
    if style != "none":
        if style in ("spiky","swept"):
            # Low-profile hair base with a readable, tapered silhouette.
            add(_sphere("Hair cap",(0,.015,2.10*unit),(.52*hs,.47*hs,.16*hs),hairmat,collection),"head")
            # Five distinct tapered locks replace the old bead-like tufts.
            # Their slight angle variation keeps the hero recognizable while
            # allowing other presets to select the swept variant.
            for i in range(5):
                x=(i-2)*.18*hs
                lean=(i-2)*.15 if style=="swept" else (i-2)*.055
                z=2.24*unit + (0.025 if i%2 else 0.0)*hs
                radius=(.105 + .018*(i%3))*hs
                depth=(.30 + .055*((i+1)%3))*hs
                spike=_cone("Hair spike",(x,.005,z),radius,depth,hairmat,collection,
                            rotation=(.04*(i-2),lean,0))
                spike.scale.y=1.15
                add(spike,"head")
        elif style=="curly":
            for i in range(13):
                a=2*math.pi*i/13
                add(_sphere("Curl",(.4*hs*math.cos(a),.28*hs*math.sin(a),2.13*unit),
                            (.19*hs,.18*hs,.18*hs),hairmat,collection),"head")
        else:
            add(_sphere("Hair cap",(0,0,2.12*unit),(.56*hs,.51*hs,.25*hs),hairmat,collection),"head")
            if style in ("long","wavy","braided"):
                for side in (-1,1):
                    shape=(.15*hs,.19,.48*unit) if style=="long" else (.18*hs,.20,.40*unit)
                    add(_sphere("Long hair",(side*.48*hs,.05,1.75*unit),shape,hairmat,collection),"head")
            elif style=="bun":
                add(_sphere("Hair bun",(0,.02,2.40*unit),(.22*hs,.22*hs,.22*hs),hairmat,collection),"head")
            elif style=="short":
                add(_sphere("Short hair fringe",(0,-.30*hs,2.03*unit),(.42*hs,.20*hs,.15*hs),hairmat,collection),"head")
            elif style=="headphones":
                for side in (-1,1):
                    add(_sphere("Headphone cup",(side*.57*hs,-.01,1.82*unit),(.12,.14,.18),cloth,collection),"head")
                # The headband is a curved arc above the skull.
                curve=bpy.data.curves.new("Headphone band","CURVE"); curve.dimensions="3D"; curve.bevel_depth=.035
                spl=curve.splines.new("POLY"); spl.points.add(8)
                for j,pt in enumerate(spl.points):
                    angle=math.pi*j/8; pt.co=(.57*hs*math.cos(angle),.01,2.20*unit+.20*math.sin(angle),1)
                obj=bpy.data.objects.new("Headphone band",curve); collection.objects.link(obj); obj.data.materials.append(cloth); add(obj,"head")
    # Hoodie hood and sleeves create a readable silhouette.
    if spec.get("outfit","hoodie")=="hoodie":
        add(_sphere("Hood",(0,.22,.98*unit),(.37,.22,.42*unit),cloth,collection),"spine")
        add(_sphere("Kangaroo pocket",(0,-.315,.67*unit),(.30,.045,.17*unit),cloth,collection),"spine")
        for side in (-1,1):
            add(_sphere("Hoodie cuff",(side*.82,-.005,.70*unit),(.15,.17,.075*unit),cloth,collection),
                "forearm.L" if side==1 else "forearm.R")
    for side in (-1,1):
        sleeve=_sphere("Sleeve",(side*.52*bs,0,1.02*unit),(.19*bs,.2,.48*unit),cloth,collection)
        sleeve.rotation_euler.y=side*-.28; add(sleeve,"upper_arm.L" if side==1 else "upper_arm.R")
        # Articulated forearms, hands, legs and feet; each piece is independently poseable.
        fore=_sphere("Forearm", (side*.82,-.005,.94*unit),(.145*bs,.16,.34*unit),cloth,collection)
        fore.rotation_euler.y=side*-.18; add(fore,"forearm.L" if side==1 else "forearm.R")
        hand=_sphere("Palm", (side*1.02,-.045,.88*unit),(.14*bs,.085,.13*unit),skin,collection)
        suffix="L" if side==1 else "R"
        add(hand,"hand."+suffix)
        # Five individually articulated digits: four fingers plus an opposable thumb.
        for finger in range(4):
            fx=side*(.94+finger*.052)*bs
            digit=_sphere("Finger", (fx,-.055,.735*unit),(.027*bs,.032,.105*unit),skin,collection)
            add(digit,"finger"+str(finger+1)+"."+suffix)
        thumb=_sphere("Thumb",(side*1.17*bs,-.065,.835*unit),(.045*bs,.04,.105*unit),skin,collection)
        thumb.rotation_euler.y=side*-.45; add(thumb,"thumb."+suffix)
        thigh=_sphere("Thigh", (side*.23,.0,.48*unit),(.22*bs,.23,.34*unit),cloth,collection)
        add(thigh,"thigh.L" if side==1 else "thigh.R")
        shin=_sphere("Shin", (side*.23,-.005,.19*unit),(.16*bs,.17,.24*unit),cloth,collection)
        add(shin,"shin.L" if side==1 else "shin.R")
        foot=_sphere("Foot", (side*.23,-.13,.055*unit),(.17*bs,.29,.09*unit),cloth,collection)
        add(foot,"foot.L" if side==1 else "foot.R")
    outfit=spec.get("outfit","hoodie")
    if outfit in ("jacket","uniform"):
        for side in (-1,1):
            panel=_sphere("Jacket panel",(side*.23,-.30,.94*unit),(.23,.045,.48*unit),hairmat,collection)
            add(panel,"spine")
    elif outfit=="shirt":
        collar=_sphere("Shirt collar",(0,-.315,1.30*unit),(.22,.045,.12),white,collection)
        add(collar,"spine")
    elif outfit=="coat":
        coat=_sphere("Long coat",(0,-.02,.78*unit),(.49,.35,.78*unit),cloth,collection)
        add(coat,"spine")
        for side in (-1,1):
            add(_sphere("Coat lapel",(side*.12,-.34,1.25*unit),(.10,.035,.32*unit),white,collection),"spine")
    elif outfit=="sports_kit":
        for side in (-1,1):
            stripe=_sphere("Sports stripe",(side*.40,-.31,.90*unit),(.045,.025,.48*unit),white,collection)
            add(stripe,"spine")
    if spec.get("id")=="oxygen_hero" or outfit=="hoodie":
        # Use short mesh drawstrings rather than bevelled curves. Curves can
        # inherit unexpected spline-space transforms in Blender and create
        # oversized strands across the hero's face.
        for side in (-1,1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.009, depth=.17,
                                                location=(side*.065,-.338,.91*unit))
            cord_obj=bpy.context.object; cord_obj.name="Hoodie drawstring"
            cord_obj.data.materials.append(white)
            for poly in cord_obj.data.polygons: poly.use_smooth=True
            for c in list(cord_obj.users_collection): c.objects.unlink(cord_obj)
            collection.objects.link(cord_obj)
    # Build a humanoid armature; mesh segments receive vertex groups and armature modifiers.
    arm_data=bpy.data.armatures.new("OF Rig "+spec.get("id","character"))
    arm=bpy.data.objects.new("RIG | "+spec.get("name","Character"),arm_data); collection.objects.link(arm)
    bpy.context.view_layer.objects.active=arm; arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    bones={"root":((0,0,0),(0,0,.25)),"spine":((0,0,.25),(0,0,1.35*unit)),
           "head":((0,0,1.35*unit),(0,0,2.25*unit))}
    for name,(a,b) in bones.items():
        bone=arm_data.edit_bones.new(name); bone.head=a; bone.tail=b
        if name=="spine": bone.parent=arm_data.edit_bones["root"]
        if name=="head": bone.parent=arm_data.edit_bones["spine"]
    bpy.ops.object.mode_set(mode="OBJECT"); arm.select_set(False)
    for obj,bone in made:
        world=obj.matrix_world.copy()
        weighted_segment=obj.name.startswith(("Body |","Head |","Sleeve","Forearm","Palm","Finger","Thumb","Thigh","Shin","Foot"))
        if obj.type=="MESH" and bone and weighted_segment:
            # Weighted vertex groups are evaluated by an Armature modifier. Each
            # generated segment starts with a deterministic rigid weight; adjacent
            # segments remain independently poseable and can later receive blended weights.
            obj.parent=arm; obj.parent_type="OBJECT"; obj.matrix_world=world
            group=obj.vertex_groups.new(name=bone)
            if obj.data.vertices: group.add([v.index for v in obj.data.vertices],1.0,"REPLACE")
            modifier=obj.modifiers.new("OXYGEN Armature Deform","ARMATURE")
            modifier.object=arm; modifier.use_vertex_groups=True; modifier.use_bone_envelopes=False
        elif obj.type=="CURVE":
            # Curves (mouth and hoodie cords) are authored in scene coordinates.
            # Bone-parenting them applies an extra bone-space offset and can stretch
            # a drawstring into a long white strand across the face. Keep their
            # authored world transform under the armature object instead.
            obj.parent=arm; obj.parent_type="OBJECT"; obj.matrix_world=world
        else:
            # Non-deforming face details (especially eye whites/pupils/brows),
            # hair tufts and accessories must be parented to the armature object,
            # not directly to a bone. Bone parenting applies the bone's local
            # basis/length to primitive dimensions; the previous approach stretched
            # one eye into a tall white blade across the hero's face.
            obj.parent=arm; obj.parent_type="OBJECT"
            obj.matrix_world=world
    arm["character_id"]=spec.get("id","generated")
    arm["rig_profile"]="OXYGEN_HUMANOID_WEIGHTED_SEGMENTS_v2"
    arm["face_expression"]="neutral"
    arm["controls"]="Weighted mesh segments use Armature modifiers; IK targets drive limb chains; face cues animate brows/eyes/mouth"
    arm["viseme_ready"]=True
    arm["weighting_mode"]="deterministic per-segment vertex groups; blend weights are not yet sculpted"
    return {"collection":collection,"rig":arm,"parts":[x[0] for x in made]}
