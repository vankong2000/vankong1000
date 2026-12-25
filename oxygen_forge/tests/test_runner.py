import json, shutil
import pytest
from oxygen_forge.core.project import create_project
from oxygen_forge.production.runner import render_project

def test_render_requires_runtime(tmp_path, monkeypatch):
    project=create_project("NoRuntime",tmp_path)
    monkeypatch.setattr(shutil,"which",lambda name: None)
    with pytest.raises(RuntimeError,match="Blender not found"):
        render_project(project)
