"""Optional speech-to-text + Rhubarb alignment pipeline."""
from pathlib import Path
import json
from .lipsync import generate_rhubarb

def transcribe_audio(audio_path, model_size="small", language=None, device="cpu", compute_type="int8"):
    try:
        from faster_whisper import WhisperModel
    except ImportError as exc:
        raise RuntimeError("Automatic transcription requires: pip install faster-whisper") from exc
    model=WhisperModel(model_size,device=device,compute_type=compute_type)
    segments,info=model.transcribe(str(audio_path),language=language,vad_filter=True,word_timestamps=True)
    rows=[]
    for segment in segments:
        rows.append({"start":float(segment.start),"end":float(segment.end),"text":segment.text.strip(),
          "words":[{"start":float(w.start),"end":float(w.end),"word":w.word} for w in (segment.words or [])]})
    if not rows: raise RuntimeError("No speech was detected in the supplied audio.")
    return {"language":info.language,"language_probability":float(info.language_probability),
      "segments":rows,"text":" ".join(x["text"] for x in rows)}

def create_automatic_lipsync(audio_path,output_json,transcript_json=None,model_size="small",language=None,
                             device="cpu",compute_type="int8",rhubarb_executable=None):
    audio=Path(audio_path); out=Path(output_json); out.parent.mkdir(parents=True,exist_ok=True)
    transcript=transcribe_audio(audio,model_size,language,device,compute_type)
    transcript_path=Path(transcript_json) if transcript_json else out.with_name("transcript.json")
    transcript_path.parent.mkdir(parents=True,exist_ok=True)
    transcript_path.write_text(json.dumps(transcript,ensure_ascii=False,indent=2),encoding="utf-8")
    dialog=out.with_name("rhubarb-dialog.txt")
    dialog.write_text(transcript["text"]+"\\n",encoding="utf-8")
    generate_rhubarb(audio,out,executable=rhubarb_executable,dialog_file=dialog)
    return {"transcript":str(transcript_path),"dialog":str(dialog),"cues":str(out),
      "language":transcript["language"],"segments":len(transcript["segments"])}
