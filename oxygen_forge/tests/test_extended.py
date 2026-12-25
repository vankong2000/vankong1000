from oxygen_forge.production.shot_planner import plan_shots
from oxygen_forge.camera.presets import get_preset
from oxygen_forge.animation.actions import action_clip
from oxygen_forge.environments.registry import EnvironmentRegistry

def test_shot_planner():
 s=plan_shots({"id":"s1","shots":[{"duration_seconds":2},{"duration_seconds":1}]},fps=60)
 assert (s[0]["start_frame"],s[0]["end_frame"],s[1]["start_frame"])==(1,120,121)
def test_presets_and_actions():
 assert get_preset("closeup")["lens_mm"]==85
 assert action_clip("walk",60)["end_frame"]==60
def test_environment_registry(tmp_path):
 r=EnvironmentRegistry(tmp_path); r.register("studio",{"lighting":"soft"}); assert r.get("studio")["lighting"]=="soft"
