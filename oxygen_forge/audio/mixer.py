import shutil,subprocess
def mix_audio(inputs,output):
 if not inputs: raise ValueError('No audio inputs')
 if not shutil.which('ffmpeg'): raise RuntimeError('FFmpeg not installed')
 cmd=['ffmpeg','-y']
 for f in inputs: cmd+=['-i',str(f)]
 cmd+=['-filter_complex',f'amix=inputs={len(inputs)}:duration=longest:normalize=0','-c:a','aac',str(output)]
 subprocess.run(cmd,check=True)