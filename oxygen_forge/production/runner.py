"""End-to-end local production runner. Blender and FFmpeg must be installed separately."""
import json, shutil, subprocess
from pathlib import Path
from datetime import datetime, timezone
from .pipeline import run as inspect_pipeline
from ..core.project import validate_project
from ..qc.media import inspect_video

def _command(cmd):
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout or "command failed")[-5000:])
    return (p.stdout or "") + (p.stderr or "")

def render_project(project, blender=None, ffmpeg=None):
    root=Path(project).resolve()
    valid=validate_project(root)
    if not valid["ok"]: raise ValueError("Project invalid: "+json.dumps(valid["errors"]))
    data=json.loads((root/"project.json").read_text())
    blender=blender or shutil.which("blender")
    ffmpeg=ffmpeg or shutil.which("ffmpeg")
    if not blender: raise RuntimeError("Blender not found. Install Blender 3.6+ and add it to PATH.")
    if not ffmpeg: raise RuntimeError("FFmpeg not found. Install FFmpeg and add it to PATH.")
    (root/"renders").mkdir(exist_ok=True); (root/"reports").mkdir(exist_ok=True)
    # Never let stale frames from a previous render contaminate a new episode.
    for stale in (root/"renders").glob("frame_*.png"): stale.unlink()
    build=Path(__file__).resolve().parents[1]/"blender"/"build_scene.py"
    blender_output=_command([blender,"-b","--python",str(build),"--",str(root/"project.json")])
    rendered_frames=sorted((root/"renders").glob("frame_*.png"))
    if not rendered_frames:
        raise RuntimeError("Blender finished without producing frame_*.png files. Blender output:\n"+blender_output[-5000:])
    frames=root/"renders"/"frame_%04d.png"
    output=root/"renders"/(root.name+".mp4")
    _command([ffmpeg,"-y","-framerate",str(data.get("fps",60)),"-i",str(frames),
              "-c:v","libx264","-pix_fmt","yuv420p","-crf","18","-preset","medium",
              "-r",str(data.get("fps",60)),str(output)])
    qc=inspect_video(output,data.get("fps",60),*data.get("resolution",[1920,1080]))
    report={"finished":datetime.now(timezone.utc).isoformat(),"video":str(output),
            "qc":qc,"pipeline":"blender->ffmpeg->ffprobe"}
    (root/"reports"/"render_report.json").write_text(json.dumps(report,indent=2))
    if not qc["ok"]: raise RuntimeError("Rendered file failed QC: "+json.dumps(qc["errors"]))
    return report
