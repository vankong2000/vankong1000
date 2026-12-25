import importlib.util,shutil,platform
def doctor():
 c={'python':platform.python_version(),'blender':shutil.which('blender'),'ffmpeg':shutil.which('ffmpeg')}
 for m in ('pytest','jsonschema'): c[m]=bool(importlib.util.find_spec(m))
 return {'ok':True,'checks':c,'notes':['Blender and FFmpeg are external runtime dependencies.']}