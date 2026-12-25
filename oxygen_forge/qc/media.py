"""Output-file checks; deep codec inspection is delegated to ffprobe."""
import json, shutil, subprocess
from pathlib import Path

def inspect_video(path, expected_fps=None, expected_width=None, expected_height=None):
 p=Path(path); errors=[]
 if not p.is_file(): return {"ok":False,"errors":["video file missing"]}
 ffprobe=shutil.which("ffprobe")
 if not ffprobe: return {"ok":False,"errors":["ffprobe not installed"],"file_bytes":p.stat().st_size}
 cmd=[ffprobe,"-v","error","-select_streams","v:0","-show_entries","stream=width,height,r_frame_rate,codec_name","-show_entries","format=duration","-of","json",str(p)]
 run=subprocess.run(cmd,capture_output=True,text=True)
 if run.returncode: return {"ok":False,"errors":[run.stderr.strip() or "ffprobe failed"]}
 data=json.loads(run.stdout); streams=data.get("streams",[])
 if not streams: errors.append("no video stream")
 else:
  s=streams[0]; rate=s.get("r_frame_rate","0/1"); num,den=map(int,rate.split("/")); fps=num/den if den else 0
  if expected_fps and abs(fps-expected_fps)>0.02: errors.append(f"fps mismatch: {fps}")
  if expected_width and s.get("width")!=expected_width: errors.append("width mismatch")
  if expected_height and s.get("height")!=expected_height: errors.append("height mismatch")
 return {"ok":not errors,"errors":errors,"streams":streams,"duration":data.get("format",{}).get("duration"),"file_bytes":p.stat().st_size}
