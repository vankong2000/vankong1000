"""Executable OXYGEN Forge production pipeline.

Validation is a hard gate. A valid project is passed to the same production
runner used by the render command, which builds the Blender scene, animates,
renders frames, encodes the master, optionally mixes supplied audio stems and
runs media QC. Failures are recorded in reports/pipeline.json and returned.
"""
import json
from pathlib import Path
from datetime import datetime, timezone

from ..core.project import validate_project


def run(project, blender=None, ffmpeg=None):
    project = Path(project).resolve()
    report = {
        "started": datetime.now(timezone.utc).isoformat(),
        "project": str(project),
        "ok": False,
        "stages": [],
    }
    validation = validate_project(project)
    report["stages"].append({"name": "validate", "ok": validation["ok"], "details": validation})
    if not validation["ok"]:
        report["error"] = "Project validation failed"
    else:
        try:
            from .runner import render_project
            rendered = render_project(project, blender=blender, ffmpeg=ffmpeg)
            report["stages"].append({
                "name": "blender_animation_render_audio_encode_qc",
                "ok": bool(rendered.get("qc", {}).get("ok")),
                "details": rendered,
            })
            report["ok"] = bool(rendered.get("qc", {}).get("ok"))
            report["output"] = rendered.get("video")
            if not report["ok"]:
                report["error"] = "Rendered output failed media QC"
        except Exception as exc:
            report["stages"].append({
                "name": "blender_animation_render_audio_encode_qc",
                "ok": False,
                "error": str(exc),
            })
            report["error"] = str(exc)
    report["finished"] = datetime.now(timezone.utc).isoformat()
    (project / "reports").mkdir(parents=True, exist_ok=True)
    (project / "reports" / "pipeline.json").write_text(json.dumps(report, indent=2))
    return report
