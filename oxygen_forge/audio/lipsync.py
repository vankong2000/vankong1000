"""Audio-driven viseme import from Rhubarb Lip Sync JSON output."""
import json, shutil, subprocess
from pathlib import Path

RHUBARB_TO_VISEME={"A":"M","B":"M","C":"O","D":"A","E":"E","F":"F","G":"O","H":"F","X":"rest"}

def import_rhubarb_cues(path, fps=60, offset=0):
    data=json.loads(Path(path).read_text())
    cues=[]
    for item in data.get("mouthCues",[]):
        start=max(1,int(round(float(item.get("start",0))*fps))+1+offset)
        end=max(start+1,int(round(float(item.get("end",0))*fps))+1+offset)
        viseme=RHUBARB_TO_VISEME.get(str(item.get("value","X")).upper(),"rest")
        cues.append({"frame":start,"expression":"neutral","viseme":viseme})
        cues.append({"frame":end,"expression":"neutral","viseme":"rest"})
    return sorted(cues,key=lambda cue:cue["frame"])

def generate_rhubarb(audio_path, output_json, executable=None, dialog_file=None):
    exe=executable or shutil.which("rhubarb")
    if not exe: raise RuntimeError("Rhubarb Lip Sync executable not found; install Rhubarb and add it to PATH.")
    cmd=[exe,"-f","json","-o",str(output_json)]
    if dialog_file: cmd.extend(["--dialogFile",str(dialog_file)])
    cmd.append(str(audio_path))
    result=subprocess.run(cmd,capture_output=True,text=True)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout)[-4000:])
    return Path(output_json)

