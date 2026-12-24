import numpy as np,soundfile as sf
from pathlib import Path
def soundtrack(file,o):
 sr=24000
 out=np.zeros(sr*12);duck=np.ones_like(out);bed=out.copy();fx=out.copy()
 for j,t in enumerate(o['voice']):
  a,r=sf.read(Path(__file__).resolve().parents[1]/'assets'/f'line{j}.wav');assert r==sr
  i=int(t*sr);out[i:i+len(a)]+=a/np.max(np.abs(a))*.78;duck[i:i+len(a)]=.45
 def tone(target,t,f,dur,amp,end=0,noise=False):
  i=int(t*sr);u=np.arange(int(sr*dur))/sr;v=np.random.default_rng(i).standard_normal(len(u)) if noise else np.sin(6.283185*(f*u+.5*((end or f)-f)/dur*u*u))
  target[i:i+len(u)]+=amp*v*np.minimum(1,u*180)*np.exp(-4*u/dur)
 for j,f in enumerate([392,494,587,740,659,494,392,330,392,494,587,880,0,0,0,0,330,392,494,587,523,494,392,262]):
  if f:
   for h,g in [(1,1),(2,.23),(.5,.48)]:tone(bed,.5*j,f*h,.49,g*o['bed'])
 stop=o['stop']/25
 rng=np.random.default_rng(15)
 for t in rng.uniform(0,1.68,120):tone(fx,t,0,.056,.016,noise=True)
 for t,f,d,e in [(1.68,720,.15,265),(stop,1360,.062,320),(stop+.045,784,.65,784),(stop+.12,1175,.52,1175),(o['drip']/25,740,.49,275),(7.93,360,.12,610),(9.60,420,.14,822),(10.40,340,.22,830),(10.51,900,.16,470),(11.25,522,.38,659)]:tone(fx,t,f,d,o['fx'],e)
 a=out+fx+bed*np.convolve(duck,np.ones(420)/420,'same');a[-2400:]*=np.linspace(1,0,2400);sf.write(file,a*.86/np.max(abs(a)),sr)
