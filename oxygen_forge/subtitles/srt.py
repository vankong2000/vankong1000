"""SRT subtitle writer with frame-accurate timing conversion."""
def _stamp(seconds):
 ms=max(0,round(seconds*1000)); h,ms=divmod(ms,3600000); m,ms=divmod(ms,60000); s,ms=divmod(ms,1000)
 return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"
def write_srt(cues, path, fps=60):
 if fps<=0: raise ValueError("fps must be positive")
 lines=[]; previous=0
 for i,c in enumerate(cues,1):
  start=int(c["start_frame"]); end=int(c["end_frame"])
  if start<1 or end<start or start<=previous: raise ValueError(f"invalid or overlapping cue {i}")
  lines += [str(i),f"{_stamp((start-1)/fps)} --> {_stamp(end/fps)}",str(c["text"]).replace("\\n","\n"),""]; previous=end
 from pathlib import Path
 p=Path(path); p.parent.mkdir(parents=True,exist_ok=True); p.write_text("\n".join(lines),encoding="utf-8"); return p
