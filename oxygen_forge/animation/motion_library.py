"""Reusable Blender action library for OXYGEN humanoid rigs.

All motions are deterministic and frame-rate independent. The rig is expected to
have the named OXYGEN humanoid bones; missing optional bones are skipped safely.
"""
from __future__ import annotations
import math
import bpy

SUPPORTED_MOTIONS = ("idle", "walk", "run", "jump", "sit", "talk", "react", "point", "wave")

def _bone(rig, name):
    return rig.pose.bones.get(name)

def _key(pb, frame, rotation=None, location=None):
    if rotation is not None:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = rotation
        pb.keyframe_insert(data_path="rotation_euler", frame=frame)
    if location is not None:
        pb.location = location
        pb.keyframe_insert(data_path="location", frame=frame)

def build_motion(rig, start=1, fps=60, motion="idle", cycles=2, intensity=1.0):
    """Key a named motion onto rig. Returns metadata; does not render."""
    if motion not in SUPPORTED_MOTIONS:
        raise ValueError(f"Unknown motion {motion!r}; choose from {', '.join(SUPPORTED_MOTIONS)}")
    if fps < 1 or cycles < 1 or intensity < 0:
        raise ValueError("fps/cycles must be positive and intensity non-negative")
    duration = {"idle":2.0,"walk":1.2,"run":.72,"jump":1.4,"sit":1.0,
                "talk":1.6,"react":1.0,"point":1.0,"wave":1.2}[motion]
    frames = max(2, round(duration * fps * cycles))
    end = start + frames
    names = ("spine","head","upper_arm.L","upper_arm.R","forearm.L","forearm.R",
             "hand.L","hand.R","thigh.L","thigh.R","shin.L","shin.R","foot.L","foot.R")
    for name in names:
        pb = _bone(rig,name)
        if pb: pb.rotation_mode = "XYZ"
    for frame in range(start,end+1):
        phase = 2*math.pi*(frame-start)/max(1,frames)
        s, c = math.sin(phase), math.cos(phase)
        def rot(name, x=0,y=0,z=0):
            pb=_bone(rig,name)
            if pb: _key(pb,frame,(x*intensity,y*intensity,z*intensity))
        if motion in ("idle","talk"):
            rot("spine",.018*s,0,.018*c); rot("head",.025*s,0,-.025*s)
            for side,sign in (("L",1),("R",-1)):
                rot("upper_arm."+side,.02*s,0,sign*.035)
                rot("forearm."+side,0,.04*s,0)
            if motion=="talk":
                rot("upper_arm.R",-.20-.05*s,0,-.18)
                rot("forearm.R",-.25-.08*c,0,0)
        elif motion in ("walk","run"):
            speed=1 if motion=="walk" else 1.55
            amp=.34 if motion=="walk" else .62
            for side,sign in (("L",1),("R",-1)):
                rot("thigh."+side,0,amp*s*sign*speed,0)
                rot("shin."+side,0,max(0,-sign*s)*(.38 if motion=="walk" else .62),0)
                rot("foot."+side,0,-max(0,sign*s)*.12,0)
                rot("upper_arm."+side,0,-amp*.72*s*sign*speed,0)
                rot("forearm."+side,0,.16,0)
            rot("spine",.025*abs(s),0,.025*s); rot("head",0,0,-.018*s)
        elif motion=="jump":
            lift=max(0,math.sin(math.pi*((frame-start)/frames)))
            rot("thigh.L",0,-.38*lift,0); rot("thigh.R",0,-.38*lift,0)
            rot("shin.L",0,.48*lift,0); rot("shin.R",0,.48*lift,0)
            rot("upper_arm.L",0,0,-.8*lift); rot("upper_arm.R",0,0,.8*lift)
            rot("spine",-.12*lift,0,0)
            pb=_bone(rig,"root")
            if pb: _key(pb,frame,location=(0,0,.38*lift))
        elif motion=="sit":
            rot("thigh.L",0,-1.15,0); rot("thigh.R",0,-1.15,0)
            rot("shin.L",0,1.25,0); rot("shin.R",0,1.25,0)
            rot("spine",.10,0,0); rot("upper_arm.L",0,0,-.12); rot("upper_arm.R",0,0,.12)
        elif motion=="react":
            envelope=max(0,1-abs((frame-start)-frames*.25)/(frames*.25))
            rot("spine",-.18*envelope,0,.12*envelope)
            rot("head",-.12*envelope,0,-.18*envelope)
            rot("upper_arm.L",0,0,-.95*envelope); rot("upper_arm.R",0,0,.95*envelope)
            rot("forearm.L",0,-.35*envelope,0); rot("forearm.R",0,-.35*envelope,0)
        elif motion=="point":
            rot("upper_arm.R",0,0,-.92); rot("forearm.R",0,-.25,0)
            rot("head",0,0,-.10); rot("spine",.02,0,0)
        elif motion=="wave":
            rot("upper_arm.R",0,0,-.9); rot("forearm.R",0,-.7,0)
            rot("hand.R",0,.22*s,0); rot("head",0,0,.025*s)
    if rig.animation_data and rig.animation_data.action:
        rig.animation_data.action.name=f"OXYGEN_{motion.upper()}_{fps}FPS"
    return {"ok":True,"motion":motion,"start":start,"end":end,"frames":frames,
            "fps":fps,"duration_seconds":frames/fps}

def list_motions():
    return list(SUPPORTED_MOTIONS)
