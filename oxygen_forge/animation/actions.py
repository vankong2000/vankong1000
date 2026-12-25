"""Validated reusable animation action clips."""
DEFAULT_ACTIONS = {
 "idle": {"loop": True, "duration_seconds": 2.0, "channels": ["breath", "head_sway"]},
 "walk": {"loop": True, "duration_seconds": 1.0, "channels": ["root_motion", "legs", "arms"]},
 "talk": {"loop": False, "duration_seconds": 2.0, "channels": ["jaw", "head", "hands"]},
 "surprise": {"loop": False, "duration_seconds": 0.8, "channels": ["body", "arms", "head", "face"]},
 "point": {"loop": False, "duration_seconds": 1.2, "channels": ["right_arm", "head"]},
}
def action_clip(name, fps=60, start_frame=1):
 if name not in DEFAULT_ACTIONS: raise KeyError(name)
 if fps <= 0 or start_frame < 1: raise ValueError("fps and start_frame must be positive")
 a=DEFAULT_ACTIONS[name]; frames=max(1,round(a["duration_seconds"]*fps))
 return {"name":name,"loop":a["loop"],"channels":list(a["channels"]),"start_frame":start_frame,"end_frame":start_frame+frames-1}
