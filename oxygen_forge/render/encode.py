import shutil,subprocess
def encode_frames(pattern,output,fps=60,audio=None):
 if not shutil.which('ffmpeg'): raise RuntimeError('FFmpeg not installed')
 cmd=['ffmpeg','-y','-framerate',str(fps),'-i',pattern]
 if audio: cmd+=['-i',str(audio)]
 cmd+=['-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium']
 if audio: cmd+=['-c:a','aac','-shortest']
 cmd += [str(output)]; subprocess.run(cmd,check=True)