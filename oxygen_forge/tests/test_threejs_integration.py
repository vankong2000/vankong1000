import json
from oxygen_forge.integrations.threejs import import_threejs_scene

def test_import_threejs_scene_creates_native_project(tmp_path):
    source=tmp_path/"scene.json"
    source.write_text(json.dumps({"format":"oxygen-forge-scene","name":"Studio Test",
      "environment":"night","characters":[{"name":"Hero","age":"adult","hair":"spiky",
      "bodyColor":"#22AACC","hairColor":"#0088CC","outfitColor":"#111111",
      "position":[1,0,0]}]}))
    result=import_threejs_scene(source,tmp_path/"project")
    assert result["ok"] and result["characters"]==1
    project=json.loads((tmp_path/"project/project.json").read_text())
    assert project["cast"][0]["location"]==[1.0,0.0,0.0]
    assert project["cast"][0]["overrides"]["colors"]["skin"]=="#22AACC"
    assert (tmp_path/"project/performance.json").exists()

def test_import_threejs_rejects_unknown_hair(tmp_path):
    source=tmp_path/"scene.json"
    source.write_text(json.dumps({"format":"oxygen-forge-scene","characters":[{"hair":"mohawk"}]}))
    try: import_threejs_scene(source,tmp_path/"project")
    except ValueError as exc: assert "hair" in str(exc)
    else: raise AssertionError("invalid hair should be rejected")
