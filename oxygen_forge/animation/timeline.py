def seconds_to_frames(seconds,fps=60):
 if seconds<0 or fps<=0: raise ValueError('seconds >= 0 and fps > 0 required')
 return round(seconds*fps)
def validate_clip(clip):
 e=[]
 if clip.get('end_frame',0)<=clip.get('start_frame',-1): e.append('end_frame must exceed start_frame')
 if not clip.get('action'): e.append('action is required')
 return e