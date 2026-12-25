import json
from pathlib import Path
from oxygen_forge.core.project import create_project, validate_project

ROOT=Path(__file__).resolve().parents[1]

def test_new_project_targets_full_hd_sixty_fps_and_performance(tmp_path):
    root=create_project("EpisodeTest",tmp_path)
    project=json.loads((root/"project.json").read_text())
    performance=json.loads((root/"performance.json").read_text())
    assert project["resolution"] == [1920,1080]
    assert project["fps"] == 60
    assert project["frame_end"] >= 10800
    assert len(performance["cues"]) >= 5
    assert validate_project(root)["ok"]
    assert (root/"assets/characters/library.json").exists()
    assert (root/"assets/environments/library.json").exists()

def test_character_and_environment_libraries_are_populated():
    chars=json.loads((ROOT/"assets/characters/library.json").read_text())
    envs=json.loads((ROOT/"assets/environments/library.json").read_text())
    assert len(chars["characters"]) == 70
    assert {"spiky","swept","curly","long","cap","bun","short","headphones","wavy","braided"} <= set(chars["hair_styles"])
    assert {"hoodie","jacket","shirt","uniform","coat","sports_kit"} <= set(chars["outfits"])
    assert {"studio","school","classroom","gym","home","bedroom","supermarket","street","village_square","park","sports_field","cafe","restaurant","public_transport","pharmacy","event_space"} <= set(envs["environments"])
    assert {"cinematic","softbox","dramatic"} <= set(envs["lighting_rigs"])

def test_invalid_character_style_is_rejected(tmp_path):
    root=create_project("BadCharacter",tmp_path)
    hero=root/"assets/characters/hero.json"
    spec=json.loads(hero.read_text()); spec["hair"]="unknown"
    hero.write_text(json.dumps(spec))
    result=validate_project(root)
    assert not result["ok"]
    assert "unsupported hero hair style" in result["errors"]

def test_rhubarb_audio_cues_convert_to_viseme_frames(tmp_path):
    from oxygen_forge.audio.lipsync import import_rhubarb_cues
    source=tmp_path/"rhubarb.json"
    source.write_text(json.dumps({"mouthCues":[
        {"start":0.0,"end":0.25,"value":"D"},
        {"start":0.25,"end":0.5,"value":"X"}
    ]}))
    cues=import_rhubarb_cues(source,fps=60)
    assert cues[0] == {"frame":1,"expression":"neutral","viseme":"A"}
    assert any(cue["viseme"]=="rest" for cue in cues)

def test_character_library_api_returns_all_seventy_presets():
    from oxygen_forge.characters.library import list_characters, get_character
    entries=list_characters()
    assert len(entries)==70
    assert get_character("oxygen_hero")["hair"]=="spiky"
