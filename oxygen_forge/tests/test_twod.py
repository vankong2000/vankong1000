import pytest

from oxygen_forge.twod import renderer


def test_2d_scene_catalog_is_original_six_scenes():
    assert renderer.SCENES == ("speed", "rank", "bottle", "grip", "rain", "verdict", "all")


def test_2d_renderer_rejects_unknown_scene():
    with pytest.raises(ValueError, match="Unknown 2D scene"):
        renderer.render_2d("spaceship")


def test_2d_renderer_rejects_invalid_width():
    with pytest.raises(ValueError, match="width"):
        renderer.render_2d("rain", width=100)


def test_2d_renderer_invokes_original_canvas_script(monkeypatch, tmp_path):
    calls = {}

    class Result:
        returncode = 0
        stdout = "rain 12"
        stderr = ""

    def fake_run(command, **kwargs):
        calls["command"] = command
        calls["kwargs"] = kwargs
        (tmp_path / "rain.mp4").write_bytes(b"mp4")
        return Result()

    monkeypatch.setattr(renderer.shutil, "which", lambda name: "/usr/bin/ffmpeg")
    monkeypatch.setattr(renderer.subprocess, "run", fake_run)
    result = renderer.render_2d("rain", tmp_path, width=1280, frames=12, fps=60, edit={"stop": 68})
    assert result["ok"] is True
    assert result["engine"] == "canvas-2d-cartoon"
    assert result["outputs"] == [str(tmp_path / "rain.mp4")]
    assert "scripts/render.py" in calls["command"][1]
    assert calls["command"][calls["command"].index("--fps") + 1] == "60"
    assert calls["kwargs"]["cwd"] == renderer.REPOSITORY_ROOT
