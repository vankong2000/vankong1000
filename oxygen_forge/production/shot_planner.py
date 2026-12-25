"""Deterministic shot planning helpers."""
from dataclasses import dataclass, asdict
from typing import Any

@dataclass
class Shot:
    id: str
    scene_id: str
    duration_seconds: float
    description: str = ""
    camera: str = "medium"
    movement: str = "static"
    start_frame: int = 1
    end_frame: int = 1

def plan_shots(scene: dict[str, Any], fps: int = 60, first_frame: int = 1) -> list[dict]:
    if fps <= 0: raise ValueError("fps must be positive")
    shots=[]; cursor=first_frame
    for index, raw in enumerate(scene.get("shots", []), 1):
        duration=float(raw.get("duration_seconds", 3.0))
        if duration <= 0: raise ValueError(f"shot {index}: duration must be positive")
        count=max(1, round(duration*fps))
        shot=Shot(str(raw.get("id", f"{scene.get('id','scene')}_shot_{index:03d}")), str(scene.get("id","scene")), duration, str(raw.get("description","")), str(raw.get("camera","medium")), str(raw.get("movement","static")), cursor, cursor+count-1)
        shots.append(asdict(shot)); cursor += count
    return shots
