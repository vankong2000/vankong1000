import argparse,subprocess as sp,base64,json,shutil,sys,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
fps=25
def browser(p):
 try:return p.chromium.launch(args=['--allow-file-access-from-files'])
 except Exception:return p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])
def main():
 a=argparse.ArgumentParser();a.add_argument('scene',choices=['speed','rank','bottle','grip','rain','verdict','all']);a.add_argument('--width',type=int,default=1920);a.add_argument('--out',type=Path,default=Path('renders'));a.add_argument('--version',type=int,default=3);a.add_argument('--edit',default='{}');a.add_argument('--frames',type=int);args=a.parse_args();args.out.mkdir(exist_ok=True,parents=True)
 with sync_playwright() as p,tempfile.TemporaryDirectory() as tmp:
  b=browser(p);page=b.new_page();page.goto((root/'index.html').as_uri());page.evaluate('window.ready');page.evaluate('w=>{can.width=w;can.height=w*9/16}',args.width);dur=page.evaluate('durations')
  for name in (list(dur) if args.scene=='all' else [args.scene]):
   edit=json.loads(args.edit);count=args.frames or dur[name];audio=[]
   if name=='rain':
    from mix import soundtrack
    soundtrack(Path(tmp)/'mix.wav',dict(page.evaluate('settings'),**edit));audio=['-i',tmp+'/mix.wav','-c:a','aac','-b:a','160k','-shortest']
   proc=sp.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-r','25','-i','-',*audio,'-vcodec','libx264','-threads','4','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-movflags','faststart',args.out/(name+'.mp4')],stdin=sp.PIPE)
   for i in range(count):
    data=page.evaluate("([id,f,v,o])=>{render(id,f,v,o);return can.toDataURL('image/jpeg',.98).split(',')[1]}",[name,int(i*dur[name]/count),args.version,edit]);proc.stdin.write(base64.b64decode(data))
   proc.stdin.close();assert proc.wait()==0;print(name,count,flush=True)
  b.close()
if __name__=='__main__':main()
