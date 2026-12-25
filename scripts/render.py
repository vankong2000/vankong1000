import argparse,subprocess as sp,base64,json,sys,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

root=Path(__file__).resolve().parents[1]
SOURCE_FPS=25
OUTPUT_FPS=60

def browser(p):
    try:
        return p.chromium.launch(args=['--allow-file-access-from-files'])
    except Exception:
        return p.chromium.launch(channel='chrome',args=['--allow-file-access-from-files'])

def main():
    a=argparse.ArgumentParser()
    a.add_argument('scene',choices=['speed','rank','bottle','grip','rain','verdict','all'])
    a.add_argument('--width',type=int,default=1920)
    a.add_argument('--out',type=Path,default=Path('renders'))
    a.add_argument('--version',type=int,default=3)
    a.add_argument('--edit',default='{}')
    a.add_argument('--frames',type=int)
    a.add_argument('--fps',type=int,choices=[25,30,50,60],default=60)
    args=a.parse_args()
    if args.width<320 or args.width>7680:
        a.error('--width must be between 320 and 7680')
    args.out.mkdir(exist_ok=True,parents=True)
    with sync_playwright() as p,tempfile.TemporaryDirectory() as tmp:
        b=browser(p)
        page=b.new_page()
        page.goto((root/'index.html').as_uri())
        page.evaluate('window.ready')
        page.evaluate('w=>{can.width=w;can.height=w*9/16}',args.width)
        durations=page.evaluate('durations')
        for name in (list(durations) if args.scene=='all' else [args.scene]):
            edit=json.loads(args.edit)
            source_count=args.frames or durations[name]
            audio=[]
            if name=='rain':
                from mix import soundtrack
                soundtrack(Path(tmp)/'mix.wav',dict(page.evaluate('settings'),**edit))
                audio=['-i',tmp+'/mix.wav','-c:a','aac','-b:a','160k','-shortest']
            vf=[]
            if args.fps!=SOURCE_FPS:
                vf=['-vf',f'minterpolate=fps={args.fps}:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1']
            cmd=['ffmpeg','-v','error','-y','-f','image2pipe','-vcodec','mjpeg','-r',str(SOURCE_FPS),'-i','-',*audio,*vf,'-r',str(args.fps),'-vcodec','libx264','-threads','4','-preset','veryfast','-crf','14','-pix_fmt','yuv420p','-movflags','faststart',str(args.out/(name+'.mp4'))]
            proc=sp.Popen(cmd,stdin=sp.PIPE)
            for i in range(source_count):
                frame=int(i*durations[name]/source_count)
                data=page.evaluate("([id,f,v,o])=>{render(id,f,v,o);return can.toDataURL('image/jpeg',.98).split(',')[1]}",[name,frame,args.version,edit])
                proc.stdin.write(base64.b64decode(data))
            proc.stdin.close()
            if proc.wait()!=0:
                raise RuntimeError(f'FFmpeg failed while encoding scene {name}')
            print(name,source_count,'source frames ->',args.fps,'fps MP4',flush=True)
        b.close()

if __name__=='__main__':
    main()
