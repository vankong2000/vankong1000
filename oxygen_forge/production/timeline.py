"""Portable timeline model for hybrid 2D/3D OXYGEN Forge productions.

This module validates an edit decision list (EDL) independently of Blender and
exports a deterministic FFmpeg filter graph for supported video/audio tracks.
"""
from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path
import json
import shutil
import subprocess

KINDS={"video","image","audio","voiceover","music","sfx","subtitle"}
@dataclass(frozen=True)
class Clip:
    id:str
    kind:str
    source:str
    start:float
    duration:float
    layer:int=0
    gain:float=1.0
    transition_in:float=0.0
    transition_out:float=0.0

    @property
    def end(self): return self.start+self.duration

def load_timeline(path):
    data=json.loads(Path(path).read_text())
    return data

def validate_timeline(data):
    errors=[]; clips=data.get("clips",[])
    if int(data.get("fps",60)) not in (24,25,30,48,50,60):
        errors.append("fps must be one of 24,25,30,48,50,60")
    if data.get("resolution",[1920,1080]) not in ([1920,1080],[1280,720],[3840,2160]):
        errors.append("resolution must be 720p, 1080p or 4K")
    ids=set()
    for i,c in enumerate(clips):
        cid=c.get("id",f"clip-{i}")
        if cid in ids: errors.append(f"duplicate clip id: {cid}")
        ids.add(cid)
        if c.get("kind") not in KINDS: errors.append(f"{cid}: unsupported kind {c.get('kind')!r}")
        if not c.get("source"): errors.append(f"{cid}: missing source")
        start=float(c.get("start",-1)); duration=float(c.get("duration",0))
        if start<0: errors.append(f"{cid}: start must be >= 0")
        if duration<=0: errors.append(f"{cid}: duration must be > 0")
        ti=float(c.get("transition_in",0)); tout=float(c.get("transition_out",0))
        if ti<0 or tout<0 or ti+tout>duration:
            errors.append(f"{cid}: invalid transition lengths")
        if float(c.get("gain",1))<0: errors.append(f"{cid}: gain must be non-negative")
    return {"ok":not errors,"errors":errors,"clip_count":len(clips)}

def build_ffmpeg_plan(data, base_dir="."):
    """Return argv-safe FFmpeg command for sequential video clips and audio mix."""
    check=validate_timeline(data)
    if not check["ok"]: raise ValueError("; ".join(check["errors"]))
    fps=int(data.get("fps",60)); width,height=map(int,data.get("resolution",[1920,1080]))
    clips=sorted(data["clips"],key=lambda c:(int(c.get("layer",0)),float(c["start"])))
    inputs=[]; filters=[]; video=[]; audio=[]; subtitles=[]; input_index=0
    for c in clips:
        if c["kind"] == "subtitle":
            subtitles.append((float(c["start"]),float(c["duration"]),str(Path(base_dir)/c["source"])))
            continue
        src=str(Path(base_dir)/c["source"])
        if c["kind"] == "image": inputs.extend(["-loop","1","-framerate",str(fps),"-i",src])
        else: inputs.extend(["-i",src])
        idx=input_index; input_index+=1
        if c["kind"] in ("video","image"):
            label=f"v{idx}"
            filters.append(f"[{idx}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,fps={fps},trim=duration={float(c['duration']):.3f},setpts=PTS-STARTPTS+{float(c['start']):.3f}/TB[{label}]")
            video.append((float(c["start"]),int(c.get("layer",0)),label))
        elif c["kind"] in ("audio","voiceover","music","sfx"):
            label=f"a{idx}"; gain=float(c.get("gain",1))
            duration=float(c["duration"]); fade_in=float(c.get("transition_in",0)); fade_out=float(c.get("transition_out",0))
            audio_filter=f"[{idx}:a]atrim=duration={duration:.3f},asetpts=PTS-STARTPTS,volume={gain}"
            if fade_in: audio_filter+=f",afade=t=in:st=0:d={fade_in:.3f}"
            if fade_out: audio_filter+=f",afade=t=out:st={max(0,duration-fade_out):.3f}:d={fade_out:.3f}"
            audio_filter+=f",adelay={round(float(c['start'])*1000)}|{round(float(c['start'])*1000)}[{label}]"
            filters.append(audio_filter)
            audio.append(label)
    if not inputs: raise ValueError("timeline contains no media clips")
    if video:
        video.sort(key=lambda item:(item[1],item[0]))
        # A deterministic overlay chain supports layered 2D/3D plates.
        base=video[0][2]
        for n,(_,_,label) in enumerate(video[1:],1):
            out=f"mixv{n}"; filters.append(f"[{base}][{label}]overlay=eof_action=pass:shortest=0[{out}]"); base=out
        filters.append(f"[{base}]format=yuv420p[vout]")
    if video and subtitles:
        base = "vout"
        for n,(start,duration,subtitle_path) in enumerate(subtitles,1):
            escaped=subtitle_path.replace("\\\\","\\\\\\\\").replace(":","\\\\:").replace("'","\\\\'")
            out=f"vsub{n}"
            filters.append(f"[{base}]subtitles=filename='{escaped}':enable='between(t,{start:.3f},{start+duration:.3f})'[{out}]")
            base=out
        filters.append(f"[{base}]null[vfinal]")
        # Replace the earlier video map label with the subtitle-composited output.
        video_output="[vfinal]"
    else:
        video_output="[vout]"
    if audio:
        filters.append("".join(f"[{x}]" for x in audio)+f"amix=inputs={len(audio)}:duration=longest:normalize=0[aout]")
    graph=";".join(filters)
    cmd=["ffmpeg","-y",*inputs]
    if graph: cmd += ["-filter_complex",graph]
    if video: cmd += ["-map",video_output]
    if audio: cmd += ["-map","[aout]"]
    cmd += ["-r",str(fps),"-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-movflags","+faststart","output.mp4"]
    return {"command":cmd,"duration":max(float(c["start"])+float(c["duration"]) for c in clips),
            "fps":fps,"resolution":[width,height],"video_tracks":len(video),"audio_tracks":len(audio)}

def write_timeline_report(data,path):
    report=validate_timeline(data)
    if report["ok"]: report["render_plan"]=build_ffmpeg_plan(data)
    Path(path).write_text(json.dumps(report,indent=2))
    return report


def render_timeline(data, output="output.mp4", base_dir=".", ffmpeg=None):
    """Execute the validated FFmpeg edit plan and return output metadata."""
    plan=build_ffmpeg_plan(data,base_dir=base_dir)
    executable=ffmpeg or shutil.which("ffmpeg")
    if not executable:
        raise RuntimeError("FFmpeg executable was not found")
    command=list(plan["command"])
    command[0]=executable
    destination=Path(output).resolve()
    destination.parent.mkdir(parents=True,exist_ok=True)
    command[-1]=str(destination)
    result=subprocess.run(command,capture_output=True,text=True)
    if result.returncode:
        raise RuntimeError((result.stderr or result.stdout or "FFmpeg timeline render failed")[-6000:])
    if not destination.exists() or destination.stat().st_size==0:
        raise RuntimeError("FFmpeg returned success but no output video was created")
    return {"ok":True,"output":str(destination),"bytes":destination.stat().st_size,
            "duration":plan["duration"],"fps":plan["fps"],"resolution":plan["resolution"],
            "video_tracks":plan["video_tracks"],"audio_tracks":plan["audio_tracks"]}
