import pytest
from oxygen_forge.production.timeline import validate_timeline, build_ffmpeg_plan

def sample():
    return {"fps":60,"resolution":[1920,1080],"clips":[
        {"id":"scene-a","kind":"video","source":"renders/a.mp4","start":0,"duration":4,"layer":0},
        {"id":"voice","kind":"voiceover","source":"audio/vo.wav","start":0.2,"duration":3.8,"gain":1.0},
        {"id":"music","kind":"music","source":"audio/music.wav","start":0,"duration":4,"gain":0.18}]}

def test_valid_hybrid_timeline():
    result=validate_timeline(sample())
    assert result["ok"] and result["clip_count"]==3

def test_duplicate_ids_and_invalid_transition_rejected():
    data=sample()
    data["clips"][1]["id"]="scene-a"
    data["clips"][0]["transition_in"]=5
    result=validate_timeline(data)
    assert not result["ok"]
    assert any("duplicate" in e for e in result["errors"])
    assert any("transition" in e for e in result["errors"])

def test_ffmpeg_plan_maps_hybrid_video_and_audio():
    plan=build_ffmpeg_plan(sample())
    command=plan["command"]
    assert plan["fps"]==60 and plan["resolution"]==[1920,1080]
    assert "[vout]" in command and "[aout]" in command
    assert "amix=inputs=2" in command[command.index("-filter_complex")+1]

def test_unknown_track_kind_rejected():
    data=sample()
    data["clips"][0]["kind"]="nonsense"
    assert not validate_timeline(data)["ok"]


def test_srt_subtitle_track_is_composited_on_top_of_video():
    data=sample()
    data["clips"].append({"id":"captions","kind":"subtitle","source":"captions/episode.srt","start":0.5,"duration":3.0,"layer":9})
    command=build_ffmpeg_plan(data)["command"]
    graph=command[command.index("-filter_complex")+1]
    assert "subtitles=filename=" in graph
    assert "between(t,0.500,3.500)" in graph
    assert "[vfinal]" in graph
